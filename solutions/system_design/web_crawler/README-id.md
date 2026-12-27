---
layout: reader
lang: id
title: "Rancang web crawler"
---

<a id="design-a-web-crawler"></a>

# Rancang web crawler

*Catatan: Dokumen ini langsung menautkan ke bagian terkait di [topik system design](../../../README-id.md#index-of-system-design-topics) supaya tidak ada pengulangan. Baca konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatifnya.*
<a id="step-1-outline-use-cases-and-constraints"></a>

## Langkah 1: Uraikan use case dan constraint

> Kumpulkan kebutuhan dan tentukan cakupan masalah.
> Ajukan pertanyaan untuk memperjelas use case dan constraint.
> Bahas asumsi.

Karena tidak ada pewawancara yang bisa menjawab pertanyaan klarifikasi, kita tentukan sendiri beberapa use case dan constraint.

<a id="use-cases"></a>

### Use case

<a id="well-scope-the-problem-to-handle-only-the-following-use-cases"></a>

#### Batasi masalah hanya pada use case berikut

* **Layanan** melakukan crawl pada daftar url:
    * Membuat reverse index yang memetakan kata ke halaman yang memuat istilah pencarian
    * Membuat judul dan snippet untuk halaman
        * Judul dan snippet bersifat statis, tidak berubah menurut query pencarian
* **Pengguna** memasukkan istilah pencarian dan melihat daftar halaman yang relevan beserta judul dan snippet yang dibuat crawler
    * Untuk use case ini, cukup gambarkan komponen dan interaksi tingkat tinggi, tidak perlu mendalam
* **Layanan** punya high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* Analytics pencarian
* Hasil pencarian yang dipersonalisasi
* Page rank

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

* Traffic tidak tersebar merata
    * Beberapa pencarian sangat populer, sedangkan yang lain hanya dijalankan sekali
* Hanya mendukung pengguna anonim
* Hasil pencarian harus dibuat dengan cepat
* Web crawler tidak boleh terjebak dalam infinite loop
    * Crawler terjebak dalam infinite loop jika graph memuat cycle
* 1 miliar tautan untuk di-crawl
    * Halaman perlu di-crawl secara rutin supaya tetap mutakhir
    * Rata-rata diperbarui sekitar sekali seminggu, lebih sering untuk situs populer
        * 4 miliar tautan di-crawl setiap bulan
    * Rata-rata ukuran tersimpan per halaman web: 500 KB
        * Demi kesederhanaan, perubahan dihitung sama dengan halaman baru
* 100 miliar pencarian per bulan

Berlatihlah dengan sistem yang lebih tradisional - jangan memakai sistem yang sudah ada seperti [solr](http://lucene.apache.org/solr/) atau [nutch](http://nutch.apache.org/).

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

* 2 PB isi halaman yang disimpan per bulan
    * 500 KB per halaman * 4 miliar tautan di-crawl per bulan
    * 72 PB isi halaman yang disimpan dalam 3 tahun
* 1.600 request tulis per detik
* 40.000 request pencarian per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi web crawler](../../../assets/diagrams/sdp_id_9daa3a44c81d51bff2fb.png)

<span class="diagram-caption" data-diagram="web-crawler-step2">Keterangan: Desain awal web crawler: Client memanggil Web Server, yang melayani Query API. Reverse Index Service dan Document Service menjawab query dari hasil crawl. Crawler Service menyimpan hasil crawl ke NoSQL, lalu menaruh tugas ke Queue untuk Reverse Index Service dan Queue untuk Document Service.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-service-crawls-a-list-of-urls"></a>

### Use case: Layanan melakukan crawl pada daftar url

Anggap kita punya daftar awal `links_to_crawl` yang peringkat awalnya berdasarkan popularitas situs secara keseluruhan. Jika asumsi ini tidak masuk akal, kita bisa mengisi crawler dengan situs populer yang menautkan ke konten luar seperti [Yahoo](https://www.yahoo.com/), [DMOZ](http://www.dmoz.org/), dan sebagainya.

Kita akan memakai tabel `crawled_links` untuk menyimpan tautan yang sudah diproses beserta page signature-nya.

Kita bisa menyimpan `links_to_crawl` dan `crawled_links` di **NoSQL Database** berjenis key-value. Untuk tautan berperingkat di `links_to_crawl`, kita bisa memakai [Redis](https://redis.io/) dengan sorted set untuk menjaga peringkat tautan halaman. Sebaiknya kita membahas [use case dan trade-off antara SQL dan NoSQL](../../../README-id.md#sql-or-nosql).

* **Crawler Service** memproses setiap tautan halaman dengan melakukan hal berikut dalam loop:
    * Mengambil tautan halaman berperingkat teratas untuk di-crawl
        * Memeriksa `crawled_links` di **NoSQL Database** untuk mencari entri dengan page signature yang mirip
            * Jika ada halaman yang mirip, menurunkan prioritas tautan halaman itu
                * Ini mencegah kita masuk ke dalam cycle
                * Lanjut ke tautan berikutnya
            * Jika tidak, melakukan crawl pada tautan itu
                * Menambahkan job ke queue **Reverse Index Service** untuk membuat [reverse index](https://en.wikipedia.org/wiki/Search_engine_indexing)
                * Menambahkan job ke queue **Document Service** untuk membuat judul dan snippet statis
                * Membuat page signature
                * Menghapus tautan dari `links_to_crawl` di **NoSQL Database**
                * Menyisipkan tautan halaman dan signature ke `crawled_links` di **NoSQL Database**

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

`PagesDataStore` adalah abstraksi di dalam **Crawler Service** yang memakai **NoSQL Database**:

```python
class PagesDataStore(object):

    def __init__(self, db);
        self.db = db
        ...

    def add_link_to_crawl(self, url):
        """Add the given link to `links_to_crawl`."""
        ...

    def remove_link_to_crawl(self, url):
        """Remove the given link from `links_to_crawl`."""
        ...

    def reduce_priority_link_to_crawl(self, url)
        """Reduce the priority of a link in `links_to_crawl` to avoid cycles."""
        ...

    def extract_max_priority_page(self):
        """Return the highest priority link in `links_to_crawl`."""
        ...

    def insert_crawled_link(self, url, signature):
        """Add the given link to `crawled_links`."""
        ...

    def crawled_similar(self, signature):
        """Determine if we've already crawled a page matching the given signature"""
        ...
```

`Page` adalah abstraksi di dalam **Crawler Service** yang merangkum sebuah halaman, isinya, url anak, dan signature-nya:

```python
class Page(object):

    def __init__(self, url, contents, child_urls, signature):
        self.url = url
        self.contents = contents
        self.child_urls = child_urls
        self.signature = signature
```

`Crawler` adalah class utama di **Crawler Service**, yang tersusun dari `Page` dan `PagesDataStore`.

```python
class Crawler(object):

    def __init__(self, data_store, reverse_index_queue, doc_index_queue):
        self.data_store = data_store
        self.reverse_index_queue = reverse_index_queue
        self.doc_index_queue = doc_index_queue

    def create_signature(self, page):
        """Create signature based on url and contents."""
        ...

    def crawl_page(self, page):
        for url in page.child_urls:
            self.data_store.add_link_to_crawl(url)
        page.signature = self.create_signature(page)
        self.data_store.remove_link_to_crawl(page.url)
        self.data_store.insert_crawled_link(page.url, page.signature)

    def crawl(self):
        while True:
            page = self.data_store.extract_max_priority_page()
            if page is None:
                break
            if self.data_store.crawled_similar(page.signature):
                self.data_store.reduce_priority_link_to_crawl(page.url)
            else:
                self.crawl_page(page)
```

<a id="handling-duplicates"></a>

### Menangani duplikat

Kita perlu berhati-hati supaya web crawler tidak terjebak dalam infinite loop, yang terjadi ketika graph memuat cycle.

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

Kita perlu menghapus url duplikat:

* Untuk daftar yang lebih kecil, kita bisa memakai sesuatu seperti `sort | unique`
* Dengan 1 miliar tautan untuk di-crawl, kita bisa memakai **MapReduce** untuk mengeluarkan hanya entri dengan frekuensi 1

```python
class RemoveDuplicateUrls(MRJob):

    def mapper(self, _, line):
        yield line, 1

    def reducer(self, key, values):
        total = sum(values)
        if total == 1:
            yield key, total
```

Mendeteksi konten duplikat lebih kompleks. Kita bisa membuat signature berdasarkan isi halaman, lalu membandingkan kemiripan kedua signature. Beberapa algoritma yang bisa dipakai adalah [Jaccard index](https://en.wikipedia.org/wiki/Jaccard_index) dan [cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity).

<a id="determining-when-to-update-the-crawl-results"></a>

### Menentukan kapan hasil crawl diperbarui

Halaman perlu di-crawl secara rutin supaya tetap mutakhir. Hasil crawl bisa punya field `timestamp` yang menunjukkan kapan terakhir kali halaman di-crawl. Setelah jangka waktu default, misalnya satu minggu, semua halaman sebaiknya diperbarui. Situs yang sering berubah atau lebih populer bisa diperbarui dengan interval yang lebih pendek.

Meskipun kita tidak akan mendalami analytics, kita bisa melakukan data mining untuk mengetahui rata-rata waktu sampai sebuah halaman diperbarui, lalu memakai statistik itu untuk menentukan seberapa sering halaman tersebut di-crawl ulang.

Kita mungkin juga memilih mendukung berkas `Robots.txt` yang memberi webmaster kendali atas frekuensi crawl.

<a id="use-case-user-inputs-a-search-term-and-sees-a-list-of-relevant-pages-with-titles-and-snippets"></a>

### Use case: Pengguna memasukkan istilah pencarian dan melihat daftar halaman yang relevan beserta judul dan snippet

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Query API**
* Server **Query API** melakukan hal berikut:
    * Melakukan parsing pada query
        * Menghapus markup
        * Memecah teks menjadi beberapa istilah
        * Memperbaiki typo
        * Menormalisasi kapitalisasi
        * Mengubah query supaya memakai operasi boolean
    * Memakai **Reverse Index Service** untuk mencari dokumen yang cocok dengan query
        * **Reverse Index Service** memeringkat hasil yang cocok dan mengembalikan yang teratas
    * Memakai **Document Service** untuk mengembalikan judul dan snippet

Kita akan memakai [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

```
$ curl https://search.com/api/v1/search?query=hello+world
```

Respons:

```
{
    "title": "foo's title",
    "snippet": "foo's snippet",
    "link": "https://foo.com",
},
{
    "title": "bar's title",
    "snippet": "bar's snippet",
    "link": "https://bar.com",
},
{
    "title": "baz's title",
    "snippet": "baz's snippet",
    "link": "https://baz.com",
},
```

Untuk komunikasi internal, kita bisa memakai [Remote Procedure Call](../../../README-id.md#remote-procedure-call-rpc).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

![Desain web crawler](../../../assets/diagrams/sdp_id_e7cf3121a4e1da52df5d.png)

<span class="diagram-caption" data-diagram="bwxptqa">Keterangan: Desain akhir web crawler: Web Server memanggil Query API, yang membaca hasil dari Reverse Index Service dan Document Service dengan bantuan Memory Cache. Crawler Service menyimpan halaman ke NoSQL, lalu menaruh tugas ke Queue untuk Reverse Index Service dan Queue untuk Document Service. Garis putus-putus menandai alur pencarian pengguna, sedangkan garis penuh menandai alur data crawler.</span>

**Penting: Jangan langsung melompat dari desain awal ke desain akhir!**

Jelaskan bahwa Anda akan 1) melakukan **Benchmark/Load Test**, 2) melakukan **Profiling** untuk menemukan bottleneck, 3) mengatasi bottleneck sambil mengevaluasi alternatif dan trade-off, lalu 4) mengulanginya. Lihat [Rancang sistem yang bisa menangani jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

Penting untuk membahas bottleneck yang mungkin muncul di desain awal dan cara mengatasinya satu per satu. Misalnya, masalah apa yang teratasi dengan menambahkan **Load Balancer** dan beberapa **Web Server**? **CDN**? **Master-Slave Replica**? Apa alternatif dan **Trade-Off** masing-masing?

Kita akan menambahkan beberapa komponen untuk melengkapi desain dan mengatasi masalah scalability. Load balancer internal tidak ditampilkan supaya diagram tetap sederhana.

*Supaya pembahasan tidak berulang*, baca [topik system design](../../../README-id.md#index-of-system-design-topics) berikut untuk poin pembahasan utama, trade-off, dan alternatifnya:

* [DNS](../../../README-id.md#domain-name-system)
* [Load balancer](../../../README-id.md#load-balancer)
* [Horizontal scaling](../../../README-id.md#horizontal-scaling)
* [Web server (reverse proxy)](../../../README-id.md#reverse-proxy-web-server)
* [API server (application layer)](../../../README-id.md#application-layer)
* [Cache](../../../README-id.md#cache)
* [NoSQL](../../../README-id.md#nosql)
* [Consistency patterns](../../../README-id.md#consistency-patterns)
* [Availability patterns](../../../README-id.md#availability-patterns)

Beberapa pencarian sangat populer, sedangkan yang lain hanya dijalankan sekali. Query populer bisa dilayani dari **Memory Cache** seperti Redis atau Memcached untuk mengurangi waktu respons dan mencegah **Reverse Index Service** serta **Document Service** kelebihan beban. **Memory Cache** juga berguna untuk menghadapi traffic yang tidak merata dan lonjakan traffic. Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>

Berikut beberapa optimasi lain untuk **Crawling Service**:

* Untuk menangani ukuran data dan beban request, **Reverse Index Service** dan **Document Service** kemungkinan besar perlu banyak memakai sharding dan federation.
* Lookup DNS bisa menjadi bottleneck; **Crawler Service** bisa menyimpan lookup DNS sendiri yang diperbarui secara berkala
* **Crawler Service** bisa meningkatkan performance dan mengurangi pemakaian memori dengan menjaga banyak koneksi tetap terbuka sekaligus, yang disebut [connection pooling](https://en.wikipedia.org/wiki/Connection_pool)
    * Beralih ke [UDP](../../../README-id.md#user-datagram-protocol-udp) juga bisa meningkatkan performance
* Web crawling memerlukan banyak bandwidth, jadi pastikan bandwidth cukup untuk mempertahankan throughput tinggi
<a id="additional-talking-points"></a>

## Poin pembahasan tambahan

> Topik tambahan yang bisa didalami, tergantung cakupan masalah dan waktu yang tersisa.

<a id="sql-scaling-patterns"></a>

### Pola SQL scaling

* [Read replica](../../../README-id.md#master-slave-replication)
* [Federation](../../../README-id.md#federation)
* [Sharding](../../../README-id.md#sharding)
* [Denormalization](../../../README-id.md#denormalization)
* [SQL Tuning](../../../README-id.md#sql-tuning)

#### NoSQL

* [Key-value store](../../../README-id.md#key-value-store)
* [Document store](../../../README-id.md#document-store)
* [Wide column store](../../../README-id.md#wide-column-store)
* [Graph database](../../../README-id.md#graph-database)
* [SQL vs NoSQL](../../../README-id.md#sql-or-nosql)

### Caching

* Di mana cache dipasang
    * [Client caching](../../../README-id.md#client-caching)
    * [CDN caching](../../../README-id.md#cdn-caching)
    * [Web server caching](../../../README-id.md#web-server-caching)
    * [Database caching](../../../README-id.md#database-caching)
    * [Application caching](../../../README-id.md#application-caching)
* Apa yang disimpan di cache
    * [Caching pada level query database](../../../README-id.md#caching-at-the-database-query-level)
    * [Caching pada level objek](../../../README-id.md#caching-at-the-object-level)
* Kapan cache diperbarui
    * [Cache-aside](../../../README-id.md#cache-aside)
    * [Write-through](../../../README-id.md#write-through)
    * [Write-behind (write-back)](../../../README-id.md#write-behind-write-back)
    * [Refresh ahead](../../../README-id.md#refresh-ahead)

<a id="asynchronism-and-microservices"></a>

### Asynchronism dan microservices

* [Message queue](../../../README-id.md#message-queues)
* [Task queue](../../../README-id.md#task-queues)
* [Back pressure](../../../README-id.md#back-pressure)
* [Microservices](../../../README-id.md#microservices)

<a id="communications"></a>

### Komunikasi

* Bahas trade-off:
    * Komunikasi eksternal dengan client - [HTTP API yang mengikuti REST](../../../README-id.md#representational-state-transfer-rest)
    * Komunikasi internal - [RPC](../../../README-id.md#remote-procedure-call-rpc)
* [Service discovery](../../../README-id.md#service-discovery)

<a id="security"></a>

### Keamanan

Baca [bagian keamanan](../../../README-id.md#security).

<a id="latency-numbers"></a>

### Angka latency

Lihat [angka latency yang perlu diketahui setiap programmer](../../../README-id.md#latency-numbers-every-programmer-should-know).

<a id="ongoing"></a>

### Langkah berkelanjutan

* Terus lakukan benchmark dan pantau sistem untuk mengatasi bottleneck yang muncul
* Scaling adalah proses iteratif
