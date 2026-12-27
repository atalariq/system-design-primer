---
layout: reader
lang: id
title: "Rancang timeline dan pencarian Twitter"
---

<a id="design-the-twitter-timeline-and-search"></a>

# Rancang timeline dan pencarian Twitter

*Catatan: Dokumen ini langsung menautkan ke bagian terkait di [topik system design](../../../README-id.md#index-of-system-design-topics) supaya tidak ada pengulangan. Baca konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatifnya.*

**Rancang feed Facebook** dan **Rancang pencarian Facebook** adalah pertanyaan yang serupa.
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

* **Pengguna** memposting tweet
    * **Layanan** mengirimkan tweet ke follower, disertai push notification dan email
* **Pengguna** melihat user timeline (aktivitas pengguna itu sendiri)
* **Pengguna** melihat home timeline (aktivitas orang yang diikuti pengguna)
* **Pengguna** mencari kata kunci
* **Layanan** punya high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* **Layanan** mengirimkan tweet ke Twitter Firehose dan stream lainnya
* **Layanan** menyaring tweet berdasarkan pengaturan visibilitas pengguna
    * Sembunyikan @reply jika pengguna tidak juga mengikuti orang yang dibalas
    * Patuhi pengaturan 'hide retweets'
* Analytics

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

Umum

* Traffic tidak tersebar merata
* Memposting tweet harus cepat
    * Fan-out tweet ke semua follower harus cepat, kecuali jika follower Anda jutaan
* 100 juta pengguna aktif
* 500 juta tweet per hari atau 15 miliar tweet per bulan
    * Rata-rata setiap tweet di-fan-out ke 10 penerima
    * Total 5 miliar pengiriman tweet lewat fan-out per hari
    * 150 miliar pengiriman tweet lewat fan-out per bulan
* 250 miliar request baca per bulan
* 10 miliar pencarian per bulan

Timeline

* Melihat timeline harus cepat
* Twitter lebih banyak dibaca daripada ditulis
    * Optimalkan supaya tweet bisa dibaca dengan cepat
* Penerimaan tweet didominasi penulisan

Pencarian

* Pencarian harus cepat
* Pencarian didominasi pembacaan

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

* Ukuran per tweet:
    * `tweet_id` - 8 byte
    * `user_id` - 32 byte
    * `text` - 140 byte
    * `media` - rata-rata 10 KB
    * Total: ~10 KB
* 150 TB konten tweet baru per bulan
    * 10 KB per tweet * 500 juta tweet per hari * 30 hari per bulan
    * 5,4 PB konten tweet baru dalam 3 tahun
* 100 ribu request baca per detik
    * 250 miliar request baca per bulan * (400 request per detik / 1 miliar request per bulan)
* 6.000 tweet per detik
    * 15 miliar tweet per bulan * (400 request per detik / 1 miliar request per bulan)
* 60 ribu pengiriman tweet lewat fan-out per detik
    * 150 miliar pengiriman tweet lewat fan-out per bulan * (400 request per detik / 1 miliar request per bulan)
* 4.000 request pencarian per detik
    * 10 miliar pencarian per bulan * (400 request per detik / 1 miliar request per bulan)

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi Twitter](../../../assets/diagrams/sdp_id_f658301956e39993fc16.png)

<span class="diagram-caption" data-diagram="twitter-step2">Keterangan: Desain awal Twitter: Client memanggil Web Server, yang melayani Read API, Write API, dan Search API. Layanan pendukungnya adalah Tweet Info Service, Timeline Service, Fan Out Service, User Graph Service, User Info Service, Search Service, dan Notification Service. Data disimpan di MySQL dan Object Store; Memory Cache menampung timeline dan melayani pembacaan.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-user-posts-a-tweet"></a>

### Use case: Pengguna memposting tweet

Kita bisa menyimpan tweet milik pengguna sendiri di [relational database](../../../README-id.md#relational-database-management-system-rdbms) untuk mengisi user timeline (aktivitas pengguna itu sendiri). Sebaiknya kita membahas [use case dan trade-off antara SQL dan NoSQL](../../../README-id.md#sql-or-nosql).

Mengirimkan tweet dan menyusun home timeline (aktivitas orang yang diikuti pengguna) lebih rumit. Fan-out tweet ke semua follower (60 ribu pengiriman tweet per detik) akan membebani [relational database](../../../README-id.md#relational-database-management-system-rdbms) tradisional secara berlebihan. Kemungkinan besar kita perlu memilih data store dengan penulisan cepat seperti **NoSQL database** atau **Memory Cache**. Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>

Kita bisa menyimpan media seperti foto atau video di **Object Store**.

* **Client** memposting tweet ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Write API**
* **Write API** menyimpan tweet di timeline pengguna pada **SQL database**
* **Write API** menghubungi **Fan Out Service**, yang melakukan hal berikut:
    * Meminta daftar follower pengguna, yang disimpan di **Memory Cache**, kepada **User Graph Service**
    * Menyimpan tweet di *home timeline milik follower pengguna* di **Memory Cache**
        * Operasi O(n): 1.000 follower = 1.000 lookup dan penyisipan
    * Menyimpan tweet di **Search Index Service** supaya bisa dicari dengan cepat
    * Menyimpan media di **Object Store**
    * Memakai **Notification Service** untuk mengirim push notification ke follower:
        * Memakai **Queue** (tidak digambarkan) untuk mengirim notifikasi secara asinkron

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

Jika **Memory Cache** kita adalah Redis, kita bisa memakai Redis list bawaan dengan struktur berikut:

```
           tweet n+2                   tweet n+1                   tweet n
| 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte |
| tweet_id  user_id  meta   | tweet_id  user_id  meta   | tweet_id  user_id  meta   |
```

Tweet baru akan ditaruh di **Memory Cache**, yang mengisi home timeline pengguna (aktivitas orang yang diikuti pengguna).

Kita akan memakai [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

```
$ curl -X POST --data '{ "user_id": "123", "auth_token": "ABC123", \
    "status": "hello world!", "media_ids": "ABC987" }' \
    https://twitter.com/api/v1/tweet
```

Respons:

```
{
    "created_at": "Wed Sep 05 00:37:15 +0000 2012",
    "status": "hello world!",
    "tweet_id": "987",
    "user_id": "123",
    ...
}
```

Untuk komunikasi internal, kita bisa memakai [Remote Procedure Call](../../../README-id.md#remote-procedure-call-rpc).

<a id="use-case-user-views-the-home-timeline"></a>

### Use case: Pengguna melihat home timeline

* **Client** mengirim request home timeline ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
* Server **Read API** menghubungi **Timeline Service**, yang melakukan hal berikut:
    * Mengambil data timeline yang tersimpan di **Memory Cache**, berisi id tweet dan id pengguna - O(1)
    * Mengirim query ke **Tweet Info Service** dengan [multiget](http://redis.io/commands/mget) untuk memperoleh info tambahan tentang id tweet - O(n)
    * Mengirim query ke **User Info Service** dengan multiget untuk memperoleh info tambahan tentang id pengguna - O(n)

REST API:

```
$ curl https://twitter.com/api/v1/home_timeline?user_id=123
```

Respons:

```
{
    "user_id": "456",
    "tweet_id": "123",
    "status": "foo"
},
{
    "user_id": "789",
    "tweet_id": "456",
    "status": "bar"
},
{
    "user_id": "789",
    "tweet_id": "579",
    "status": "baz"
},
```

<a id="use-case-user-views-the-user-timeline"></a>

### Use case: Pengguna melihat user timeline

* **Client** mengirim request user timeline ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
* **Read API** mengambil user timeline dari **SQL Database**

REST API-nya mirip dengan home timeline, hanya saja semua tweet berasal dari pengguna itu sendiri, bukan dari orang yang diikutinya.

<a id="use-case-user-searches-keywords"></a>

### Use case: Pengguna mencari kata kunci

* **Client** mengirim request pencarian ke **Web Server**
* **Web Server** meneruskan request ke server **Search API**
* **Search API** menghubungi **Search Service**, yang melakukan hal berikut:
    * Melakukan parsing/tokenisasi pada query input untuk menentukan apa yang perlu dicari
        * Menghapus markup
        * Memecah teks menjadi beberapa istilah
        * Memperbaiki typo
        * Menormalisasi kapitalisasi
        * Mengubah query supaya memakai operasi boolean
    * Mengirim query ke **Search Cluster** (misalnya [Lucene](https://lucene.apache.org/)) untuk memperoleh hasil:
        * Melakukan [scatter gather](../../../README-id.md#under-development) ke setiap server di cluster untuk mengetahui apakah ada hasil untuk query itu
        * Menggabungkan, memeringkat, mengurutkan, lalu mengembalikan hasilnya

REST API:

```
$ curl https://twitter.com/api/v1/search?query=hello+world
```

Responsnya mirip dengan home timeline, tetapi berisi tweet yang cocok dengan query yang diberikan.
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

![Arsitektur timeline dan pencarian Twitter](../../../assets/diagrams/sdp_id_c3a14a67452816f4eebb.png)

<span class="diagram-caption" data-diagram="jrubaf7">Keterangan: Desain akhir Twitter: Client memakai DNS dan CDN untuk konten statis; request dinamis masuk lewat Load Balancer ke Web Server. Web Server memanggil Read API, Write API, dan Search API. Read API memakai Timeline Service, yang mengambil data dari Tweet Info Service dan User Info Service; Write API memakai Fan Out Service, yang memakai User Graph Service; Search API memakai Search Service. Fan Out Service mengisi Notification Service dan Memory Cache, sedangkan Timeline Service juga membaca Memory Cache. Data tersimpan di SQL Read Replicas, SQL Write Master-Slave, dan Object Store.</span>

**Penting: Jangan langsung melompat dari desain awal ke desain akhir!**

Jelaskan bahwa Anda akan 1) melakukan **Benchmark/Load Test**, 2) melakukan **Profiling** untuk menemukan bottleneck, 3) mengatasi bottleneck sambil mengevaluasi alternatif dan trade-off, lalu 4) mengulanginya. Lihat [Rancang sistem yang bisa menangani jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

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

**Fanout Service** berpotensi menjadi bottleneck. Untuk pengguna Twitter dengan jutaan follower, proses fan-out tweet bisa memakan waktu beberapa menit. Ini bisa menyebabkan race condition dengan @reply terhadap tweet itu, yang bisa dikurangi dengan mengurutkan ulang tweet saat disajikan.

Kita juga bisa menghindari fan-out tweet dari pengguna yang follower-nya sangat banyak. Sebagai gantinya, kita mencari tweet mereka, menggabungkan hasil pencarian itu dengan home timeline pengguna, lalu mengurutkan ulang tweet saat disajikan.

Optimasi tambahan antara lain:

* Simpan hanya beberapa ratus tweet untuk setiap home timeline di **Memory Cache**
* Simpan hanya info home timeline milik pengguna aktif di **Memory Cache**
    * Jika pengguna tidak aktif selama 30 hari terakhir, kita bisa menyusun ulang timeline-nya dari **SQL Database**
        * Tanyakan kepada **User Graph Service** siapa saja yang diikuti pengguna
        * Ambil tweet dari **SQL Database** dan tambahkan ke **Memory Cache**
* Simpan hanya tweet satu bulan di **Tweet Info Service**
* Simpan hanya pengguna aktif di **User Info Service**
* **Search Cluster** kemungkinan besar perlu menyimpan tweet di memori supaya latency tetap rendah

Kita juga perlu mengatasi bottleneck di **SQL Database**.

Meskipun **Memory Cache** seharusnya mengurangi beban database, kecil kemungkinan **SQL Read Replica** saja cukup untuk menangani cache miss. Kemungkinan besar kita perlu menerapkan pola SQL scaling tambahan.

Volume penulisan yang tinggi akan membuat satu **SQL Write Master-Slave** kewalahan, sehingga teknik scaling tambahan juga diperlukan.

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
