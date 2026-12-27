---
layout: reader
lang: id
title: "Rancang sistem yang bisa menangani jutaan pengguna di AWS"
---

<a id="design-a-system-that-scales-to-millions-of-users-on-aws"></a>

# Rancang sistem yang bisa menangani jutaan pengguna di AWS

*Catatan: Dokumen ini langsung menautkan ke bagian terkait di [topik system design](../../../README-id.md#index-of-system-design-topics) supaya tidak ada pengulangan. Baca konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatifnya.*
<a id="step-1-outline-use-cases-and-constraints"></a>

## Langkah 1: Uraikan use case dan constraint

> Kumpulkan kebutuhan dan tentukan cakupan masalah.
> Ajukan pertanyaan untuk memperjelas use case dan constraint.
> Bahas asumsi.

Karena tidak ada pewawancara yang bisa menjawab pertanyaan klarifikasi, kita tentukan sendiri beberapa use case dan constraint.

<a id="use-cases"></a>

### Use case

Masalah ini diselesaikan dengan pendekatan iteratif: 1) lakukan **Benchmark/Load Test**, 2) lakukan **Profiling** untuk menemukan bottleneck, 3) atasi bottleneck sambil mengevaluasi alternatif dan trade-off, lalu 4) ulangi. Ini pola yang bagus untuk mengembangkan desain dasar menjadi desain yang scalable.

Kecuali Anda punya latar belakang AWS atau melamar posisi yang memerlukan pengetahuan AWS, detail khusus AWS tidak wajib dikuasai. Namun, **banyak prinsip yang dibahas dalam latihan ini juga berlaku secara umum di luar ekosistem AWS.**

<a id="well-scope-the-problem-to-handle-only-the-following-use-cases"></a>

#### Batasi masalah hanya pada use case berikut

* **Pengguna** membuat request baca atau tulis
    * **Layanan** melakukan pemrosesan, menyimpan data pengguna, lalu mengembalikan hasilnya
* **Layanan** perlu berkembang dari melayani sedikit pengguna menjadi jutaan pengguna
    * Bahas pola scaling umum saat arsitektur dikembangkan untuk menangani banyak pengguna dan request
* **Layanan** punya high availability

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

* Traffic tidak tersebar merata
* Perlu data relasional
* Scaling dari 1 pengguna ke puluhan juta pengguna
    * Pertambahan pengguna ditulis sebagai:
        * Users+
        * Users++
        * Users+++
        * ...
    * 10 juta pengguna
    * 1 miliar penulisan per bulan
    * 100 miliar pembacaan per bulan
    * Rasio baca banding tulis 100:1
    * 1 KB konten per penulisan

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

* 1 TB konten baru per bulan
    * 1 KB per penulisan * 1 miliar penulisan per bulan
    * 36 TB konten baru dalam 3 tahun
    * Anggap sebagian besar penulisan berasal dari konten baru, bukan pembaruan konten yang sudah ada
* Rata-rata 400 penulisan per detik
* Rata-rata 40.000 pembacaan per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain awal sistem yang melakukan scaling](../../../assets/diagrams/sdp_id_aea041245649a04d0551.png)

<span class="diagram-caption" data-diagram="scaling-aws-step2">Keterangan: Titik awal latihan scaling AWS: hanya ada Client, DNS, dan satu Web Server. Belum ada database, cache, atau komponen lain; tahap berikutnya menambahkan komponen untuk menangani pengguna yang makin banyak.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-user-makes-a-read-or-write-request"></a>

### Use case: Pengguna membuat request baca atau tulis

<a id="goals"></a>

#### Tujuan

* Dengan hanya 1-2 pengguna, Anda hanya perlu setup dasar
    * Satu server demi kesederhanaan
    * Vertical scaling saat diperlukan
    * Pantau untuk menemukan bottleneck

<a id="start-with-a-single-box"></a>

#### Mulai dengan satu server

* **Web server** di EC2
    * Penyimpanan untuk data pengguna
    * [**MySQL Database**](../../../README-id.md#relational-database-management-system-rdbms)

Pakai **Vertical Scaling**:

* Cukup pilih server yang lebih besar
* Perhatikan metrik untuk menentukan cara melakukan scale up
    * Pakai pemantauan dasar untuk menemukan bottleneck: CPU, memori, IO, jaringan, dan sebagainya
    * CloudWatch, top, nagios, statsd, graphite, dan sebagainya
* Vertical scaling bisa menjadi sangat mahal
* Tidak ada redundansi/failover

*Trade-off, alternatif, dan detail tambahan:*

* Alternatif dari **Vertical Scaling** adalah [**Horizontal scaling**](../../../README-id.md#horizontal-scaling)

<a id="start-with-sql-consider-nosql"></a>

#### Mulai dengan SQL, pertimbangkan NoSQL

Constraint mengasumsikan adanya kebutuhan data relasional. Kita bisa mulai dengan **MySQL Database** di satu server itu.

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Relational database management system (RDBMS)](../../../README-id.md#relational-database-management-system-rdbms)
* Bahas alasan memakai [SQL atau NoSQL](../../../README-id.md#sql-or-nosql)

<a id="assign-a-public-static-ip"></a>

#### Tetapkan IP statis publik

* Elastic IP menyediakan endpoint publik yang IP-nya tidak berubah saat reboot
* Membantu failover: cukup arahkan domain ke IP baru

<a id="use-a-dns"></a>

#### Pakai DNS

Tambahkan **DNS** seperti Route 53 untuk memetakan domain ke IP publik instance.

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Domain name system](../../../README-id.md#domain-name-system)

<a id="secure-the-web-server"></a>

#### Amankan web server

* Buka hanya port yang diperlukan
    * Izinkan web server merespons request masuk dari:
        * 80 untuk HTTP
        * 443 untuk HTTPS
        * 22 untuk SSH, hanya untuk IP di whitelist
    * Cegah web server memulai koneksi keluar

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Security](../../../README-id.md#security)
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

### Users+

![Scaling tahap satu: pisahkan database dan object store](../../../assets/diagrams/sdp_id_fcc27a244313dedf4fab.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage1">Keterangan: Tahap pertama memindahkan penyimpanan keluar dari web server: Web Server memakai SQL dan Object Store yang dikelola terpisah. Setiap komponen masih satu instance, jadi belum ada redundansi.</span>

<a id="assumptions"></a>

#### Asumsi

Jumlah pengguna mulai naik dan beban di satu server itu meningkat. **Benchmark/Load Test** dan **Profiling** menunjukkan bahwa **MySQL Database** memakai makin banyak memori dan CPU, sementara konten pengguna memenuhi ruang disk.

Sejauh ini masalah itu bisa diatasi dengan **Vertical Scaling**. Sayangnya, cara ini menjadi cukup mahal dan tidak memungkinkan **MySQL Database** dan **Web Server** di-scale secara independen.

<a id="goals-1"></a>

#### Tujuan

* Ringankan beban di satu server dan mungkinkan scaling secara independen
    * Simpan konten statis secara terpisah di **Object Store**
    * Pindahkan **MySQL Database** ke server terpisah
* Kekurangan
    * Perubahan ini menambah kompleksitas dan mengharuskan **Web Server** diubah supaya mengarah ke **Object Store** dan **MySQL Database**
    * Langkah keamanan tambahan harus diambil untuk mengamankan komponen baru
    * Biaya AWS juga bisa naik, tetapi perlu dibandingkan dengan biaya mengelola sendiri sistem yang serupa

<a id="store-static-content-separately"></a>

#### Simpan konten statis secara terpisah

* Pertimbangkan memakai **Object Store** terkelola seperti S3 untuk menyimpan konten statis
    * Sangat scalable dan andal
    * Enkripsi sisi server
* Pindahkan konten statis ke S3
    * Berkas pengguna
    * JS
    * CSS
    * Gambar
    * Video

<a id="move-the-mysql-database-to-a-separate-box"></a>

#### Pindahkan database MySQL ke server terpisah

* Pertimbangkan memakai layanan seperti RDS untuk mengelola **MySQL Database**
    * Mudah dikelola dan di-scale
    * Beberapa availability zone
    * Enkripsi data tersimpan (at rest)

<a id="secure-the-system"></a>

#### Amankan sistem

* Enkripsi data saat dikirim (in transit) dan saat tersimpan (at rest)
* Pakai Virtual Private Cloud
    * Buat subnet publik untuk satu **Web Server** itu supaya bisa mengirim dan menerima traffic dari internet
    * Buat subnet privat untuk semua yang lain supaya tidak bisa diakses dari luar
    * Untuk setiap komponen, buka port hanya bagi IP di whitelist
* Terapkan pola yang sama untuk komponen baru di sisa latihan ini

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Security](../../../README-id.md#security)

### Users++

![Scaling tahap dua: load balancer, CDN, dan replikasi](../../../assets/diagrams/sdp_id_702e9006bda2f01b740f.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage2">Keterangan: Tahap kedua memisahkan jalur baca dan tulis: Load Balancer berada di depan beberapa Web Server, yang memanggil Write API dan Read API. CDN menyajikan konten statis dari Object Store, dan penulisan masuk ke SQL Write Master-Slave.</span>

<a id="assumptions-1"></a>

#### Asumsi

**Benchmark/Load Test** dan **Profiling** menunjukkan bahwa satu **Web Server** kita menjadi bottleneck pada jam sibuk, sehingga respons lambat dan kadang terjadi downtime. Seiring layanan makin matang, kita juga ingin meningkatkan availability dan redundansi.

<a id="goals-2"></a>

#### Tujuan

* Tujuan berikut berusaha mengatasi masalah scaling di **Web Server**
    * Berdasarkan **Benchmark/Load Test** dan **Profiling**, Anda mungkin hanya perlu menerapkan satu atau dua teknik ini
* Pakai [**Horizontal Scaling**](../../../README-id.md#horizontal-scaling) untuk menangani beban yang meningkat dan mengatasi single point of failure
    * Tambahkan [**Load Balancer**](../../../README-id.md#load-balancer) seperti ELB milik Amazon atau HAProxy
        * ELB memiliki high availability
        * Jika Anda mengonfigurasi **Load Balancer** sendiri, menyiapkan beberapa server dalam mode [active-active](../../../README-id.md#active-active) atau [active-passive](../../../README-id.md#active-passive) di beberapa availability zone akan meningkatkan availability
        * Lakukan terminasi SSL di **Load Balancer** untuk mengurangi beban komputasi di server backend dan menyederhanakan pengelolaan sertifikat
    * Pakai beberapa **Web Server** yang tersebar di beberapa availability zone
    * Pakai beberapa instance **MySQL** dalam mode [**Master-Slave Failover**](../../../README-id.md#master-slave-replication) di beberapa availability zone untuk meningkatkan redundansi
* Pisahkan **Web Server** dari [**Application Server**](../../../README-id.md#application-layer)
    * Lakukan scaling dan konfigurasi kedua lapisan secara independen
    * **Web Server** bisa berjalan sebagai [**Reverse Proxy**](../../../README-id.md#reverse-proxy-web-server)
    * Misalnya, Anda bisa menambahkan **Application Server** untuk menangani **Read API**, sedangkan yang lain menangani **Write API**
* Pindahkan konten statis (dan sebagian konten dinamis) ke [**Content Delivery Network (CDN)**](../../../README-id.md#content-delivery-network) seperti CloudFront untuk mengurangi beban dan latency

*Trade-off, alternatif, dan detail tambahan:*

* Lihat konten yang ditautkan di atas untuk detailnya

### Users+++

![Scaling tahap tiga: cache dan read replica](../../../assets/diagrams/sdp_id_67c846a1b3ebb758802e.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage3">Keterangan: Karena beban didominasi pembacaan, tahap ketiga menambahkan Memory Cache dan SQL Read Replicas. Read API kini bisa mengambil data dari cache atau replica, sehingga master tidak menanggung seluruh traffic baca.</span>

**Catatan:** **Internal Load Balancer** tidak ditampilkan supaya diagram tetap sederhana

<a id="assumptions-2"></a>

#### Asumsi

**Benchmark/Load Test** dan **Profiling** menunjukkan bahwa beban kita didominasi pembacaan (100:1 dibandingkan penulisan) dan performance database menurun akibat tingginya request baca.

<a id="goals-3"></a>

#### Tujuan

* Tujuan berikut berusaha mengatasi masalah scaling di **MySQL Database**
    * Berdasarkan **Benchmark/Load Test** dan **Profiling**, Anda mungkin hanya perlu menerapkan satu atau dua teknik ini
* Pindahkan data berikut ke [**Memory Cache**](../../../README-id.md#cache) seperti Elasticache untuk mengurangi beban dan latency:
    * Konten yang sering diakses dari **MySQL**
        * Sebelum menerapkan **Memory Cache**, coba dulu konfigurasikan cache **MySQL Database** untuk melihat apakah itu cukup mengatasi bottleneck
    * Data sesi dari **Web Server**
        * **Web Server** menjadi stateless, sehingga **Autoscaling** dimungkinkan
    * Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>
* Tambahkan [**MySQL Read Replica**](../../../README-id.md#master-slave-replication) untuk mengurangi beban di write master
* Tambahkan lebih banyak **Web Server** dan **Application Server** untuk meningkatkan responsivitas

*Trade-off, alternatif, dan detail tambahan:*

* Lihat konten yang ditautkan di atas untuk detailnya

<a id="add-mysql-read-replicas"></a>

#### Tambahkan MySQL read replica

* Selain menambahkan dan melakukan scaling **Memory Cache**, **MySQL Read Replica** juga bisa membantu meringankan beban **MySQL Write Master**
* Tambahkan logika di **Web Server** untuk memisahkan penulisan dan pembacaan
* Tambahkan **Load Balancer** di depan **MySQL Read Replica** (tidak digambarkan supaya diagram tetap sederhana)
* Sebagian besar layanan didominasi pembacaan, bukan penulisan

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Relational database management system (RDBMS)](../../../README-id.md#relational-database-management-system-rdbms)

### Users++++

![Scaling tahap empat: autoscaling](../../../assets/diagrams/sdp_id_1ed021d166c31a24f845.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage4">Keterangan: Tahap keempat menambahkan Autoscaling supaya kapasitas mengikuti lonjakan traffic dan turun kembali saat beban berkurang. Autoscaling tidak muncul pada diagram ini; komponen lain sama dengan tahap sebelumnya.</span>

<a id="assumptions-3"></a>

#### Asumsi

**Benchmark/Load Test** dan **Profiling** menunjukkan bahwa traffic melonjak pada jam kerja di AS dan turun drastis ketika pengguna meninggalkan kantor. Kita rasa biaya bisa ditekan dengan menyalakan dan mematikan server secara otomatis sesuai beban sebenarnya. Karena tim kita kecil, kita ingin mengotomatiskan sebanyak mungkin DevOps untuk **Autoscaling** dan operasional umum.

<a id="goals-4"></a>

#### Tujuan

* Tambahkan **Autoscaling** untuk menyediakan kapasitas sesuai kebutuhan
    * Imbangi lonjakan traffic
    * Kurangi biaya dengan mematikan instance yang tidak dipakai
* Otomatiskan DevOps
    * Chef, Puppet, Ansible, dan sebagainya
* Terus pantau metrik untuk mengatasi bottleneck
    * **Host level** - Tinjau satu instance EC2
    * **Aggregate level** - Tinjau statistik load balancer
    * **Log analysis** - CloudWatch, CloudTrail, Loggly, Splunk, Sumo
    * **External site performance** - Pingdom atau New Relic
    * **Handle notifications and incidents** - PagerDuty
    * **Error Reporting** - Sentry

<a id="add-autoscaling"></a>

#### Tambahkan autoscaling

* Pertimbangkan layanan terkelola seperti AWS **Autoscaling**
    * Buat satu grup untuk setiap jenis **Web Server** dan satu untuk setiap jenis **Application Server**, lalu tempatkan setiap grup di beberapa availability zone
    * Tetapkan jumlah instance minimum dan maksimum
    * Picu scale up dan scale down lewat CloudWatch
        * Metrik sederhana berdasarkan jam dalam sehari untuk beban yang bisa diprediksi, atau
        * Metrik selama jangka waktu tertentu:
            * Beban CPU
            * Latency
            * Traffic jaringan
            * Metrik kustom
    * Kekurangan
        * Autoscaling bisa menambah kompleksitas
        * Mungkin perlu waktu sebelum sistem melakukan scale up secukupnya untuk memenuhi permintaan yang meningkat, atau scale down saat permintaan turun

### Users+++++

![Arsitektur akhir pada skala besar](../../../assets/diagrams/sdp_id_963c16b9d49f788d04bb.png)

<span class="diagram-caption" data-diagram="jj3a5n8">Keterangan: Arsitektur akhir latihan scaling: Client memakai DNS dan dilayani CDN untuk konten statis; request dinamis masuk lewat Load Balancer ke Web Server. Jalur tulis memakai Write API dan Write API Async dengan bantuan Queue serta Worker Service; jalur baca memakai Read API dan Memory Cache. Penyimpanan mencakup NoSQL, SQL Write Master-Slave, SQL Read Replicas, dan Object Store. Dua shard Customers A-M SQL serta Customers N-Z SQL menunjukkan Sharding, sedangkan Customers SQL dan Products SQL menunjukkan Federation.</span>

**Catatan:** Grup **Autoscaling** tidak ditampilkan supaya diagram tetap sederhana

<a id="assumptions-4"></a>

#### Asumsi

Seiring layanan terus tumbuh menuju angka yang disebutkan di constraint, kita menjalankan **Benchmark/Load Test** dan **Profiling** secara iteratif untuk menemukan dan mengatasi bottleneck baru.

<a id="goals-5"></a>

#### Tujuan

Kita akan terus mengatasi masalah scaling yang muncul dari constraint soal ini:

* Jika **MySQL Database** mulai tumbuh terlalu besar, kita bisa mempertimbangkan menyimpan hanya data dari jangka waktu terbatas di database, dan menyimpan sisanya di data warehouse seperti Redshift
    * Data warehouse seperti Redshift bisa menangani constraint 1 TB konten baru per bulan dengan mudah
* Dengan rata-rata 40.000 request baca per detik, traffic baca untuk konten populer bisa ditangani dengan melakukan scaling **Memory Cache**, yang juga berguna untuk menghadapi traffic yang tidak merata dan lonjakan traffic
    * **SQL Read Replica** mungkin kesulitan menangani cache miss, jadi kemungkinan besar kita perlu menerapkan pola SQL scaling tambahan
* Rata-rata 400 penulisan per detik (dengan puncak yang agaknya jauh lebih tinggi) mungkin berat untuk satu **SQL Write Master-Slave**, sehingga teknik scaling tambahan juga diperlukan

Pola SQL scaling antara lain:

* [Federation](../../../README-id.md#federation)
* [Sharding](../../../README-id.md#sharding)
* [Denormalization](../../../README-id.md#denormalization)
* [SQL Tuning](../../../README-id.md#sql-tuning)

Untuk lebih jauh menangani tingginya request baca dan tulis, sebaiknya kita juga mempertimbangkan memindahkan data yang sesuai ke [**NoSQL Database**](../../../README-id.md#nosql) seperti DynamoDB.

Kita bisa memisahkan [**Application Server**](../../../README-id.md#application-layer) lebih jauh supaya bisa di-scale secara independen. Proses batch atau komputasi yang tidak perlu dilakukan secara real-time bisa dikerjakan [**secara asinkron**](../../../README-id.md#asynchronism) dengan **Queue** dan **Worker**:

* Misalnya, di layanan foto, pengunggahan foto dan pembuatan thumbnail bisa dipisahkan:
    * **Client** mengunggah foto
    * **Application Server** menaruh job di **Queue** seperti SQS
    * **Worker Service** di EC2 atau Lambda mengambil pekerjaan dari **Queue**, lalu:
        * Membuat thumbnail
        * Memperbarui **Database**
        * Menyimpan thumbnail di **Object Store**

*Trade-off, alternatif, dan detail tambahan:*

* Lihat konten yang ditautkan di atas untuk detail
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
