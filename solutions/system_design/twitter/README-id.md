---
layout: reader
lang: id
title: "Rancang timeline dan pencarian Twitter"
---

<a id="design-the-twitter-timeline-and-search"></a>

# Rancang timeline dan pencarian Twitter

*Catatan: Dokumen ini menautkan langsung ke area relevan yang ada di [topik system design](../../../README-id.md#index-of-system-design-topics) untuk menghindari duplikasi. Rujuk konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatif.*

**Rancang feed Facebook** dan **Rancang pencarian Facebook** adalah pertanyaan serupa.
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

* **Pengguna** memposting tweet
    * **Layanan** mendorong tweet ke follower, mengirim push notification dan email
* **Pengguna** melihat user timeline (aktivitas dari pengguna)
* **Pengguna** melihat home timeline (aktivitas dari orang yang diikuti pengguna)
* **Pengguna** mencari kata kunci
* **Layanan** memiliki high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* **Layanan** mendorong tweet ke Twitter Firehose dan stream lainnya
* **Layanan** menyaring tweet berdasarkan pengaturan visibilitas pengguna
    * Sembunyikan @reply jika pengguna juga tidak mengikuti orang yang dibalas
    * Hormati pengaturan 'sembunyikan retweet'
* Analytics

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

Umum

* Traffic tidak terdistribusi secara merata
* Memposting tweet seharusnya cepat
    * Fan out tweet ke semua follower Anda seharusnya cepat, kecuali Anda memiliki jutaan follower
* 100 juta pengguna aktif
* 500 juta tweet per hari atau 15 miliar tweet per bulan
    * Setiap tweet rata-rata melakukan fanout ke 10 pengiriman
    * 5 miliar total tweet yang dikirim melalui fanout per hari
    * 150 miliar tweet yang dikirim melalui fanout per bulan
* 250 miliar request baca per bulan
* 10 miliar pencarian per bulan

Timeline

* Melihat timeline seharusnya cepat
* Twitter lebih read-heavy daripada write-heavy
    * Optimalkan untuk pembacaan tweet yang cepat
* Ingesting tweet bersifat write-heavy

Pencarian

* Mencari seharusnya cepat
* Pencarian bersifat read-heavy

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* Ukuran per tweet:
    * `tweet_id` - 8 bytes
    * `user_id` - 32 bytes
    * `text` - 140 bytes
    * `media` - rata-rata 10 KB
    * Total: ~10 KB
* 150 TB konten tweet baru per bulan
    * 10 KB per tweet * 500 juta tweet per hari * 30 hari per bulan
    * 5,4 PB konten tweet baru dalam 3 tahun
* 100 ribu request baca per detik
    * 250 miliar request baca per bulan * (400 request per detik / 1 miliar request per bulan)
* 6.000 tweet per detik
    * 15 miliar tweet per bulan * (400 request per detik / 1 miliar request per bulan)
* 60 ribu tweet yang dikirim melalui fanout per detik
    * 150 miliar tweet yang dikirim melalui fanout per bulan * (400 request per detik / 1 miliar request per bulan)
* 4.000 request pencarian per detik
    * 10 miliar pencarian per bulan * (400 request per detik / 1 miliar request per bulan)

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi Twitter](../../../assets/diagrams/sdp_id_f658301956e39993fc16.png)

<span class="diagram-caption" data-diagram="twitter-step2">Keterangan: Desain awal Twitter: Client memanggil Web Server, yang melayani Read API, Write API, dan Search API. Layanan pendukungnya adalah Tweet Info Service, Timeline Service, Fan Out Service, User Graph Service, User Info Service, Search Service, dan Notification Service. Data disimpan di MySQL dan Object Store; Memory Cache menampung timeline dan melayani pembacaan.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-user-posts-a-tweet"></a>

### Use case: Pengguna memposting tweet

Kami dapat menyimpan tweet pengguna sendiri untuk mengisi user timeline (aktivitas dari pengguna) di [relational database](../../../README-id.md#relational-database-management-system-rdbms). Kita sebaiknya membahas [use case dan trade-off antara memilih SQL atau NoSQL](../../../README-id.md#sql-or-nosql).

Mengirim tweet dan membangun home timeline (aktivitas dari orang yang diikuti pengguna) lebih rumit. Fan out tweet ke semua follower (60 ribu tweet yang dikirim melalui fanout per detik) akan membebani [relational database](../../../README-id.md#relational-database-management-system-rdbms) tradisional. Kami kemungkinan ingin memilih data store dengan write cepat seperti **NoSQL database** atau **Memory Cache**. Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>

Kami dapat menyimpan media seperti foto atau video di **Object Store**.

* **Client** memposting tweet ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Write API**
* **Write API** menyimpan tweet di timeline pengguna pada **SQL database**
* **Write API** menghubungi **Fan Out Service**, yang melakukan hal berikut:
    * Meng-query **User Graph Service** untuk menemukan follower pengguna yang tersimpan di **Memory Cache**
    * Menyimpan tweet di *home timeline follower pengguna* di **Memory Cache**
        * Operasi O(n): 1.000 follower = 1.000 lookup dan insert
    * Menyimpan tweet di **Search Index Service** agar pencarian cepat
    * Menyimpan media di **Object Store**
    * Menggunakan **Notification Service** untuk mengirim push notification ke follower:
        * Menggunakan **Queue** (tidak digambarkan) untuk mengirim notifikasi secara asinkron

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Jika **Memory Cache** kami adalah Redis, kami dapat menggunakan Redis list native dengan struktur berikut:

```
           tweet n+2                   tweet n+1                   tweet n
| 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte |
| tweet_id  user_id  meta   | tweet_id  user_id  meta   | tweet_id  user_id  meta   |
```

Tweet baru akan ditempatkan di **Memory Cache**, yang mengisi home timeline pengguna (aktivitas dari orang yang diikuti pengguna).

Kami akan menggunakan [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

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

Untuk komunikasi internal, kami dapat menggunakan [Remote Procedure Calls](../../../README-id.md#remote-procedure-call-rpc).

<a id="use-case-user-views-the-home-timeline"></a>

### Use case: Pengguna melihat home timeline

* **Client** memposting request home timeline ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
* Server **Read API** menghubungi **Timeline Service**, yang melakukan hal berikut:
    * Mendapatkan data timeline yang tersimpan di **Memory Cache**, berisi tweet id dan user id - O(1)
    * Meng-query **Tweet Info Service** dengan [multiget](http://redis.io/commands/mget) untuk memperoleh info tambahan tentang tweet id - O(n)
    * Meng-query **User Info Service** dengan multiget untuk memperoleh info tambahan tentang user id - O(n)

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

* **Client** memposting request user timeline ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
* **Read API** mengambil user timeline dari **SQL Database**

REST API-nya akan serupa dengan home timeline, hanya saja semua tweet berasal dari pengguna itu sendiri, bukan dari orang yang diikuti pengguna.

<a id="use-case-user-searches-keywords"></a>

### Use case: Pengguna mencari kata kunci

* **Client** mengirim request pencarian ke **Web Server**
* **Web Server** meneruskan request ke server **Search API**
* **Search API** menghubungi **Search Service**, yang melakukan hal berikut:
    * Mengurai/tokenize query input, menentukan apa yang perlu dicari
        * Menghapus markup
        * Memecah teks menjadi term
        * Memperbaiki typo
        * Menormalisasi kapitalisasi
        * Mengonversi query agar menggunakan operasi boolean
    * Meng-query **Search Cluster** (yaitu [Lucene](https://lucene.apache.org/)) untuk hasilnya:
        * [Scatter gather](../../../README-id.md#under-development) ke setiap server di cluster untuk menentukan apakah ada hasil untuk query
        * Menggabungkan, memberi peringkat, mengurutkan, dan mengembalikan hasil

REST API:

```
$ curl https://twitter.com/api/v1/search?query=hello+world
```

Responsnya akan serupa dengan home timeline, hanya saja berisi tweet yang cocok dengan query yang diberikan.
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

![Arsitektur timeline dan pencarian Twitter](../../../assets/diagrams/sdp_id_c3a14a67452816f4eebb.png)

<span class="diagram-caption" data-diagram="jrubaf7">Keterangan: Desain akhir Twitter: Client memakai DNS dan CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Web Server memanggil Read API, Write API, dan Search API. Read API memakai Timeline Service, yang mengambil data dari Tweet Info Service dan User Info Service; Write API memakai Fan Out Service, yang memakai User Graph Service; Search API memakai Search Service. Fan Out Service mengisi Notification Service dan Memory Cache, sedangkan Timeline Service juga membaca Memory Cache. Data tersimpan di SQL Read Replicas, SQL Write Master-Slave, dan Object Store.</span>

**Penting: Jangan langsung melompat ke desain final dari desain awal!**

Nyatakan bahwa Anda akan 1) **Benchmark/Load Test**, 2) **Profile** untuk mencari bottleneck, 3) menangani bottleneck sambil mengevaluasi alternatif dan trade-off, dan 4) mengulanginya. Lihat [Merancang sistem yang melakukan scaling ke jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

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

**Fanout Service** adalah potensi bottleneck. Pengguna Twitter dengan jutaan follower bisa memerlukan beberapa menit agar tweet mereka melewati proses fanout. Ini dapat menyebabkan race condition dengan @reply ke tweet, yang dapat kami mitigasi dengan mengurutkan ulang tweet pada waktu penyajian.

Kami juga dapat menghindari fan out tweet dari pengguna dengan banyak follower. Sebagai gantinya, kami dapat mencari tweet untuk pengguna dengan banyak follower, menggabungkan hasil pencarian dengan hasil home timeline pengguna, lalu mengurutkan ulang tweet pada waktu penyajian.

Optimasi tambahan meliputi:

* Simpan hanya beberapa ratus tweet untuk setiap home timeline di **Memory Cache**
* Simpan hanya info home timeline pengguna aktif di **Memory Cache**
    * Jika pengguna tidak aktif dalam 30 hari terakhir, kami dapat membangun ulang timeline dari **SQL Database**
        * Query **User Graph Service** untuk menentukan siapa yang diikuti pengguna
        * Ambil tweet dari **SQL Database** dan tambahkan ke **Memory Cache**
* Simpan hanya tweet selama satu bulan di **Tweet Info Service**
* Simpan hanya pengguna aktif di **User Info Service**
* **Search Cluster** kemungkinan perlu menyimpan tweet di memori agar latency tetap rendah

Kami juga ingin menangani bottleneck pada **SQL Database**.

Meskipun **Memory Cache** seharusnya mengurangi beban pada database, kecil kemungkinan **SQL Read Replica** saja cukup untuk menangani cache miss. Kami kemungkinan perlu menerapkan pola SQL scaling tambahan.

Volume write yang tinggi akan membebani satu **SQL Write Master-Slave**, yang juga menunjukkan perlunya teknik scaling tambahan.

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
