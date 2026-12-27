---
layout: reader
lang: id
title: "Rancang Pastebin.com (atau Bit.ly)"
---

<a id="design-pastebincom-or-bitly"></a>

# Rancang Pastebin.com (atau Bit.ly)

*Catatan: Dokumen ini langsung menautkan ke bagian terkait di [topik system design](../../../README-id.md#index-of-system-design-topics) supaya tidak ada pengulangan. Baca konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatifnya.*

**Rancang Bit.ly** - pertanyaannya serupa, hanya saja pastebin perlu menyimpan isi paste, bukan url asli yang belum dipendekkan.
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

* **Pengguna** memasukkan blok teks dan memperoleh tautan yang dibuat secara acak
    * Kedaluwarsa
        * Secara default tidak kedaluwarsa
        * Batas waktu kedaluwarsa bisa ditentukan secara opsional
* **Pengguna** memasukkan url paste dan melihat isinya
* **Pengguna** bersifat anonim
* **Layanan** melacak analytics halaman
    * Statistik kunjungan bulanan
* **Layanan** menghapus paste yang kedaluwarsa
* **Layanan** punya high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* **Pengguna** mendaftar akun
    * **Pengguna** memverifikasi email
* **Pengguna** login ke akun yang sudah terdaftar
    * **Pengguna** mengedit dokumen
* **Pengguna** bisa mengatur visibilitas
* **Pengguna** bisa menentukan shortlink

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

* Traffic tidak tersebar merata
* Membuka shortlink harus cepat
* Paste hanya berupa teks
* Analytics kunjungan halaman tidak perlu realtime
* 10 juta pengguna
* 10 juta penulisan paste per bulan
* 100 juta pembacaan paste per bulan
* Rasio baca banding tulis 10:1

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

* Ukuran per paste
    * 1 KB isi per paste
    * `shortlink` - 7 byte
    * `expiration_length_in_minutes` - 4 byte
    * `created_at` - 5 byte
    * `paste_path` - 255 byte
    * total = ~1,27 KB
* 12,7 GB isi paste baru per bulan
    * 1,27 KB per paste * 10 juta paste per bulan
    * ~450 GB isi paste baru dalam 3 tahun
    * 360 juta shortlink dalam 3 tahun
    * Anggap sebagian besar adalah paste baru, bukan pembaruan paste yang sudah ada
* Rata-rata 4 penulisan paste per detik
* Rata-rata 40 request baca per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi Pastebin](../../../assets/diagrams/sdp_id_64cfcc1b99fa41050fc9.png)

<span class="diagram-caption" data-diagram="pastebin-step2">Keterangan: Desain awal Pastebin: Client memanggil Web Server, yang meneruskan request ke Write API dan Read API. Analytics mengolah log Web Server secara batch, bukan berada di jalur request. Penyimpanan masih berupa satu database SQL dan satu Object Store.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-user-enters-a-block-of-text-and-gets-a-randomly-generated-link"></a>

### Use case: Pengguna memasukkan blok teks dan memperoleh tautan yang dibuat secara acak

Kita bisa memakai [relational database](../../../README-id.md#relational-database-management-system-rdbms) sebagai hash table besar yang memetakan url yang dibuat ke file server dan path tempat berkas paste berada.

Daripada mengelola file server sendiri, kita bisa memakai **Object Store** terkelola seperti Amazon S3 atau [NoSQL document store](../../../README-id.md#document-store).

Sebagai alternatif relational database yang berperan sebagai hash table besar, kita bisa memakai [NoSQL key-value store](../../../README-id.md#key-value-store). Sebaiknya kita membahas [trade-off antara SQL dan NoSQL](../../../README-id.md#sql-or-nosql). Pembahasan berikut memakai pendekatan relational database.

* **Client** mengirim request pembuatan paste ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Write API**
* Server **Write API** melakukan hal berikut:
    * Membuat url unik
        * Memeriksa apakah url itu unik dengan mencari duplikatnya di **SQL Database**
        * Jika tidak unik, membuat url lain
        * Jika url kustom didukung, kita bisa memakai url dari pengguna (duplikatnya juga perlu diperiksa)
    * Menyimpannya ke tabel `pastes` di **SQL Database**
    * Menyimpan data paste ke **Object Store**
    * Mengembalikan url itu

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

Struktur tabel `pastes` bisa seperti berikut:

```
shortlink char(7) NOT NULL
expiration_length_in_minutes int NOT NULL
created_at datetime NOT NULL
paste_path varchar(255) NOT NULL
PRIMARY KEY(shortlink)
```

Menjadikan kolom `shortlink` sebagai primary key akan membuat [index](../../../README-id.md#use-good-indices) yang dipakai database untuk menjamin keunikan. Kita akan membuat index tambahan pada `created_at` untuk mempercepat lookup (waktu logaritmik, bukan memindai seluruh tabel) dan menjaga data tetap di memori. Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>

Untuk membuat url unik, kita bisa:

* Mengambil hash [**MD5**](https://en.wikipedia.org/wiki/MD5) dari ip_address pengguna + timestamp
    * MD5 adalah hashing function yang banyak dipakai dan menghasilkan nilai hash 128-bit
    * Hasil MD5 tersebar merata
    * Sebagai alternatif, kita juga bisa mengambil hash MD5 dari data yang dibuat secara acak
* Mengodekan hash MD5 dengan [**Base 62**](https://www.kerstner.at/2012/07/shortening-strings-using-base-62-encoding/)
    * Base 62 menghasilkan karakter `[a-zA-Z0-9]`, yang cocok untuk url karena tidak ada karakter khusus yang perlu di-escape
    * Hanya ada satu hasil hash untuk input asli, dan Base 62 bersifat deterministik (tidak ada unsur acak)
    * Base 64 adalah encoding populer lain, tetapi menimbulkan masalah di url karena ada karakter tambahan `+` dan `/`
    * [Pseudocode Base 62](http://stackoverflow.com/questions/742013/how-to-code-a-url-shortener) berikut berjalan dalam waktu O(k), dengan k adalah jumlah digit = 7:

```python
def base_encode(num, base=62):
    digits = []
    while num > 0
      remainder = modulo(num, base)
      digits.push(remainder)
      num = divide(num, base)
    digits = digits.reverse
```

* Mengambil 7 karakter pertama dari output, sehingga ada 62^7 kemungkinan nilai; ini seharusnya cukup untuk constraint kita, yaitu 360 juta shortlink dalam 3 tahun:

```python
url = base_encode(md5(ip_address+timestamp))[:URL_LENGTH]
```

Kita akan memakai [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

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

Untuk komunikasi internal, kita bisa memakai [Remote Procedure Call](../../../README-id.md#remote-procedure-call-rpc).

<a id="use-case-user-enters-a-pastes-url-and-views-the-contents"></a>

### Use case: Pengguna memasukkan url paste dan melihat isinya

* **Client** mengirim request pengambilan paste ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
* Server **Read API** melakukan hal berikut:
    * Mencari url itu di **SQL Database**
        * Jika url ada di **SQL Database**, mengambil isi paste dari **Object Store**
        * Jika tidak, mengembalikan pesan error kepada pengguna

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

Karena analytics tidak harus realtime, kita cukup menjalankan **MapReduce** pada log **Web Server** untuk menghitung jumlah kunjungan.

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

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

Untuk menghapus paste yang kedaluwarsa, kita cukup memindai **SQL Database** dan mencari semua entri dengan timestamp kedaluwarsa yang lebih lama daripada timestamp saat ini. Semua entri itu lalu dihapus dari tabel (atau ditandai kedaluwarsa).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

![Arsitektur akhir Pastebin](../../../assets/diagrams/sdp_id_a978d3792ad7088935f8.png)

<span class="diagram-caption" data-diagram="4edxg0t">Keterangan: Alur desain akhir Pastebin: Client diarahkan oleh DNS dan dilayani CDN, lalu Load Balancer meneruskan request ke Web Server. Web Server melayani Write API dan Read API; Analytics mengolah log secara batch. Read API memakai Memory Cache, sedangkan data permanen tersebar ke SQL Write Master-Slave, SQL Read Replicas, SQL Analytics, dan Object Store.</span>

**Penting: Jangan langsung melompat dari desain awal ke desain akhir!**

Jelaskan bahwa Anda akan melakukannya secara iteratif: 1) lakukan **Benchmark/Load Test**, 2) lakukan **Profiling** untuk menemukan bottleneck, 3) atasi bottleneck sambil mengevaluasi alternatif dan trade-off, lalu 4) ulangi. Lihat [Rancang sistem yang bisa menangani jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

Penting untuk membahas bottleneck yang mungkin muncul di desain awal dan cara mengatasinya satu per satu. Misalnya, masalah apa yang teratasi dengan menambahkan **Load Balancer** dan beberapa **Web Server**? **CDN**? **Master-Slave Replica**? Apa alternatif dan **Trade-Off** masing-masing?

Kita akan menambahkan beberapa komponen untuk melengkapi desain dan mengatasi masalah scalability. Load balancer internal tidak ditampilkan supaya diagram tetap sederhana.

*Supaya pembahasan tidak berulang*, baca [topik system design](../../../README-id.md#index-of-system-design-topics) berikut untuk poin pembahasan utama, trade-off, dan alternatifnya:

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

**Analytics Database** bisa memakai solusi data warehouse seperti Amazon Redshift atau Google BigQuery.

**Object Store** seperti Amazon S3 bisa menangani constraint 12,7 GB konten baru per bulan dengan mudah.

Untuk menangani *rata-rata* 40 request baca per detik (lebih tinggi pada jam puncak), traffic konten populer sebaiknya dilayani **Memory Cache**, bukan database. **Memory Cache** juga berguna untuk menghadapi traffic yang tidak merata dan lonjakan traffic. **SQL Read Replica** seharusnya bisa menangani cache miss, selama replica tidak kewalahan mereplikasi penulisan.

*Rata-rata* 4 penulisan paste per detik (lebih tinggi pada jam puncak) seharusnya masih sanggup ditangani satu **SQL Write Master-Slave**. Jika tidak, kita perlu menerapkan pola SQL scaling tambahan:

* [Federation](../../../README-id.md#federation)
* [Sharding](../../../README-id.md#sharding)
* [Denormalization](../../../README-id.md#denormalization)
* [SQL Tuning](../../../README-id.md#sql-tuning)

Sebaiknya kita juga mempertimbangkan memindahkan sebagian data ke **NoSQL Database**.
<a id="additional-talking-points"></a>

## Poin pembahasan tambahan

> Topik tambahan yang bisa didalami, tergantung cakupan masalah dan waktu yang tersisa.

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
