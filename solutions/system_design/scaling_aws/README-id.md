---
layout: reader
lang: id
title: "Rancang sistem yang melakukan scaling ke jutaan pengguna di AWS"
---

<a id="design-a-system-that-scales-to-millions-of-users-on-aws"></a>

# Rancang sistem yang melakukan scaling ke jutaan pengguna di AWS

*Catatan: Dokumen ini menautkan langsung ke area relevan yang ada di [topik system design](../../../README-id.md#index-of-system-design-topics) untuk menghindari duplikasi. Rujuk konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatif.*
<a id="step-1-outline-use-cases-and-constraints"></a>

## Langkah 1: Uraikan use case dan constraint

> Kumpulkan kebutuhan dan tentukan cakupan masalah.
> Ajukan pertanyaan untuk memperjelas use case dan constraint.
> Bahas asumsi.

Tanpa pewawancara untuk menjawab pertanyaan klarifikasi, kami akan mendefinisikan beberapa use case dan constraint.

<a id="use-cases"></a>

### Use case

Menyelesaikan masalah ini memerlukan pendekatan iteratif: 1) **Benchmark/Load Test**, 2) **Profile** untuk mencari bottleneck, 3) menangani bottleneck sambil mengevaluasi alternatif dan trade-off, dan 4) mengulanginya, yang merupakan pola yang baik untuk mengembangkan desain dasar menjadi desain yang scalable.

Kecuali Anda memiliki latar belakang di AWS atau sedang melamar posisi yang membutuhkan pengetahuan AWS, detail khusus AWS bukan persyaratan. Namun, **sebagian besar prinsip yang dibahas dalam latihan ini dapat diterapkan secara lebih umum di luar ekosistem AWS.**

<a id="well-scope-the-problem-to-handle-only-the-following-use-cases"></a>

#### Kami membatasi masalah hanya untuk menangani use case berikut

* **Pengguna** mengirim request baca atau tulis
    * **Layanan** melakukan pemrosesan, menyimpan data pengguna, lalu mengembalikan hasilnya
* **Layanan** perlu berkembang dari melayani sedikit pengguna menjadi jutaan pengguna
    * Bahas pola scaling umum saat kami mengembangkan arsitektur untuk menangani sejumlah besar pengguna dan request
* **Layanan** memiliki high availability

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

* Traffic tidak terdistribusi secara merata
* Ada kebutuhan akan data relasional
* Scale dari 1 pengguna menjadi puluhan juta pengguna
    * Tandai kenaikan jumlah pengguna sebagai:
        * Users+
        * Users++
        * Users+++
        * ...
    * 10 juta pengguna
    * 1 miliar write per bulan
    * 100 miliar read per bulan
    * Rasio baca:tulis 100:1
    * 1 KB konten per write

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* 1 TB konten baru per bulan
    * 1 KB per write * 1 miliar write per bulan
    * 36 TB konten baru dalam 3 tahun
    * Asumsikan sebagian besar write merupakan konten baru, bukan pembaruan konten yang sudah ada
* 400 write per detik secara rata-rata
* 40.000 read per detik secara rata-rata

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain awal sistem yang melakukan scaling](../../../assets/diagrams/sdp_id_aea041245649a04d0551.png)

<span class="diagram-caption" data-diagram="scaling-aws-step2">Keterangan: Titik awal latihan scaling AWS: hanya ada Client, DNS, dan satu Web Server. Belum ada database, cache, atau komponen lain; tahap berikutnya menambahkan komponen untuk menangani pengguna yang makin banyak.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-user-makes-a-read-or-write-request"></a>

### Use case: Pengguna mengirim request baca atau tulis

<a id="goals"></a>

#### Tujuan

* Dengan hanya 1-2 pengguna, Anda hanya memerlukan setup dasar
    * Satu mesin demi kesederhanaan
    * Vertical scaling bila diperlukan
    * Monitoring untuk menentukan bottleneck

<a id="start-with-a-single-box"></a>

#### Mulai dengan satu mesin

* **Web server** di EC2
    * Penyimpanan untuk data pengguna
    * [**MySQL Database**](../../../README-id.md#relational-database-management-system-rdbms)

Gunakan **Vertical Scaling**:

* Cukup pilih mesin yang lebih besar
* Pantau metrik untuk menentukan cara melakukan scale up
    * Gunakan monitoring dasar untuk menentukan bottleneck: CPU, memori, IO, jaringan, dll
    * CloudWatch, top, nagios, statsd, graphite, dll
* Scaling secara vertikal bisa menjadi sangat mahal
* Tanpa redundancy/failover

*Trade-off, alternatif, dan detail tambahan:*

* Alternatif dari **Vertical Scaling** adalah [**Horizontal scaling**](../../../README-id.md#horizontal-scaling)

<a id="start-with-sql-consider-nosql"></a>

#### Mulai dengan SQL, pertimbangkan NoSQL

Constraint mengasumsikan adanya kebutuhan akan data relasional. Kami dapat memulai dengan menggunakan **MySQL Database** pada satu mesin.

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Relational database management system (RDBMS)](../../../README-id.md#relational-database-management-system-rdbms)
* Bahas alasan menggunakan [SQL atau NoSQL](../../../README-id.md#sql-or-nosql)

<a id="assign-a-public-static-ip"></a>

#### Tetapkan IP statis publik

* Elastic IP menyediakan endpoint publik yang IP-nya tidak berubah saat reboot
* Membantu failover, cukup arahkan domain ke IP baru

<a id="use-a-dns"></a>

#### Gunakan DNS

Tambahkan **DNS** seperti Route 53 untuk memetakan domain ke IP publik instance.

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Domain name system](../../../README-id.md#domain-name-system)

<a id="secure-the-web-server"></a>

#### Amankan web server

* Buka hanya port yang diperlukan
    * Izinkan web server merespons request masuk dari:
        * 80 untuk HTTP
        * 443 untuk HTTPS
        * 22 untuk SSH, hanya dari IP yang di-whitelist
    * Cegah web server memulai koneksi keluar

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Security](../../../README-id.md#security)
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

### Users+

![Scaling tahap satu: pisahkan database dan object store](../../../assets/diagrams/sdp_id_fcc27a244313dedf4fab.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage1">Keterangan: Tahap pertama memindahkan penyimpanan keluar dari kotak web server: Web Server memakai SQL dan Object Store yang dikelola terpisah. Setiap komponen masih satu instans, jadi belum ada redundansi.</span>

<a id="assumptions"></a>

#### Asumsi

Jumlah pengguna kami mulai meningkat dan beban pada satu mesin kami bertambah. **Benchmark/Load Test** dan **Profiling** kami menunjukkan bahwa **MySQL Database** memakan semakin banyak resource memori dan CPU, sementara konten pengguna memenuhi ruang disk.

Sejauh ini kami berhasil menangani masalah-masalah ini dengan **Vertical Scaling**. Sayangnya, ini menjadi cukup mahal dan tidak memungkinkan scaling independen untuk **MySQL Database** dan **Web Server**.

<a id="goals-1"></a>

#### Tujuan

* Mengurangi beban pada satu mesin dan memungkinkan scaling independen
    * Simpan konten statis secara terpisah di **Object Store**
    * Pindahkan **MySQL Database** ke mesin terpisah
* Kekurangan
    * Perubahan ini akan menambah kompleksitas dan memerlukan perubahan pada **Web Server** agar mengarah ke **Object Store** dan **MySQL Database**
    * Tindakan keamanan tambahan harus diambil untuk mengamankan komponen baru
    * Biaya AWS juga bisa meningkat, tetapi hal ini sebaiknya ditimbang dengan biaya mengelola sistem serupa sendiri

<a id="store-static-content-separately"></a>

#### Simpan konten statis secara terpisah

* Pertimbangkan menggunakan **Object Store** terkelola seperti S3 untuk menyimpan konten statis
    * Sangat scalable dan andal
    * Enkripsi sisi server
* Pindahkan konten statis ke S3
    * File pengguna
    * JS
    * CSS
    * Gambar
    * Video

<a id="move-the-mysql-database-to-a-separate-box"></a>

#### Pindahkan database MySQL ke mesin terpisah

* Pertimbangkan menggunakan layanan seperti RDS untuk mengelola **MySQL Database**
    * Mudah diadministrasi dan di-scale
    * Beberapa availability zone
    * Enkripsi saat tersimpan

<a id="secure-the-system"></a>

#### Amankan sistem

* Enkripsi data saat transit dan saat tersimpan
* Gunakan Virtual Private Cloud
    * Buat subnet publik untuk **Web Server** tunggal agar dapat mengirim dan menerima traffic dari internet
    * Buat subnet privat untuk komponen lainnya, mencegah akses dari luar
    * Hanya buka port dari IP yang di-whitelist untuk setiap komponen
* Pola yang sama sebaiknya diterapkan untuk komponen baru di sisa latihan ini

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Security](../../../README-id.md#security)

### Users++

![Scaling tahap dua: load balancer, CDN, dan replikasi](../../../assets/diagrams/sdp_id_702e9006bda2f01b740f.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage2">Keterangan: Tahap kedua memisahkan jalur baca dan tulis: Load Balancer berada di depan beberapa Web Server, yang memanggil Write API dan Read API. CDN menyajikan konten statis dari Object Store, dan penulisan masuk ke SQL Write Master-Slave.</span>

<a id="assumptions-1"></a>

#### Asumsi

**Benchmark/Load Test** dan **Profiling** kami menunjukkan bahwa **Web Server** tunggal kami menjadi bottleneck pada jam sibuk, menyebabkan respons lambat dan dalam beberapa kasus downtime. Seiring layanan matang, kami juga ingin bergerak menuju ketersediaan dan redundancy yang lebih tinggi.

<a id="goals-2"></a>

#### Tujuan

* Tujuan berikut berupaya menangani masalah scaling pada **Web Server**
    * Berdasarkan **Benchmark/Load Test** dan **Profiling**, Anda mungkin hanya perlu menerapkan satu atau dua teknik ini
* Gunakan [**Horizontal Scaling**](../../../README-id.md#horizontal-scaling) untuk menangani beban yang meningkat dan menangani single point of failure
    * Tambahkan [**Load Balancer**](../../../README-id.md#load-balancer) seperti ELB milik Amazon atau HAProxy
        * ELB memiliki high availability
        * Jika Anda mengonfigurasi **Load Balancer** sendiri, menyiapkan beberapa server dalam mode [active-active](../../../README-id.md#active-active) atau [active-passive](../../../README-id.md#active-passive) di beberapa availability zone akan meningkatkan ketersediaan
        * Terminasi SSL pada **Load Balancer** untuk mengurangi beban komputasi pada server backend dan menyederhanakan administrasi sertifikat
    * Gunakan beberapa **Web Server** yang tersebar di beberapa availability zone
    * Gunakan beberapa instance **MySQL** dalam mode [**Master-Slave Failover**](../../../README-id.md#master-slave-replication) di beberapa availability zone untuk meningkatkan redundancy
* Pisahkan **Web Server** dari [**Application Server**](../../../README-id.md#application-layer)
    * Scale dan konfigurasikan kedua lapisan secara independen
    * **Web Server** dapat berjalan sebagai [**Reverse Proxy**](../../../README-id.md#reverse-proxy-web-server)
    * Misalnya, Anda dapat menambahkan **Application Server** yang menangani **Read API** sementara yang lain menangani **Write API**
* Pindahkan konten statis (dan sebagian konten dinamis) ke [**Content Delivery Network (CDN)**](../../../README-id.md#content-delivery-network) seperti CloudFront untuk mengurangi beban dan latency

*Trade-off, alternatif, dan detail tambahan:*

* Lihat konten yang ditautkan di atas untuk detail

### Users+++

![Scaling tahap tiga: cache dan read replica](../../../assets/diagrams/sdp_id_67c846a1b3ebb758802e.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage3">Keterangan: Karena beban didominasi pembacaan, tahap ketiga menambahkan Memory Cache dan SQL Read Replicas. Read API kini dapat mengambil data dari cache atau replica, sehingga master tidak menanggung seluruh lalu lintas baca.</span>

**Catatan:** **Internal Load Balancer** tidak ditampilkan untuk mengurangi kerumitan

<a id="assumptions-2"></a>

#### Asumsi

**Benchmark/Load Test** dan **Profiling** kami menunjukkan bahwa kami read-heavy (100:1 dengan write) dan database kami mengalami performa buruk akibat request baca yang tinggi.

<a id="goals-3"></a>

#### Tujuan

* Tujuan berikut berupaya menangani masalah scaling pada **MySQL Database**
    * Berdasarkan **Benchmark/Load Test** dan **Profiling**, Anda mungkin hanya perlu menerapkan satu atau dua teknik ini
* Pindahkan data berikut ke [**Memory Cache**](../../../README-id.md#cache) seperti Elasticache untuk mengurangi beban dan latency:
    * Konten yang sering diakses dari **MySQL**
        * Pertama, coba konfigurasikan cache **MySQL Database** untuk melihat apakah itu cukup meredakan bottleneck sebelum menerapkan **Memory Cache**
    * Data sesi dari **Web Server**
        * **Web Server** menjadi stateless, memungkinkan **Autoscaling**
    * Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>
* Tambahkan [**MySQL Read Replica**](../../../README-id.md#master-slave-replication) untuk mengurangi beban pada write master
* Tambahkan lebih banyak **Web Server** dan **Application Server** untuk meningkatkan responsivitas

*Trade-off, alternatif, dan detail tambahan:*

* Lihat konten yang ditautkan di atas untuk detail

<a id="add-mysql-read-replicas"></a>

#### Tambahkan MySQL read replica

* Selain menambahkan dan melakukan scaling pada **Memory Cache**, **MySQL Read Replica** juga dapat membantu meredakan beban pada **MySQL Write Master**
* Tambahkan logika pada **Web Server** untuk memisahkan write dan read
* Tambahkan **Load Balancer** di depan **MySQL Read Replica** (tidak digambarkan untuk mengurangi kerumitan)
* Sebagian besar layanan bersifat read-heavy dibanding write-heavy

*Trade-off, alternatif, dan detail tambahan:*

* Lihat bagian [Relational database management system (RDBMS)](../../../README-id.md#relational-database-management-system-rdbms)

### Users++++

![Scaling tahap empat: autoscaling](../../../assets/diagrams/sdp_id_1ed021d166c31a24f845.png)

<span class="diagram-caption" data-diagram="scaling-aws-stage4">Keterangan: Tahap keempat menambahkan Autoscaling agar kapasitas mengikuti lonjakan lalu lintas dan turun kembali saat beban berkurang. Autoscaling tidak muncul pada diagram ini; komponen lain sama dengan tahap sebelumnya.</span>

<a id="assumptions-3"></a>

#### Asumsi

**Benchmark/Load Test** dan **Profiling** kami menunjukkan bahwa traffic kami melonjak selama jam kerja biasa di AS dan turun secara signifikan saat pengguna meninggalkan kantor. Kami pikir kami dapat menekan biaya dengan menyalakan dan mematikan server secara otomatis berdasarkan beban aktual. Kami adalah usaha kecil sehingga kami ingin mengotomatiskan sebanyak mungkin DevOps untuk **Autoscaling** dan operasi umum.

<a id="goals-4"></a>

#### Tujuan

* Tambahkan **Autoscaling** untuk menyediakan kapasitas sesuai kebutuhan
    * Mengikuti lonjakan traffic
    * Mengurangi biaya dengan mematikan instance yang tidak digunakan
* Otomatiskan DevOps
    * Chef, Puppet, Ansible, dll
* Lanjutkan monitoring metrik untuk menangani bottleneck
    * **Host level** - Tinjau satu instance EC2
    * **Aggregate level** - Tinjau statistik load balancer
    * **Log analysis** - CloudWatch, CloudTrail, Loggly, Splunk, Sumo
    * **External site performance** - Pingdom atau New Relic
    * **Handle notifications and incidents** - PagerDuty
    * **Error Reporting** - Sentry

<a id="add-autoscaling"></a>

#### Tambahkan autoscaling

* Pertimbangkan layanan terkelola seperti **Autoscaling** AWS
    * Buat satu grup untuk setiap **Web Server** dan satu untuk setiap jenis **Application Server**, tempatkan setiap grup di beberapa availability zone
    * Tetapkan jumlah minimum dan maksimum instance
    * Picu scale up dan down melalui CloudWatch
        * Metrik waktu sederhana dalam sehari untuk beban yang dapat diprediksi atau
        * Metrik selama periode waktu:
            * Beban CPU
            * Latency
            * Traffic jaringan
            * Metrik kustom
    * Kekurangan
        * Autoscaling dapat menambah kompleksitas
        * Mungkin perlu waktu sebelum sistem melakukan scale up secara tepat untuk memenuhi permintaan yang meningkat, atau melakukan scale down saat permintaan turun

### Users+++++

![Arsitektur akhir pada skala besar](../../../assets/diagrams/sdp_id_963c16b9d49f788d04bb.png)

<span class="diagram-caption" data-diagram="jj3a5n8">Keterangan: Arsitektur akhir latihan scaling: Client memakai DNS dan dilayani CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Jalur tulis memakai Write API dan Write API Async dengan bantuan Queue serta Worker Service; jalur baca memakai Read API dan Memory Cache. Penyimpanan mencakup NoSQL, SQL Write Master-Slave, SQL Read Replicas, dan Object Store. Dua shard Customers A-M SQL serta Customers N-Z SQL menunjukkan Sharding, sedangkan Customers SQL dan Products SQL menunjukkan Federation.</span>

**Catatan:** Grup **Autoscaling** tidak ditampilkan untuk mengurangi kerumitan

<a id="assumptions-4"></a>

#### Asumsi

Seiring layanan terus tumbuh menuju angka yang diuraikan dalam constraint, kami secara iteratif menjalankan **Benchmark/Load Test** dan **Profiling** untuk menemukan dan menangani bottleneck baru.

<a id="goals-5"></a>

#### Tujuan

Kami akan terus menangani masalah scaling akibat constraint masalah:

* Jika **MySQL Database** kami mulai tumbuh terlalu besar, kami mungkin mempertimbangkan hanya menyimpan data untuk periode waktu terbatas di database, sementara sisanya disimpan di data warehouse seperti Redshift
    * Data warehouse seperti Redshift dapat dengan nyaman menangani constraint 1 TB konten baru per bulan
* Dengan 40.000 request baca rata-rata per detik, traffic baca untuk konten populer dapat ditangani dengan melakukan scaling pada **Memory Cache**, yang juga berguna untuk menangani traffic yang tidak terdistribusi merata dan lonjakan traffic
    * **SQL Read Replica** mungkin kesulitan menangani cache miss, kami kemungkinan perlu menerapkan pola SQL scaling tambahan
* 400 write rata-rata per detik (dengan puncak yang mungkin jauh lebih tinggi) mungkin sulit bagi satu **SQL Write Master-Slave**, yang juga menunjukkan perlunya teknik scaling tambahan

Pola SQL scaling meliputi:

* [Federation](../../../README-id.md#federation)
* [Sharding](../../../README-id.md#sharding)
* [Denormalization](../../../README-id.md#denormalization)
* [SQL Tuning](../../../README-id.md#sql-tuning)

Untuk lebih menangani request baca dan tulis yang tinggi, kami juga sebaiknya mempertimbangkan memindahkan data yang sesuai ke [**NoSQL Database**](../../../README-id.md#nosql) seperti DynamoDB.

Kami dapat lebih lanjut memisahkan [**Application Server**](../../../README-id.md#application-layer) untuk memungkinkan scaling independen. Proses batch atau komputasi yang tidak perlu dilakukan secara real-time dapat dilakukan secara [**Asinkron**](../../../README-id.md#asynchronism) dengan **Queue** dan **Worker**:

* Misalnya, dalam layanan foto, upload foto dan pembuatan thumbnail dapat dipisahkan:
    * **Client** mengunggah foto
    * **Application Server** menempatkan job di **Queue** seperti SQS
    * **Worker Service** di EC2 atau Lambda mengambil pekerjaan dari **Queue** lalu:
        * Membuat thumbnail
        * Memperbarui **Database**
        * Menyimpan thumbnail di **Object Store**

*Trade-off, alternatif, dan detail tambahan:*

* Lihat konten yang ditautkan di atas untuk detail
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
