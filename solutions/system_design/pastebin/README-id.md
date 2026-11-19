---
layout: reader
lang: id
title: "Rancang Pastebin.com (atau Bit.ly)"
---

<a id="design-pastebincom-or-bitly"></a>

# Rancang Pastebin.com (atau Bit.ly)

*Catatan: Dokumen ini menautkan langsung ke area relevan yang ada di [topik system design](../../../README-id.md#index-of-system-design-topics) untuk menghindari duplikasi. Rujuk konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatif.*

**Rancang Bit.ly** - adalah pertanyaan serupa, hanya saja pastebin memerlukan penyimpanan isi paste alih-alih url asli yang belum dipendekkan.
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

* **Pengguna** memasukkan blok teks dan mendapatkan tautan yang dihasilkan secara acak
    * Kedaluwarsa
        * Pengaturan default tidak kedaluwarsa
        * Dapat secara opsional menetapkan kedaluwarsa berbasis waktu
* **Pengguna** memasukkan url paste dan melihat isinya
* **Pengguna** bersifat anonim
* **Layanan** melacak analytics halaman
    * Statistik kunjungan bulanan
* **Layanan** menghapus paste yang kedaluwarsa
* **Layanan** memiliki high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* **Pengguna** mendaftar akun
    * **Pengguna** memverifikasi email
* **Pengguna** login ke akun terdaftar
    * **Pengguna** mengedit dokumen
* **Pengguna** dapat mengatur visibilitas
* **Pengguna** dapat mengatur shortlink

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

* Traffic tidak terdistribusi secara merata
* Mengikuti short link seharusnya cepat
* Paste hanya berupa teks
* Analytics page view tidak perlu realtime
* 10 juta pengguna
* 10 juta write paste per bulan
* 100 juta read paste per bulan
* Rasio baca:tulis 10:1

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* Ukuran per paste
    * 1 KB konten per paste
    * `shortlink` - 7 bytes
    * `expiration_length_in_minutes` - 4 bytes
    * `created_at` - 5 bytes
    * `paste_path` - 255 bytes
    * total = ~1,27 KB
* 12,7 GB konten paste baru per bulan
    * 1,27 KB per paste * 10 juta paste per bulan
    * ~450 GB konten paste baru dalam 3 tahun
    * 360 juta shortlink dalam 3 tahun
    * Asumsikan sebagian besar merupakan paste baru, bukan pembaruan paste yang sudah ada
* 4 write paste per detik secara rata-rata
* 40 request baca per detik secara rata-rata

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi Pastebin](../../../assets/diagrams/sdp_id_64cfcc1b99fa41050fc9.png)

<span class="diagram-caption" data-diagram="pastebin-step2">Keterangan: Desain awal Pastebin: Client memanggil Web Server, yang meneruskan permintaan ke Write API dan Read API. Analytics mengolah log Web Server secara batch, bukan berada di jalur permintaan. Penyimpanan masih berupa satu basis data SQL dan satu Object Store.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-user-enters-a-block-of-text-and-gets-a-randomly-generated-link"></a>

### Use case: Pengguna memasukkan blok teks dan mendapatkan tautan yang dihasilkan secara acak

Kami dapat menggunakan [relational database](../../../README-id.md#relational-database-management-system-rdbms) sebagai hash table besar, memetakan url yang dihasilkan ke file server dan path yang berisi file paste.

Alih-alih mengelola file server, kami dapat menggunakan **Object Store** terkelola seperti Amazon S3 atau [NoSQL document store](../../../README-id.md#document-store).

Sebagai alternatif relational database yang berperan sebagai hash table besar, kami dapat menggunakan [NoSQL key-value store](../../../README-id.md#key-value-store). Kita sebaiknya membahas [trade-off antara memilih SQL atau NoSQL](../../../README-id.md#sql-or-nosql). Pembahasan berikut menggunakan pendekatan relational database.

* **Client** mengirim request create paste ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Write API**
* Server **Write API** melakukan hal berikut:
    * Menghasilkan url unik
        * Memeriksa keunikan url dengan mencari duplikat di **SQL Database**
        * Jika url tidak unik, ia menghasilkan url lain
        * Jika kami mendukung url kustom, kami dapat menggunakan url yang diberikan pengguna (juga memeriksa duplikat)
    * Menyimpan ke tabel `pastes` di **SQL Database**
    * Menyimpan data paste ke **Object Store**
    * Mengembalikan url

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Tabel `pastes` bisa memiliki struktur berikut:

```
shortlink char(7) NOT NULL
expiration_length_in_minutes int NOT NULL
created_at datetime NOT NULL
paste_path varchar(255) NOT NULL
PRIMARY KEY(shortlink)
```

Menetapkan primary key berdasarkan kolom `shortlink` membuat [index](../../../README-id.md#use-good-indices) yang digunakan database untuk menegakkan keunikan. Kami akan membuat index tambahan pada `created_at` untuk mempercepat lookup (waktu logaritmik alih-alih memindai seluruh tabel) dan untuk menjaga data tetap di memori. Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>

Untuk menghasilkan url unik, kami dapat:

* Mengambil hash [**MD5**](https://en.wikipedia.org/wiki/MD5) dari ip_address + timestamp pengguna
    * MD5 adalah fungsi hashing yang banyak digunakan dan menghasilkan nilai hash 128-bit
    * MD5 terdistribusi secara merata
    * Sebagai alternatif, kami juga dapat mengambil hash MD5 dari data yang dihasilkan secara acak
* Mengodekan hash MD5 dengan [**Base 62**](https://www.kerstner.at/2012/07/shortening-strings-using-base-62-encoding/)
    * Base 62 mengodekan ke `[a-zA-Z0-9]` yang cocok untuk url, menghilangkan kebutuhan escaping karakter khusus
    * Hanya ada satu hasil hash untuk input asli dan Base 62 bersifat deterministik (tanpa randomness)
    * Base 64 adalah encoding populer lainnya tetapi menimbulkan masalah untuk url karena karakter tambahan `+` dan `/`
    * [Pseudocode Base 62](http://stackoverflow.com/questions/742013/how-to-code-a-url-shortener) berikut berjalan dalam waktu O(k) dengan k adalah jumlah digit = 7:

```python
def base_encode(num, base=62):
    digits = []
    while num > 0
      remainder = modulo(num, base)
      digits.push(remainder)
      num = divide(num, base)
    digits = digits.reverse
```

* Mengambil 7 karakter pertama dari output, yang menghasilkan 62^7 kemungkinan nilai dan seharusnya cukup untuk menangani constraint kami sebesar 360 juta shortlink dalam 3 tahun:

```python
url = base_encode(md5(ip_address+timestamp))[:URL_LENGTH]
```

Kami akan menggunakan [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

```
$ curl -X POST --data '{ "expiration_length_in_minutes": "60", \
    "paste_contents": "Hello World!" }' https://pastebin.com/api/v1/paste
```

Respons:

```
{
    "shortlink": "foobar"
}
```

Untuk komunikasi internal, kami dapat menggunakan [Remote Procedure Calls](../../../README-id.md#remote-procedure-call-rpc).

<a id="use-case-user-enters-a-pastes-url-and-views-the-contents"></a>

### Use case: Pengguna memasukkan url paste dan melihat isinya

* **Client** mengirim request get paste ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
* Server **Read API** melakukan hal berikut:
    * Memeriksa **SQL Database** untuk url yang dihasilkan
        * Jika url ada di **SQL Database**, ambil isi paste dari **Object Store**
        * Jika tidak, kembalikan pesan error kepada pengguna

REST API:

```
$ curl https://pastebin.com/api/v1/paste?shortlink=foobar
```

Respons:

```
{
    "paste_contents": "Hello World"
    "created_at": "YYYY-MM-DD HH:MM:SS"
    "expiration_length_in_minutes": "60"
}
```

<a id="use-case-service-tracks-analytics-of-pages"></a>

### Use case: Layanan melacak analytics halaman

Karena analytics realtime bukan persyaratan, kami dapat cukup menjalankan **MapReduce** pada log **Web Server** untuk menghasilkan hit count.

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

```python
class HitCounts(MRJob):

    def extract_url(self, line):
        """Extract the generated url from the log line."""
        ...

    def extract_year_month(self, line):
        """Return the year and month portions of the timestamp."""
        ...

    def mapper(self, _, line):
        """Parse each log line, extract and transform relevant lines.

        Emit key value pairs of the form:

        (2016-01, url0), 1
        (2016-01, url0), 1
        (2016-01, url1), 1
        """
        url = self.extract_url(line)
        period = self.extract_year_month(line)
        yield (period, url), 1

    def reducer(self, key, values):
        """Sum values for each key.

        (2016-01, url0), 2
        (2016-01, url1), 1
        """
        yield key, sum(values)
```

<a id="use-case-service-deletes-expired-pastes"></a>

### Use case: Layanan menghapus paste yang kedaluwarsa

Untuk menghapus paste yang kedaluwarsa, kami dapat cukup memindai **SQL Database** untuk semua entri yang timestamp kedaluwarsanya lebih lama daripada timestamp saat ini. Semua entri yang kedaluwarsa kemudian akan dihapus (atau ditandai sebagai kedaluwarsa) dari tabel.
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

![Arsitektur akhir Pastebin](../../../assets/diagrams/sdp_id_a978d3792ad7088935f8.png)

<span class="diagram-caption" data-diagram="4edxg0t">Keterangan: Alur desain akhir Pastebin: Client diarahkan oleh DNS dan dilayani CDN, lalu Load Balancer meneruskan permintaan ke Web Server. Web Server melayani Write API dan Read API; Analytics mengolah log secara batch. Read API memakai Memory Cache, sedangkan data permanen tersebar ke SQL Write Master-Slave, SQL Read Replicas, SQL Analytics, dan Object Store.</span>

**Penting: Jangan langsung melompat ke desain final dari desain awal!**

Nyatakan bahwa Anda akan melakukannya secara iteratif: 1) **Benchmark/Load Test**, 2) **Profile** untuk mencari bottleneck, 3) menangani bottleneck sambil mengevaluasi alternatif dan trade-off, dan 4) mengulanginya. Lihat [Merancang sistem yang melakukan scaling ke jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

Penting untuk membahas bottleneck apa yang mungkin Anda temui dengan desain awal dan bagaimana Anda mungkin menangani masing-masingnya. Misalnya, masalah apa yang ditangani dengan menambahkan **Load Balancer** dengan beberapa **Web Server**? **CDN**? **Master-Slave Replica**? Apa alternatif dan **Trade-Off** untuk masing-masing?

Kami akan memperkenalkan beberapa komponen untuk melengkapi desain dan menangani masalah scalability. Load balancer internal tidak ditampilkan untuk mengurangi kerumitan.

*Untuk menghindari pengulangan pembahasan*, rujuk [topik system design](../../../README-id.md#index-of-system-design-topics) berikut untuk poin pembahasan utama, trade-off, dan alternatif:

* [DNS](../../../README-id.md#domain-name-system)
* [CDN](../../../README-id.md#content-delivery-network)
* [Load balancer](../../../README-id.md#load-balancer)
* [Horizontal scaling](../../../README-id.md#horizontal-scaling)
* [Web server (reverse proxy)](../../../README-id.md#reverse-proxy-web-server)
* [API server (application layer)](../../../README-id.md#application-layer)
* [Cache](../../../README-id.md#cache)
* [Relational database management system (RDBMS)](../../../README-id.md#relational-database-management-system-rdbms)
* [SQL write master-slave failover](../../../README-id.md#fail-over)
* [Master-slave replication](../../../README-id.md#master-slave-replication)
* [Consistency patterns](../../../README-id.md#consistency-patterns)
* [Availability patterns](../../../README-id.md#availability-patterns)

**Analytics Database** dapat menggunakan solusi data warehousing seperti Amazon Redshift atau Google BigQuery.

**Object Store** seperti Amazon S3 dapat dengan nyaman menangani constraint 12,7 GB konten baru per bulan.

Untuk menangani 40 request baca *rata-rata* per detik (lebih tinggi pada puncak), traffic untuk konten populer sebaiknya ditangani oleh **Memory Cache** alih-alih database. **Memory Cache** juga berguna untuk menangani traffic yang tidak terdistribusi merata dan lonjakan traffic. **SQL Read Replica** sebaiknya dapat menangani cache miss, selama replica tidak terbebani oleh replikasi write.

4 write paste *rata-rata* per detik (dengan puncak yang lebih tinggi) seharusnya dapat dilakukan oleh satu **SQL Write Master-Slave**. Jika tidak, kami perlu menerapkan pola SQL scaling tambahan:

* [Federation](../../../README-id.md#federation)
* [Sharding](../../../README-id.md#sharding)
* [Denormalization](../../../README-id.md#denormalization)
* [SQL Tuning](../../../README-id.md#sql-tuning)

Kami juga sebaiknya mempertimbangkan memindahkan sebagian data ke **NoSQL Database**.
<a id="additional-talking-points"></a>

## Poin pembahasan tambahan

> Topik tambahan untuk ditelusuri, tergantung ruang lingkup masalah dan waktu yang tersisa.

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
