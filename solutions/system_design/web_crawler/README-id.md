---
layout: reader
lang: id
title: "Rancang web crawler"
---

<a id="design-a-web-crawler"></a>

# Rancang web crawler

*Catatan: Dokumen ini menautkan langsung ke area relevan yang ada di [topik system design](../../../README-id.md#index-of-system-design-topics) untuk menghindari duplikasi. Rujuk konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatif.*
<a id="step-1-outline-use-cases-and-constraints"></a>

## Langkah 1: Uraikan use case dan constraint

> Kumpulkan kebutuhan dan tentukan cakupan masalah.
> Ajukan pertanyaan untuk memperjelas use case dan constraint.
> Bahas asumsi.

Tanpa pewawancara untuk menjawab pertanyaan klarifikasi, kami akan mendefinisikan beberapa use case dan constraint.

<a id="use-cases"></a>

### Use case

<a id="well-scope-the-problem-to-handle-only-the-following-use-cases"></a>

#### Kami membatasi masalah hanya untuk menangani use case berikut

* **Layanan** melakukan crawl pada daftar url:
    * Menghasilkan reverse index dari kata ke halaman yang mengandung term pencarian
    * Menghasilkan title dan snippet untuk halaman
        * Title dan snippet bersifat statis, tidak berubah berdasarkan query pencarian
* **Pengguna** memasukkan term pencarian dan melihat daftar halaman relevan dengan title dan snippet yang dihasilkan crawler
    * Hanya sketsa komponen dan interaksi tingkat tinggi untuk use case ini, tidak perlu mendalam
* **Layanan** memiliki high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* Analytics pencarian
* Hasil pencarian yang dipersonalisasi
* Page rank

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

* Traffic tidak terdistribusi secara merata
    * Beberapa pencarian sangat populer, sementara yang lain hanya dijalankan sekali
* Hanya mendukung pengguna anonim
* Menghasilkan hasil pencarian seharusnya cepat
* Web crawler tidak boleh terjebak dalam infinite loop
    * Kami terjebak dalam infinite loop jika graph mengandung cycle
* 1 miliar tautan untuk di-crawl
    * Halaman perlu di-crawl secara teratur untuk memastikan kesegaran
    * Rata-rata refresh rate sekitar sekali seminggu, lebih sering untuk situs populer
        * 4 miliar tautan di-crawl setiap bulan
    * Rata-rata ukuran tersimpan per halaman web: 500 KB
        * Demi kesederhanaan, hitung perubahan sama dengan halaman baru
* 100 miliar pencarian per bulan

Latih penggunaan sistem yang lebih tradisional - jangan gunakan sistem yang sudah ada seperti [solr](http://lucene.apache.org/solr/) atau [nutch](http://nutch.apache.org/).

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* 2 PB konten halaman tersimpan per bulan
    * 500 KB per halaman * 4 miliar tautan di-crawl per bulan
    * 72 PB konten halaman tersimpan dalam 3 tahun
* 1.600 request tulis per detik
* 40.000 request pencarian per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi web crawler](../../../assets/diagrams/sdp_id_9daa3a44c81d51bff2fb.png)

<span class="diagram-caption" data-diagram="web-crawler-step2">Keterangan: Desain awal web crawler: Client memanggil Web Server, yang melayani Query API. Reverse Index Service dan Document Service menjawab query dari hasil crawl. Crawler Service menyimpan hasil crawl ke NoSQL, lalu menaruh tugas ke Queue untuk Reverse Index Service dan Queue untuk Document Service.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-service-crawls-a-list-of-urls"></a>

### Use case: Layanan melakukan crawl pada daftar url

Kami akan mengasumsikan kami memiliki daftar awal `links_to_crawl` yang pada awalnya diperingkat berdasarkan popularitas situs secara keseluruhan. Jika ini bukan asumsi yang wajar, kami dapat mengisi crawler dengan situs populer yang menaut ke konten luar seperti [Yahoo](https://www.yahoo.com/), [DMOZ](http://www.dmoz.org/), dll.

Kami akan menggunakan tabel `crawled_links` untuk menyimpan tautan yang telah diproses dan signature halamannya.

Kami dapat menyimpan `links_to_crawl` dan `crawled_links` di **NoSQL Database** key-value. Untuk tautan yang diperingkat di `links_to_crawl`, kami dapat menggunakan [Redis](https://redis.io/) dengan sorted set untuk mempertahankan peringkat tautan halaman. Kita sebaiknya membahas [use case dan trade-off antara memilih SQL atau NoSQL](../../../README-id.md#sql-or-nosql).

* **Crawler Service** memproses setiap tautan halaman dengan melakukan hal berikut dalam satu loop:
    * Mengambil tautan halaman berperingkat tertinggi untuk di-crawl
        * Memeriksa `crawled_links` di **NoSQL Database** untuk entri dengan signature halaman yang serupa
            * Jika kami memiliki halaman serupa, turunkan prioritas tautan halaman tersebut
                * Ini mencegah kami masuk ke cycle
                * Lanjutkan
            * Jika tidak, crawl tautan tersebut
                * Menambahkan job ke queue **Reverse Index Service** untuk menghasilkan [reverse index](https://en.wikipedia.org/wiki/Search_engine_indexing)
                * Menambahkan job ke queue **Document Service** untuk menghasilkan title dan snippet statis
                * Menghasilkan signature halaman
                * Menghapus tautan dari `links_to_crawl` di **NoSQL Database**
                * Memasukkan tautan halaman dan signature ke `crawled_links` di **NoSQL Database**

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

`PagesDataStore` adalah abstraksi di dalam **Crawler Service** yang menggunakan **NoSQL Database**:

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

`Page` adalah abstraksi di dalam **Crawler Service** yang merangkum halaman, isinya, url anak, dan signature:

```python
class Page(object):

    def __init__(self, url, contents, child_urls, signature):
        self.url = url
        self.contents = contents
        self.child_urls = child_urls
        self.signature = signature
```

`Crawler` adalah kelas utama di dalam **Crawler Service**, tersusun dari `Page` dan `PagesDataStore`.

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

Kami perlu berhati-hati agar web crawler tidak terjebak dalam infinite loop, yang terjadi ketika graph mengandung cycle.

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Kami ingin menghapus url duplikat:

* Untuk daftar yang lebih kecil kami dapat menggunakan sesuatu seperti `sort | unique`
* Dengan 1 miliar tautan untuk di-crawl, kami dapat menggunakan **MapReduce** untuk hanya mengeluarkan entri yang frekuensinya 1

```python
class RemoveDuplicateUrls(MRJob):

    def mapper(self, _, line):
        yield line, 1

    def reducer(self, key, values):
        total = sum(values)
        if total == 1:
            yield key, total
```

Mendeteksi konten duplikat lebih kompleks. Kami dapat menghasilkan signature berdasarkan isi halaman dan membandingkan kedua signature tersebut untuk kesamaan. Beberapa algoritma potensial adalah [Jaccard index](https://en.wikipedia.org/wiki/Jaccard_index) dan [cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity).

<a id="determining-when-to-update-the-crawl-results"></a>

### Menentukan kapan memperbarui hasil crawl

Halaman perlu di-crawl secara teratur untuk memastikan kesegaran. Hasil crawl dapat memiliki field `timestamp` yang menunjukkan terakhir kali halaman di-crawl. Setelah periode waktu default, misalnya satu minggu, semua halaman sebaiknya diperbarui. Situs yang sering diperbarui atau lebih populer dapat diperbarui dalam interval yang lebih pendek.

Meskipun kami tidak akan membahas detail analytics, kami dapat melakukan beberapa data mining untuk menentukan mean time sebelum halaman tertentu diperbarui, dan menggunakan statistik itu untuk menentukan seberapa sering halaman tersebut perlu di-crawl ulang.

Kami juga mungkin memilih untuk mendukung file `Robots.txt` yang memberi webmaster kendali atas frekuensi crawl.

<a id="use-case-user-inputs-a-search-term-and-sees-a-list-of-relevant-pages-with-titles-and-snippets"></a>

### Use case: Pengguna memasukkan term pencarian dan melihat daftar halaman relevan dengan title dan snippet

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Query API**
* Server **Query API** melakukan hal berikut:
    * Mengurai query
        * Menghapus markup
        * Memecah teks menjadi term
        * Memperbaiki typo
        * Menormalisasi kapitalisasi
        * Mengonversi query agar menggunakan operasi boolean
    * Menggunakan **Reverse Index Service** untuk mencari dokumen yang cocok dengan query
        * **Reverse Index Service** memberi peringkat hasil yang cocok dan mengembalikan yang teratas
    * Menggunakan **Document Service** untuk mengembalikan title dan snippet

Kami akan menggunakan [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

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

Untuk komunikasi internal, kami dapat menggunakan [Remote Procedure Calls](../../../README-id.md#remote-procedure-call-rpc).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

![Desain web crawler](../../../assets/diagrams/sdp_id_e7cf3121a4e1da52df5d.png)

<span class="diagram-caption" data-diagram="bwxptqa">Keterangan: Desain akhir web crawler: Web Server memanggil Query API, yang membaca hasil dari Reverse Index Service dan Document Service dengan bantuan Memory Cache. Crawler Service menyimpan halaman ke NoSQL, lalu menaruh tugas ke Queue untuk Reverse Index Service dan Queue untuk Document Service. Garis putus-putus menandai alur pencarian pengguna, sedangkan garis penuh menandai alur data crawler.</span>

**Penting: Jangan langsung melompat ke desain final dari desain awal!**

Nyatakan bahwa Anda akan 1) **Benchmark/Load Test**, 2) **Profile** untuk mencari bottleneck, 3) menangani bottleneck sambil mengevaluasi alternatif dan trade-off, dan 4) mengulanginya. Lihat [Merancang sistem yang melakukan scaling ke jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

Penting untuk membahas bottleneck apa yang mungkin Anda temui dengan desain awal dan bagaimana Anda mungkin menangani masing-masingnya. Misalnya, masalah apa yang ditangani dengan menambahkan **Load Balancer** dengan beberapa **Web Server**? **CDN**? **Master-Slave Replica**? Apa alternatif dan **Trade-Off** untuk masing-masing?

Kami akan memperkenalkan beberapa komponen untuk melengkapi desain dan menangani masalah scalability. Load balancer internal tidak ditampilkan untuk mengurangi kerumitan.

*Untuk menghindari pengulangan pembahasan*, rujuk [topik system design](../../../README-id.md#index-of-system-design-topics) berikut untuk poin pembahasan utama, trade-off, dan alternatif:

* [DNS](../../../README-id.md#domain-name-system)
* [Load balancer](../../../README-id.md#load-balancer)
* [Horizontal scaling](../../../README-id.md#horizontal-scaling)
* [Web server (reverse proxy)](../../../README-id.md#reverse-proxy-web-server)
* [API server (application layer)](../../../README-id.md#application-layer)
* [Cache](../../../README-id.md#cache)
* [NoSQL](../../../README-id.md#nosql)
* [Consistency patterns](../../../README-id.md#consistency-patterns)
* [Availability patterns](../../../README-id.md#availability-patterns)

Beberapa pencarian sangat populer, sementara yang lain hanya dijalankan sekali. Query populer dapat disajikan dari **Memory Cache** seperti Redis atau Memcached untuk mengurangi waktu respons dan menghindari overload pada **Reverse Index Service** dan **Document Service**. **Memory Cache** juga berguna untuk menangani traffic yang tidak terdistribusi merata dan lonjakan traffic. Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>

Berikut beberapa optimasi lain untuk **Crawling Service**:

* Untuk menangani ukuran data dan beban request, **Reverse Index Service** dan **Document Service** kemungkinan perlu banyak menggunakan sharding dan federation.
* DNS lookup dapat menjadi bottleneck, **Crawler Service** dapat menyimpan DNS lookup sendiri yang diperbarui secara berkala
* **Crawler Service** dapat meningkatkan performa dan mengurangi penggunaan memori dengan menjaga banyak koneksi terbuka sekaligus, yang disebut [connection pooling](https://en.wikipedia.org/wiki/Connection_pool)
    * Beralih ke [UDP](../../../README-id.md#user-datagram-protocol-udp) juga dapat meningkatkan performa
* Web crawling intensif bandwidth, pastikan bandwidth cukup untuk mempertahankan throughput tinggi
<a id="additional-talking-points"></a>

## Poin pembahasan tambahan

> Topik tambahan untuk ditelusuri, tergantung ruang lingkup masalah dan waktu yang tersisa.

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

* Di mana melakukan cache
    * [Client caching](../../../README-id.md#client-caching)
    * [CDN caching](../../../README-id.md#cdn-caching)
    * [Web server caching](../../../README-id.md#web-server-caching)
    * [Database caching](../../../README-id.md#database-caching)
    * [Application caching](../../../README-id.md#application-caching)
* Apa yang di-cache
    * [Caching pada level query database](../../../README-id.md#caching-at-the-database-query-level)
    * [Caching pada level objek](../../../README-id.md#caching-at-the-object-level)
* Kapan memperbarui cache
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

Rujuk [bagian keamanan](../../../README-id.md#security).

<a id="latency-numbers"></a>

### Angka latency

Lihat [Angka latency yang harus diketahui setiap programmer](../../../README-id.md#latency-numbers-every-programmer-should-know).

<a id="ongoing"></a>

### Berkelanjutan

* Terus lakukan benchmarking dan monitoring sistem Anda untuk menangani bottleneck saat muncul
* Scaling adalah proses iteratif
