---
layout: reader
lang: id
title: "System Design Primer — Indonesia"
---

*[English](https://github.com/donnemartin/system-design-primer/blob/ae9bbd7b02d90b9866215de185217d33f39ab733/README.md) ∙ [日本語](README-ja.md) ∙ [简体中文](README-zh-Hans.md) ∙ [繁體中文](README-zh-TW.md) | [العَرَبِيَّة‎](https://github.com/donnemartin/system-design-primer/issues/170) ∙ [বাংলা](https://github.com/donnemartin/system-design-primer/issues/220) ∙ [Português do Brasil](https://github.com/donnemartin/system-design-primer/issues/40) ∙ [Deutsch](https://github.com/donnemartin/system-design-primer/issues/186) ∙ [ελληνικά](https://github.com/donnemartin/system-design-primer/issues/130) ∙ [עברית](https://github.com/donnemartin/system-design-primer/issues/272) ∙ [Italiano](https://github.com/donnemartin/system-design-primer/issues/104) ∙ [한국어](https://github.com/donnemartin/system-design-primer/issues/102) ∙ [فارسی](https://github.com/donnemartin/system-design-primer/issues/110) ∙ [Polski](https://github.com/donnemartin/system-design-primer/issues/68) ∙ [русский язык](https://github.com/donnemartin/system-design-primer/issues/87) ∙ [Español](https://github.com/donnemartin/system-design-primer/issues/136) ∙ [ภาษาไทย](https://github.com/donnemartin/system-design-primer/issues/187) ∙ [Türkçe](https://github.com/donnemartin/system-design-primer/issues/39) ∙ [tiếng Việt](https://github.com/donnemartin/system-design-primer/issues/127) ∙ [Français](https://github.com/donnemartin/system-design-primer/issues/250) | [Tambahkan Terjemahan](https://github.com/donnemartin/system-design-primer/issues/28)*

**Bantu [menerjemahkan](TRANSLATIONS-id.md) panduan ini!**

# The System Design Primer

<p align="center">
  <img src="images/jj3A5N8.png" alt="Arsitektur akhir pada skala besar">
  <br/>
  <span class="diagram-caption" data-diagram="jj3a5n8">Keterangan: Arsitektur akhir latihan scaling: Client memakai DNS dan dilayani CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Jalur tulis memakai Write API dan Write API Async dengan bantuan Queue serta Worker Service; jalur baca memakai Read API dan Memory Cache. Penyimpanan mencakup NoSQL, SQL Write Master-Slave, SQL Read Replicas, dan Object Store. Dua shard Customers A-M SQL serta Customers N-Z SQL menunjukkan Sharding, sedangkan Customers SQL dan Products SQL menunjukkan Federation.</span>
</p>

<a id="motivation"></a>

## Motivasi

> Pelajari cara merancang sistem berskala besar.
>
> Persiapkan diri untuk wawancara system design.

<a id="learn-how-to-design-large-scale-systems"></a>

### Pelajari cara merancang sistem berskala besar

Mempelajari cara merancang sistem yang scalable akan membantu Anda menjadi engineer yang lebih baik.

System design adalah topik yang luas. Ada **banyak sekali sumber belajar yang tersebar di web** tentang prinsip system design.

Repo ini merupakan **kumpulan sumber belajar yang disusun secara teratur** untuk membantu Anda mempelajari cara membangun sistem berskala besar.

<a id="learn-from-the-open-source-community"></a>

### Belajar dari komunitas open source

Ini adalah proyek open source yang terus diperbarui.

[Kontribusi](#contributing) Anda selalu diterima!

<a id="prep-for-the-system-design-interview"></a>

### Persiapkan diri untuk wawancara system design

Selain wawancara coding, system design merupakan **komponen wajib** dalam **proses wawancara teknis** di banyak perusahaan teknologi.

**Latih soal-soal wawancara system design yang umum** dan **bandingkan** hasil Anda dengan **contoh solusi** berupa pembahasan, kode, dan diagram.

Topik tambahan untuk persiapan wawancara:

* [Panduan belajar](#study-guide)
* [Cara menjawab soal wawancara system design](#how-to-approach-a-system-design-interview-question)
* [Soal wawancara system design, **beserta solusi**](#system-design-interview-questions-with-solutions)
* [Soal wawancara object-oriented design, **beserta solusi**](#object-oriented-design-interview-questions-with-solutions)
* [Soal wawancara system design tambahan](#additional-system-design-interview-questions)

## Anki flashcards

<p align="center">
  <img src="images/zdCAkB3.png" alt="Deck Anki System Design dan System Design Exercises">
  <br/>
  <span class="diagram-caption" data-diagram="zdcakb3">Keterangan: Dua tangkapan layar aplikasi Anki yang menampilkan kartu dari deck System Design dan System Design Exercises. Teks antarmuka dan isi kartu tetap dalam bahasa Inggris karena gambar sumber tidak diubah; teks penjelas pada kedua kartu diterjemahkan pada halaman Keterangan diagram.</span>
</p>

[Deck Anki flashcard](https://apps.ankiweb.net/) yang disediakan menggunakan spaced repetition untuk membantu Anda mengingat konsep-konsep utama system design.

* [Deck system design](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/System%20Design.apkg)
* [Deck latihan system design](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/System%20Design%20Exercises.apkg)
* [Deck latihan object-oriented design](https://github.com/donnemartin/system-design-primer/tree/master/resources/flash_cards/OO%20Design.apkg)

Cocok digunakan saat bepergian.

<a id="coding-resource-interactive-coding-challenges"></a>

### Sumber belajar coding: Interactive Coding Challenges

Mencari sumber belajar untuk membantu Anda mempersiapkan [**wawancara coding**](https://github.com/donnemartin/interactive-coding-challenges)?

<p align="center">
  <img src="images/b4YtAEN.png" alt="Deck coding Interactive Coding Challenges">
  <br/>
  <span class="diagram-caption" data-diagram="b4ytaen">Keterangan: Dua tangkapan layar aplikasi Anki untuk deck Coding: satu kartu berisi algoritma extract_min pada heap, satu kartu berisi kode Python untuk Node dan LinkedList. Kode dan nama fungsi dipertahankan; teks penjelas pada kartu kiri diterjemahkan pada halaman Keterangan diagram.</span>
</p>

Lihat repo pendamping [**Interactive Coding Challenges**](https://github.com/donnemartin/interactive-coding-challenges), yang menyediakan deck Anki tambahan:

* [Deck coding](https://github.com/donnemartin/interactive-coding-challenges/tree/master/anki_cards/Coding.apkg)

<a id="contributing"></a>

## Berkontribusi

> Belajar dari komunitas.

Silakan kirim pull request untuk membantu:

* Memperbaiki kesalahan
* Menyempurnakan bagian yang ada
* Menambahkan bagian baru
* [Menerjemahkan](https://github.com/donnemartin/system-design-primer/issues/28)

Materi yang masih perlu disempurnakan ditempatkan di bagian [dalam pengembangan](#under-development).

Baca [Panduan Kontribusi](CONTRIBUTING-id.md).

<a id="index-of-system-design-topics"></a>

## Indeks topik system design

> Ringkasan berbagai topik system design, termasuk kelebihan dan kekurangannya. **Selalu ada trade-off**.
>
> Setiap bagian memuat tautan ke sumber belajar yang lebih mendalam.

<p align="center">
  <img src="images/jrUBAF7.png" alt="Arsitektur timeline dan pencarian Twitter">
  <br/>
  <span class="diagram-caption" data-diagram="jrubaf7">Keterangan: Desain akhir Twitter: Client memakai DNS dan CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Web Server memanggil Read API, Write API, dan Search API. Read API memakai Timeline Service, yang mengambil data dari Tweet Info Service dan User Info Service; Write API memakai Fan Out Service, yang memakai User Graph Service; Search API memakai Search Service. Fan Out Service mengisi Notification Service dan Memory Cache, sedangkan Timeline Service juga membaca Memory Cache. Data tersimpan di SQL Read Replicas, SQL Write Master-Slave, dan Object Store.</span>
</p>

* [Topik system design: mulai di sini](#system-design-topics-start-here)
    * [Langkah 1: Pelajari video kuliah scalability](#step-1-review-the-scalability-video-lecture)
    * [Langkah 2: Pelajari artikel scalability](#step-2-review-the-scalability-article)
    * [Langkah berikutnya](#next-steps)
* [Performance vs scalability](#performance-vs-scalability)
* [Latency vs throughput](#latency-vs-throughput)
* [Availability vs consistency](#availability-vs-consistency)
    * [CAP theorem](#cap-theorem)
        * [CP - consistency and partition tolerance](#cp---consistency-and-partition-tolerance)
        * [AP - availability and partition tolerance](#ap---availability-and-partition-tolerance)
* [Consistency patterns](#consistency-patterns)
    * [Weak consistency](#weak-consistency)
    * [Eventual consistency](#eventual-consistency)
    * [Strong consistency](#strong-consistency)
* [Availability patterns](#availability-patterns)
    * [Fail-over](#fail-over)
    * [Replication](#replication)
    * [Availability dalam angka](#availability-in-numbers)
* [Domain name system](#domain-name-system)
* [Content delivery network](#content-delivery-network)
    * [Push CDNs](#push-cdns)
    * [Pull CDNs](#pull-cdns)
* [Load balancer](#load-balancer)
    * [Active-passive](#active-passive)
    * [Active-active](#active-active)
    * [Layer 4 load balancing](#layer-4-load-balancing)
    * [Layer 7 load balancing](#layer-7-load-balancing)
    * [Horizontal scaling](#horizontal-scaling)
* [Reverse proxy (web server)](#reverse-proxy-web-server)
    * [Load balancer vs reverse proxy](#load-balancer-vs-reverse-proxy)
* [Application layer](#application-layer)
    * [Microservices](#microservices)
    * [Service discovery](#service-discovery)
* [Database](#database)
    * [Relational database management system (RDBMS)](#relational-database-management-system-rdbms)
        * [Master-slave replication](#master-slave-replication)
        * [Master-master replication](#master-master-replication)
        * [Federation](#federation)
        * [Sharding](#sharding)
        * [Denormalization](#denormalization)
        * [SQL tuning](#sql-tuning)
    * [NoSQL](#nosql)
        * [Key-value store](#key-value-store)
        * [Document store](#document-store)
        * [Wide column store](#wide-column-store)
        * [Graph Database](#graph-database)
    * [SQL atau NoSQL](#sql-or-nosql)
* [Cache](#cache)
    * [Client caching](#client-caching)
    * [CDN caching](#cdn-caching)
    * [Web server caching](#web-server-caching)
    * [Database caching](#database-caching)
    * [Application caching](#application-caching)
    * [Caching pada tingkat database query](#caching-at-the-database-query-level)
    * [Caching pada tingkat object](#caching-at-the-object-level)
    * [Kapan memperbarui cache](#when-to-update-the-cache)
        * [Cache-aside](#cache-aside)
        * [Write-through](#write-through)
        * [Write-behind (write-back)](#write-behind-write-back)
        * [Refresh-ahead](#refresh-ahead)
* [Asynchronism](#asynchronism)
    * [Message queues](#message-queues)
    * [Task queues](#task-queues)
    * [Back pressure](#back-pressure)
* [Komunikasi](#communication)
    * [Transmission control protocol (TCP)](#transmission-control-protocol-tcp)
    * [User datagram protocol (UDP)](#user-datagram-protocol-udp)
    * [Remote procedure call (RPC)](#remote-procedure-call-rpc)
    * [Representational state transfer (REST)](#representational-state-transfer-rest)
* [Keamanan](#security)
* [Lampiran](#appendix)
    * [Tabel pangkat dua](#powers-of-two-table)
    * [Angka latency yang perlu diketahui setiap programmer](#latency-numbers-every-programmer-should-know)
    * [Soal wawancara system design tambahan](#additional-system-design-interview-questions)
    * [Arsitektur di dunia nyata](#real-world-architectures)
    * [Arsitektur perusahaan](#company-architectures)
    * [Blog engineering perusahaan](#company-engineering-blogs)
* [Dalam pengembangan](#under-development)
* [Kredit](#credits)
* [Informasi kontak](#contact-info)
* [Lisensi](#license)

<a id="study-guide"></a>

## Panduan belajar

> Topik yang disarankan untuk dipelajari berdasarkan waktu yang tersedia sebelum wawancara (singkat, sedang, panjang).

![Panduan belajar](images/OfVllex.png)

<span class="diagram-caption" data-diagram="ofvllex">Keterangan: Peta belajar System Design Topics: Short, Medium, dan Long mengarah ke topik Load Balancer. Kotak Review di kanan memuat How To Approach A System Design Interview Question, Real-World Architectures, dan Company Engineering Blogs. Dari Load Balancer, tiga cabang menuju kumpulan soal System Design, kumpulan soal Object-Oriented, dan Additional System Design Interview Questions.</span>

**T: Untuk wawancara, apakah saya perlu mengetahui semua materi di sini?**

**J: Tidak, Anda tidak perlu mengetahui semua materi di sini untuk mempersiapkan wawancara**.

Pertanyaan yang diajukan dalam wawancara bergantung pada berbagai faktor, seperti:

* Seberapa banyak pengalaman Anda
* Latar belakang teknis Anda
* Posisi yang Anda lamar
* Perusahaan tempat Anda mengikuti wawancara
* Keberuntungan

Kandidat yang lebih berpengalaman umumnya diharapkan lebih memahami system design. Architect atau team lead mungkin diharapkan mengetahui lebih banyak daripada individual contributor. Perusahaan teknologi terkemuka kemungkinan memiliki satu atau beberapa putaran wawancara desain.

Mulailah dengan cakupan yang luas, lalu dalami beberapa area. Memahami sedikit tentang berbagai topik utama system design akan membantu. Sesuaikan panduan berikut dengan waktu yang tersedia, pengalaman, posisi yang Anda lamar, dan perusahaan tempat Anda mengikuti wawancara.

* **Waktu singkat** - Utamakan **luasnya cakupan** topik system design. Berlatihlah dengan mengerjakan **beberapa** soal wawancara.
* **Waktu sedang** - Utamakan **luasnya cakupan** dan **sedikit pendalaman** topik system design. Berlatihlah dengan mengerjakan **banyak** soal wawancara.
* **Waktu panjang** - Utamakan **luasnya cakupan** dan **pendalaman lebih lanjut** topik system design. Berlatihlah dengan mengerjakan **sebagian besar** soal wawancara.

| | Singkat | Sedang | Panjang |
|---|---|---|---|
| Baca [Topik system design](#index-of-system-design-topics) untuk memperoleh pemahaman luas tentang cara kerja sistem | :+1: | :+1: | :+1: |
| Baca beberapa artikel di [Blog engineering perusahaan](#company-engineering-blogs) dari perusahaan tempat Anda mengikuti wawancara | :+1: | :+1: | :+1: |
| Baca beberapa [Arsitektur di dunia nyata](#real-world-architectures) | :+1: | :+1: | :+1: |
| Pelajari [Cara menjawab soal wawancara system design](#how-to-approach-a-system-design-interview-question) | :+1: | :+1: | :+1: |
| Kerjakan [Soal wawancara system design beserta solusi](#system-design-interview-questions-with-solutions) | Beberapa | Banyak | Sebagian besar |
| Kerjakan [Soal wawancara object-oriented design beserta solusi](#object-oriented-design-interview-questions-with-solutions) | Beberapa | Banyak | Sebagian besar |
| Pelajari [Soal wawancara system design tambahan](#additional-system-design-interview-questions) | Beberapa | Banyak | Sebagian besar |

<a id="how-to-approach-a-system-design-interview-question"></a>

## Cara menjawab soal wawancara system design

> Cara menghadapi soal wawancara system design.

Wawancara system design merupakan **percakapan terbuka**. Anda diharapkan memimpinnya.

Anda dapat menggunakan langkah-langkah berikut untuk memandu diskusi. Agar lebih memahami proses ini, kerjakan bagian [Soal wawancara system design beserta solusi](#system-design-interview-questions-with-solutions) menggunakan langkah-langkah berikut.

<a id="step-1-outline-use-cases-constraints-and-assumptions"></a>

### Langkah 1: Uraikan use case, constraint, dan asumsi

Kumpulkan requirement dan tentukan cakupan masalah. Ajukan pertanyaan untuk memperjelas use case dan constraint. Diskusikan asumsi.

* Siapa yang akan menggunakannya?
* Bagaimana mereka akan menggunakannya?
* Berapa banyak penggunanya?
* Apa yang dilakukan sistem ini?
* Apa input dan output sistem ini?
* Berapa banyak data yang diperkirakan akan ditangani?
* Berapa banyak request per detik yang diperkirakan?
* Berapa rasio read terhadap write yang diperkirakan?

<a id="step-2-create-a-high-level-design"></a>

### Langkah 2: Buat high-level design

Uraikan high-level design yang mencakup semua komponen penting.

* Buat sketsa komponen utama beserta hubungannya
* Jelaskan alasan di balik ide Anda

<a id="step-3-design-core-components"></a>

### Langkah 3: Rancang komponen inti

Bahas detail setiap komponen inti. Misalnya, jika Anda diminta [merancang layanan pemendek URL](solutions/system_design/pastebin/README-id.md), bahas:

* Membuat dan menyimpan hash dari URL lengkap
    * [MD5](solutions/system_design/pastebin/README-id.md) dan [Base62](solutions/system_design/pastebin/README-id.md)
    * Hash collision
    * SQL atau NoSQL
    * Database schema
* Mengubah URL yang di-hash menjadi URL lengkap
    * Database lookup
* API dan object-oriented design

<a id="step-4-scale-the-design"></a>

### Langkah 4: Sesuaikan desain untuk skala yang lebih besar

Identifikasi dan atasi bottleneck dengan mempertimbangkan constraint yang ada. Misalnya, apakah Anda memerlukan hal-hal berikut untuk mengatasi masalah scalability?

* Load balancer
* Horizontal scaling
* Caching
* Database sharding

Diskusikan solusi yang mungkin beserta trade-off-nya. Selalu ada trade-off. Atasi bottleneck menggunakan [prinsip scalable system design](#index-of-system-design-topics).

### Back-of-the-envelope calculations

Anda mungkin diminta membuat beberapa perkiraan secara manual. Lihat [Lampiran](#appendix) untuk sumber berikut:

* [Gunakan back-of-the-envelope calculations](http://highscalability.com/blog/2011/1/26/google-pro-tip-use-back-of-the-envelope-calculations-to-choo.html)
* [Tabel pangkat dua](#powers-of-two-table)
* [Angka latency yang perlu diketahui setiap programmer](#latency-numbers-every-programmer-should-know)

<a id="sources-and-further-reading"></a>

### Sumber dan bacaan lanjutan

Lihat tautan berikut untuk mendapat gambaran yang lebih jelas tentang apa yang akan dihadapi:

* [Cara menghadapi wawancara systems design dengan baik](https://web.archive.org/web/20210505130322/https://www.palantir.com/2011/10/how-to-rock-a-systems-design-interview/)
* [Wawancara system design](http://www.hiredintech.com/system-design)
* [Pengantar wawancara Architecture dan Systems Design](https://www.youtube.com/watch?v=ZgdS0EUmn70)
* [Template system design](https://leetcode.com/discuss/career/229177/My-System-Design-Template)

<a id="system-design-interview-questions-with-solutions"></a>

## Soal wawancara system design beserta solusi

> Soal wawancara system design yang umum, beserta contoh pembahasan, kode, dan diagram.
>
> Solusi ditautkan ke materi dalam folder `solutions/`.

| Soal | |
|---|---|
| Rancang Pastebin.com (atau Bit.ly) | [Solusi](solutions/system_design/pastebin/README-id.md) |
| Rancang timeline dan pencarian Twitter (atau feed dan pencarian Facebook) | [Solusi](solutions/system_design/twitter/README-id.md) |
| Rancang web crawler | [Solusi](solutions/system_design/web_crawler/README-id.md) |
| Rancang Mint.com | [Solusi](solutions/system_design/mint/README-id.md) |
| Rancang struktur data untuk jejaring sosial | [Solusi](solutions/system_design/social_graph/README-id.md) |
| Rancang key-value store untuk search engine | [Solusi](solutions/system_design/query_cache/README-id.md) |
| Rancang fitur peringkat penjualan berdasarkan kategori milik Amazon | [Solusi](solutions/system_design/sales_rank/README-id.md) |
| Rancang sistem yang dapat menangani jutaan pengguna di AWS | [Solusi](solutions/system_design/scaling_aws/README-id.md) |
| Tambahkan soal system design | [Berkontribusi](#contributing) |

<a id="design-pastebincom-or-bitly"></a>

### Rancang Pastebin.com (atau Bit.ly)

[Lihat latihan dan solusi](solutions/system_design/pastebin/README-id.md)

![Arsitektur akhir Pastebin](images/4edXG0T.png)

<span class="diagram-caption" data-diagram="4edxg0t">Keterangan: Alur desain akhir Pastebin: Client diarahkan oleh DNS dan dilayani CDN, lalu Load Balancer meneruskan permintaan ke Web Server. Web Server melayani Write API dan Read API; Analytics mengolah log secara batch. Read API memakai Memory Cache, sedangkan data permanen tersebar ke SQL Write Master-Slave, SQL Read Replicas, SQL Analytics, dan Object Store.</span>

<a id="design-the-twitter-timeline-and-search-or-facebook-feed-and-search"></a>

### Rancang timeline dan pencarian Twitter (atau feed dan pencarian Facebook)

[Lihat latihan dan solusi](solutions/system_design/twitter/README-id.md)

![Arsitektur timeline dan pencarian Twitter](images/jrUBAF7.png)

<span class="diagram-caption" data-diagram="jrubaf7">Keterangan: Desain akhir Twitter: Client memakai DNS dan CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Web Server memanggil Read API, Write API, dan Search API. Read API memakai Timeline Service, yang mengambil data dari Tweet Info Service dan User Info Service; Write API memakai Fan Out Service, yang memakai User Graph Service; Search API memakai Search Service. Fan Out Service mengisi Notification Service dan Memory Cache, sedangkan Timeline Service juga membaca Memory Cache. Data tersimpan di SQL Read Replicas, SQL Write Master-Slave, dan Object Store.</span>

<a id="design-a-web-crawler"></a>

### Rancang web crawler

[Lihat latihan dan solusi](solutions/system_design/web_crawler/README-id.md)

![Desain web crawler](images/bWxPtQA.png)

<span class="diagram-caption" data-diagram="bwxptqa">Keterangan: Desain akhir web crawler: Web Server memanggil Query API, yang membaca hasil dari Reverse Index Service dan Document Service dengan bantuan Memory Cache. Crawler Service menyimpan halaman ke NoSQL, lalu menaruh tugas ke Queue untuk Reverse Index Service dan Queue untuk Document Service. Garis putus-putus menandai alur pencarian pengguna, sedangkan garis penuh menandai alur data crawler.</span>

<a id="design-mintcom"></a>

### Rancang Mint.com

[Lihat latihan dan solusi](solutions/system_design/mint/README-id.md)

![Desain akhir Mint.com](images/V5q57vU.png)

<span class="diagram-caption" data-diagram="v5q57vu">Keterangan: Desain akhir Mint.com: Web Server memanggil Accounts API dan Read API. Accounts API menaruh job ke Queue yang diambil Transaction Extraction Service; layanan itu memakai Category Service dan Budget Service, sedangkan Budget Service memakai Notification Service untuk memberi tahu pengguna. Data tersimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store, dengan Memory Cache di jalur baca.</span>

<a id="design-the-data-structures-for-a-social-network"></a>

### Rancang struktur data untuk jejaring sosial

[Lihat latihan dan solusi](solutions/system_design/social_graph/README-id.md)

![Desain struktur data jejaring sosial](images/cdCv5g7.png)

<span class="diagram-caption" data-diagram="cdcv5g7">Keterangan: Query API menerima permintaan dari Web Server dan memanggil User Graph Service. Layanan graf itu memakai Lookup Service untuk menemukan orang, Person Server untuk mengambil data orang, dan Memory Cache untuk mempercepat pembacaan hubungan.</span>

<a id="design-a-key-value-store-for-a-search-engine"></a>

### Rancang key-value store untuk search engine

[Lihat latihan dan solusi](solutions/system_design/query_cache/README-id.md)

![Desain key-value store untuk search engine](images/4j99mhe.png)

<span class="diagram-caption" data-diagram="4j99mhe">Keterangan: Client melakukan lookup DNS, lalu permintaan masuk lewat Load Balancer dan Web Server ke Query API. Query API memakai Memory Cache dan meneruskan pencarian ke Reverse Index Service serta Document Service. Reverse Index Service mengembalikan daftar dokumen yang cocok, lalu Document Service menyusun isi dokumen itu.</span>

<a id="design-amazons-sales-ranking-by-category-feature"></a>

### Rancang fitur peringkat penjualan berdasarkan kategori milik Amazon

[Lihat latihan dan solusi](solutions/system_design/sales_rank/README-id.md)

![Desain peringkat penjualan Amazon](images/MzExP06.png)

<span class="diagram-caption" data-diagram="mzexp06">Keterangan: Desain akhir fitur peringkat penjualan: Web Server melayani Sales API dan Read API, dengan Sales Rank Service menghitung peringkat. Memory Cache mempercepat pembacaan, sedangkan data disimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store.</span>

<a id="design-a-system-that-scales-to-millions-of-users-on-aws"></a>

### Rancang sistem yang dapat menangani jutaan pengguna di AWS

[Lihat latihan dan solusi](solutions/system_design/scaling_aws/README-id.md)

![Arsitektur akhir pada skala besar](images/jj3A5N8.png)

<span class="diagram-caption" data-diagram="jj3a5n8">Keterangan: Arsitektur akhir latihan scaling: Client memakai DNS dan dilayani CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Jalur tulis memakai Write API dan Write API Async dengan bantuan Queue serta Worker Service; jalur baca memakai Read API dan Memory Cache. Penyimpanan mencakup NoSQL, SQL Write Master-Slave, SQL Read Replicas, dan Object Store. Dua shard Customers A-M SQL serta Customers N-Z SQL menunjukkan Sharding, sedangkan Customers SQL dan Products SQL menunjukkan Federation.</span>

<a id="object-oriented-design-interview-questions-with-solutions"></a>

## Soal wawancara object-oriented design beserta solusi

> Soal wawancara object-oriented design yang umum, beserta contoh pembahasan, kode, dan diagram.
>
> Solusi ditautkan ke materi dalam folder `solutions/`.

>**Catatan: Bagian ini masih dalam pengembangan**

| Soal | |
|---|---|
| Rancang hash map | [Solusi](solutions/object_oriented_design/hash_table/hash_map-id.md)  |
| Rancang least recently used cache | [Solusi](solutions/object_oriented_design/lru_cache/lru_cache-id.md)  |
| Rancang call center | [Solusi](solutions/object_oriented_design/call_center/call_center-id.md)  |
| Rancang deck kartu | [Solusi](solutions/object_oriented_design/deck_of_cards/deck_of_cards-id.md)  |
| Rancang tempat parkir | [Solusi](solutions/object_oriented_design/parking_lot/parking_lot-id.md)  |
| Rancang chat server | [Solusi](solutions/object_oriented_design/online_chat/online_chat-id.md)  |
| Rancang circular array | [Berkontribusi](#contributing)  |
| Tambahkan soal object-oriented design | [Berkontribusi](#contributing) |

<a id="system-design-topics-start-here"></a>

## Topik system design: mulai di sini

Baru mengenal system design?

Pertama, Anda memerlukan pemahaman dasar tentang prinsip-prinsip umum: apa prinsip tersebut, bagaimana penggunaannya, serta kelebihan dan kekurangannya.

<a id="step-1-review-the-scalability-video-lecture"></a>

### Langkah 1: Pelajari video kuliah scalability

[Kuliah Scalability di Harvard](https://www.youtube.com/watch?v=-W9F__D3oY4)

* Topik yang dibahas:
    * Vertical scaling
    * Horizontal scaling
    * Caching
    * Load balancing
    * Database replication
    * Database partitioning

<a id="step-2-review-the-scalability-article"></a>

### Langkah 2: Pelajari artikel scalability

[Scalability](https://web.archive.org/web/20221030091841/http://www.lecloud.net/tagged/scalability/chrono)

* Topik yang dibahas:
    * [Clones](https://web.archive.org/web/20220530193911/https://www.lecloud.net/post/7295452622/scalability-for-dummies-part-1-clones)
    * [Databases](https://web.archive.org/web/20220602114024/https://www.lecloud.net/post/7994751381/scalability-for-dummies-part-2-database)
    * [Caches](https://web.archive.org/web/20230126233752/https://www.lecloud.net/post/9246290032/scalability-for-dummies-part-3-cache)
    * [Asynchronism](https://web.archive.org/web/20220926171507/https://www.lecloud.net/post/9699762917/scalability-for-dummies-part-4-asynchronism)

<a id="next-steps"></a>

### Langkah berikutnya

Selanjutnya, kita akan membahas trade-off secara umum:

* **Performance** vs **scalability**
* **Latency** vs **throughput**
* **Availability** vs **consistency**

Ingat bahwa **selalu ada trade-off**.

Kemudian, kita akan mendalami topik yang lebih spesifik seperti DNS, CDN, dan load balancer.

## Performance vs scalability

Sebuah layanan bersifat **scalable** jika **performance**-nya meningkat sebanding dengan resource yang ditambahkan. Umumnya, peningkatan performance berarti menangani lebih banyak unit pekerjaan, tetapi bisa juga berarti menangani unit pekerjaan yang lebih besar, misalnya ketika dataset bertambah besar.<sup><a href=http://www.allthingsdistributed.com/2006/03/a_word_on_scalability.html>1</a></sup>

Cara lain untuk memahami performance vs scalability:

* Jika Anda memiliki masalah **performance**, sistem Anda lambat untuk satu pengguna.
* Jika Anda memiliki masalah **scalability**, sistem Anda cepat untuk satu pengguna tetapi lambat saat bebannya tinggi.

<a id="sources-and-further-reading-1"></a>

### Sumber dan bacaan lanjutan

* [Pembahasan tentang scalability](http://www.allthingsdistributed.com/2006/03/a_word_on_scalability.html)
* [Scalability, availability, stability, patterns](http://www.slideshare.net/jboner/scalability-availability-stability-patterns/)

## Latency vs throughput

**Latency** adalah waktu yang diperlukan untuk melakukan suatu tindakan atau menghasilkan suatu hasil.

**Throughput** adalah jumlah tindakan atau hasil tersebut per satuan waktu.

Umumnya, Anda sebaiknya menargetkan **throughput maksimal** dengan **latency yang dapat diterima**.

<a id="sources-and-further-reading-2"></a>

### Sumber dan bacaan lanjutan

* [Memahami latency vs throughput](https://community.cadence.com/cadence_blogs_8/b/fv/posts/understanding-latency-vs-throughput)

## Availability vs consistency

### CAP theorem

<p align="center">
  <img src="images/bgLMI2u.png" alt="Teorema CAP">
  <br/>
  <i><a href="https://robertgreiner.com/cap-theorem-revisited">Sumber: CAP theorem revisited</a></i>
  <span class="diagram-caption" data-diagram="bglmi2u">Keterangan: Teorema CAP menyatakan bahwa sistem terdistribusi hanya dapat memenuhi dua dari tiga jaminan: Consistency, Availability, dan Partition Tolerance. Sketsa menunjukkan dua node N1 dan N2: pada Consistency keduanya memegang nilai x yang sama, pada Availability keduanya menjawab permintaan, dan pada Partition Tolerance hubungan antar-node terputus; dalam definisi CAP, sistem harus tetap beroperasi saat itu terjadi.</span>
</p>

Dalam sistem komputer terdistribusi, Anda hanya dapat mendukung dua dari jaminan berikut:

* **Consistency** - Setiap read menerima write terbaru atau error
* **Availability** - Setiap request menerima respons, tanpa jaminan bahwa respons tersebut memuat versi informasi terbaru
* **Partition Tolerance** - Sistem tetap beroperasi meskipun terjadi pemisahan jaringan secara sembarang akibat kegagalan jaringan

*Jaringan tidak selalu andal, jadi Anda perlu mendukung partition tolerance. Anda perlu memilih trade-off antara consistency dan availability dalam perangkat lunak.*

#### CP - consistency and partition tolerance

Menunggu respons dari node yang terpisah oleh network partition mungkin mengakibatkan timeout error. CP merupakan pilihan yang baik jika kebutuhan bisnis Anda mengharuskan read dan write yang atomic.

#### AP - availability and partition tolerance

Respons mengembalikan versi data yang paling siap tersedia pada node mana pun, yang mungkin bukan versi terbaru. Write mungkin memerlukan waktu untuk tersebar ketika partition teratasi.

AP merupakan pilihan yang baik jika kebutuhan bisnis memungkinkan [eventual consistency](#eventual-consistency) atau ketika sistem perlu tetap bekerja meskipun terjadi error eksternal.

<a id="sources-and-further-reading-3"></a>

### Sumber dan bacaan lanjutan

* [Meninjau kembali CAP theorem](https://robertgreiner.com/cap-theorem-revisited/)
* [Pengantar CAP theorem dalam bahasa Inggris sederhana](http://ksat.me/a-plain-english-introduction-to-cap-theorem)
* [FAQ CAP](https://github.com/henryr/cap-faq)
* [CAP theorem](https://www.youtube.com/watch?v=k-Yaq8AHlFA)

## Consistency patterns

Ketika ada beberapa salinan data yang sama, kita dihadapkan pada pilihan cara menyinkronkannya agar client melihat data secara konsisten. Ingat kembali definisi consistency dari [CAP theorem](#cap-theorem): setiap read menerima write terbaru atau error.

### Weak consistency

Setelah suatu write, read mungkin melihat hasilnya atau mungkin juga tidak. Pendekatan yang digunakan adalah best effort.

Pendekatan ini ditemukan pada sistem seperti memcached. Weak consistency cocok untuk use case real-time seperti VoIP, video chat, dan game multiplayer real-time. Misalnya, jika Anda sedang menelepon dan kehilangan sinyal selama beberapa detik, saat koneksi kembali Anda tidak mendengar apa yang diucapkan selama koneksi terputus.

### Eventual consistency

Setelah suatu write, read pada akhirnya akan melihat hasilnya (biasanya dalam hitungan milidetik). Data direplikasi secara asynchronous.

Pendekatan ini ditemukan pada sistem seperti DNS dan email. Eventual consistency cocok untuk sistem dengan availability tinggi.

### Strong consistency

Setelah suatu write, read akan melihat hasilnya. Data direplikasi secara synchronous.

Pendekatan ini ditemukan pada file system dan RDBMS. Strong consistency cocok untuk sistem yang memerlukan transaksi.

<a id="sources-and-further-reading-4"></a>

### Sumber dan bacaan lanjutan

* [Transaksi lintas data center](http://snarfed.org/transactions_across_datacenters_io.html)

## Availability patterns

Ada dua pola yang saling melengkapi untuk mendukung high availability: **fail-over** dan **replication**.

### Fail-over

#### Active-passive

Dalam active-passive fail-over, heartbeat dikirim antara server aktif dan server pasif yang standby. Jika heartbeat terputus, server pasif mengambil alih alamat IP server aktif dan melanjutkan layanan.

Lama downtime ditentukan oleh apakah server pasif sudah berjalan dalam kondisi 'hot' standby atau perlu dinyalakan dari kondisi 'cold' standby. Hanya server aktif yang menangani traffic.

Active-passive failover juga dapat disebut master-slave failover.

#### Active-active

Dalam active-active, kedua server menangani traffic dengan membagi beban di antara keduanya.

Jika server dapat diakses publik, DNS perlu mengetahui IP publik kedua server. Jika server hanya melayani akses internal, logika aplikasi perlu mengetahui kedua server.

Active-active failover juga dapat disebut master-master failover.

<a id="disadvantages-failover"></a>

### Kekurangan: failover

* Fail-over memerlukan lebih banyak hardware dan menambah kompleksitas.
* Ada potensi kehilangan data jika sistem aktif gagal sebelum data yang baru ditulis sempat direplikasi ke sistem pasif.

### Replication

<a id="master-slave-and-master-master"></a>

#### Master-slave dan master-master

Topik ini dibahas lebih lanjut di bagian [Database](#database):

* [Master-slave replication](#master-slave-replication)
* [Master-master replication](#master-master-replication)

<a id="availability-in-numbers"></a>

### Availability dalam angka

Availability sering dinyatakan melalui uptime (atau downtime) sebagai persentase waktu layanan tersedia. Availability umumnya diukur berdasarkan jumlah angka 9—layanan dengan availability 99.99% disebut memiliki empat angka 9.

<a id="999-availability---three-9s"></a>

#### Availability 99.9% - tiga angka 9

| Durasi              | Downtime yang dapat diterima |
|---------------------|-----------------------------|
| Downtime per tahun  | 8h 45min 57s                |
| Downtime per bulan  | 43m 49.7s                   |
| Downtime per minggu | 10m 4.8s                    |
| Downtime per hari   | 1m 26.4s                    |

<a id="9999-availability---four-9s"></a>

#### Availability 99.99% - empat angka 9

| Durasi              | Downtime yang dapat diterima |
|---------------------|-----------------------------|
| Downtime per tahun  | 52min 35.7s                 |
| Downtime per bulan  | 4m 23s                      |
| Downtime per minggu | 1m 5s                       |
| Downtime per hari   | 8.6s                        |

<a id="availability-in-parallel-vs-in-sequence"></a>

#### Availability secara paralel vs berurutan

Jika layanan terdiri dari beberapa komponen yang rentan gagal, availability keseluruhan layanan bergantung pada apakah komponen tersebut tersusun berurutan atau paralel.

<a id="in-sequence"></a>

###### Berurutan

Availability keseluruhan menurun ketika dua komponen dengan availability < 100% tersusun berurutan:

```
Availability (Total) = Availability (Foo) * Availability (Bar)
```

Jika `Foo` dan `Bar` masing-masing memiliki availability 99.9%, availability totalnya saat tersusun berurutan adalah 99.8%.

<a id="in-parallel"></a>

###### Paralel

Availability keseluruhan meningkat ketika dua komponen dengan availability < 100% tersusun paralel:

```
Availability (Total) = 1 - (1 - Availability (Foo)) * (1 - Availability (Bar))
```

Jika `Foo` dan `Bar` masing-masing memiliki availability 99.9%, availability totalnya saat tersusun paralel adalah 99.9999%.

## Domain name system

<p align="center">
  <img src="images/IOyLj4i.jpg" alt="Alur resolusi nama DNS">
  <br/>
  <i><a href=http://www.slideshare.net/srikrupa5/dns-security-presentation-issa>Sumber: Presentasi keamanan DNS</a></i>
  <span class="diagram-caption" data-diagram="ioylj4i">Keterangan: Client meminta alamat untuk www.google.com. ISP DNS Server belum menyimpan jawabannya, lalu bertanya ke ROOT DNS SERVER. Jawaban 173.194.115.96 dikembalikan, disimpan di cache ISP DNS Server, dan diteruskan ke client. Percakapan pada gambar diterjemahkan pada halaman Keterangan diagram.</span>
</p>

Domain Name System (DNS) menerjemahkan nama domain seperti www.example.com menjadi alamat IP.

DNS bersifat hierarkis, dengan beberapa authoritative server di tingkat teratas. Router atau ISP Anda memberikan informasi tentang DNS server yang perlu dihubungi saat melakukan lookup. DNS server di tingkat lebih rendah menyimpan mapping dalam cache, yang dapat menjadi usang akibat keterlambatan propagasi DNS. Hasil DNS juga dapat disimpan dalam cache browser atau OS selama jangka waktu tertentu, yang ditentukan oleh [time to live (TTL)](https://en.wikipedia.org/wiki/Time_to_live).

* **NS record (name server)** - Menentukan DNS server untuk domain/subdomain Anda.
* **MX record (mail exchange)** - Menentukan mail server untuk menerima pesan.
* **A record (address)** - Mengarahkan nama ke alamat IP.
* **CNAME (canonical)** - Mengarahkan nama ke nama lain atau `CNAME` (example.com ke www.example.com), atau ke `A` record.

Layanan seperti [CloudFlare](https://www.cloudflare.com/dns/) dan [Route 53](https://aws.amazon.com/route53/) menyediakan layanan managed DNS. Beberapa layanan DNS dapat mengarahkan traffic melalui berbagai metode:

* [Weighted round robin](https://www.jscape.com/blog/load-balancing-algorithms)
    * Mencegah traffic menuju server yang sedang dalam pemeliharaan
    * Menyeimbangkan beban di antara cluster dengan ukuran berbeda
    * A/B testing
* [Berbasis latency](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html)
* [Berbasis geolocation](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html)

<a id="disadvantages-dns"></a>

### Kekurangan: DNS

* Mengakses DNS server menimbulkan sedikit penundaan, meskipun dapat dikurangi dengan caching seperti yang dijelaskan di atas.
* Pengelolaan DNS server bisa rumit dan umumnya ditangani oleh [pemerintah, ISP, dan perusahaan besar](http://superuser.com/questions/472695/who-controls-the-dns-servers/472729).
* Layanan DNS baru-baru ini menjadi sasaran [serangan DDoS](http://dyn.com/blog/dyn-analysis-summary-of-friday-october-21-attack/), sehingga pengguna tidak dapat mengakses situs seperti Twitter tanpa mengetahui alamat IP Twitter.

<a id="sources-and-further-reading-5"></a>

### Sumber dan bacaan lanjutan

* [Arsitektur DNS](https://technet.microsoft.com/en-us/library/dd197427(v=ws.10).aspx)
* [Wikipedia](https://en.wikipedia.org/wiki/Domain_Name_System)
* [Artikel DNS](https://support.dnsimple.com/categories/dns/)

## Content delivery network

<p align="center">
  <img src="images/h9TAuGI.jpg" alt="Content delivery network">
  <br/>
  <i><a href=https://www.creative-artworks.eu/why-use-a-content-delivery-network-cdn/>Sumber: Mengapa menggunakan CDN</a></i>
  <span class="diagram-caption" data-diagram="h9taugi">Keterangan: Content delivery network: server asal di tengah mengirimkan konten ke edge server yang tersebar di banyak wilayah. Setiap edge server melayani client di sekitarnya, sehingga permintaan konten tidak selalu harus menempuh perjalanan jauh ke server asal.</span>
</p>

Content delivery network (CDN) adalah jaringan proxy server yang tersebar secara global dan menyajikan konten dari lokasi yang lebih dekat dengan pengguna. Umumnya, file statis seperti HTML/CSS/JS, foto, dan video disajikan melalui CDN, meskipun beberapa CDN seperti CloudFront milik Amazon mendukung konten dinamis. Resolusi DNS situs akan memberi tahu client server mana yang perlu dihubungi.

Menyajikan konten melalui CDN dapat meningkatkan performance secara signifikan melalui dua cara:

* Pengguna menerima konten dari data center yang dekat dengan mereka
* Server Anda tidak perlu melayani request yang sudah ditangani CDN

### Push CDNs

Push CDN menerima konten baru setiap kali terjadi perubahan pada server Anda. Anda bertanggung jawab penuh untuk menyediakan konten, mengunggahnya langsung ke CDN, dan menulis ulang URL agar mengarah ke CDN. Anda dapat mengatur kapan konten kedaluwarsa dan kapan diperbarui. Konten hanya diunggah ketika baru atau berubah, sehingga meminimalkan traffic tetapi memaksimalkan penggunaan storage.

Situs dengan traffic rendah atau konten yang jarang diperbarui cocok menggunakan push CDN. Konten ditempatkan di CDN sekali, alih-alih diambil ulang secara berkala.

### Pull CDNs

Pull CDN mengambil konten baru dari server Anda ketika pengguna pertama meminta konten tersebut. Anda membiarkan konten berada di server Anda dan menulis ulang URL agar mengarah ke CDN. Akibatnya, request menjadi lebih lambat sampai konten tersimpan dalam cache CDN.

[Time-to-live (TTL)](https://en.wikipedia.org/wiki/Time_to_live) menentukan berapa lama konten disimpan dalam cache. Pull CDN meminimalkan ruang storage di CDN, tetapi dapat menimbulkan traffic berulang yang tidak perlu jika file kedaluwarsa dan diambil ulang sebelum benar-benar berubah.

Situs dengan traffic tinggi cocok menggunakan pull CDN karena traffic tersebar lebih merata, sementara hanya konten yang baru-baru ini diminta yang tetap berada di CDN.

<a id="disadvantages-cdn"></a>

### Kekurangan: CDN

* Biaya CDN bisa cukup besar bergantung pada traffic, meskipun perlu dibandingkan dengan biaya tambahan yang akan timbul jika tidak menggunakan CDN.
* Konten bisa menjadi usang jika diperbarui sebelum TTL-nya habis.
* CDN mengharuskan perubahan URL konten statis agar mengarah ke CDN.

<a id="sources-and-further-reading-6"></a>

### Sumber dan bacaan lanjutan

* [Distribusi konten secara global](https://figshare.com/articles/Globally_distributed_content_delivery/6605972)
* [Perbedaan push CDN dan pull CDN](https://www.geeksforgeeks.org/system-design/pull-cdn-vs-push-cdn/)
* [Wikipedia](https://en.wikipedia.org/wiki/Content_delivery_network)

## Load balancer

<p align="center">
  <img src="images/h81n9iK.png" alt="Load balancer dan worker pool">
  <br/>
  <i><a href=http://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html>Sumber: Pola scalable system design</a></i>
  <span class="diagram-caption" data-diagram="h81n9ik">Keterangan: Dispatcher menerima request dari Client, memilih satu Worker di Worker Pool, menunggu jawabannya, lalu meneruskan jawaban itu ke Client. Pemilihan worker dapat memakai Random, Round robin, Least busy, Sticky session atau cookies, maupun berdasarkan parameter request.</span>
</p>

Load balancer membagikan request yang masuk dari client ke resource komputasi seperti application server dan database. Dalam setiap kasus, load balancer mengembalikan respons dari resource komputasi ke client yang sesuai. Load balancer efektif untuk:

* Mencegah request menuju server yang tidak sehat
* Mencegah resource kelebihan beban
* Membantu menghilangkan single point of failure

Load balancer dapat diimplementasikan dengan hardware (mahal) atau software seperti HAProxy.

Manfaat tambahan meliputi:

* **SSL termination** - Mendekripsi request yang masuk dan mengenkripsi respons server agar backend server tidak perlu melakukan operasi yang berpotensi mahal ini
    * Menghilangkan kebutuhan memasang [sertifikat X.509](https://en.wikipedia.org/wiki/X.509) pada setiap server
* **Session persistence** - Menerbitkan cookie dan mengarahkan request dari client tertentu ke instance yang sama jika aplikasi web tidak melacak session

Untuk melindungi sistem dari kegagalan, umumnya digunakan beberapa load balancer dalam mode [active-passive](#active-passive) atau [active-active](#active-active).

Load balancer dapat mengarahkan traffic berdasarkan berbagai metrik, antara lain:

* Acak
* Beban paling ringan
* Session/cookie
* [Round robin atau weighted round robin](https://www.g33kinfo.com/info/round-robin-vs-weighted-round-robin-lb)
* [Layer 4](#layer-4-load-balancing)
* [Layer 7](#layer-7-load-balancing)

### Layer 4 load balancing

Layer 4 load balancer memeriksa informasi pada [transport layer](#communication) untuk menentukan pembagian request. Umumnya, informasi ini mencakup alamat IP sumber dan tujuan serta port dalam header, tetapi tidak mencakup isi packet. Layer 4 load balancer meneruskan network packet ke dan dari upstream server dengan melakukan [Network Address Translation (NAT)](https://web.archive.org/web/20240117134735/https://www.nginx.com/resources/glossary/layer-4-load-balancing/).

### Layer 7 load balancing

Layer 7 load balancer memeriksa [application layer](#communication) untuk menentukan pembagian request. Ini dapat melibatkan isi header, pesan, dan cookie. Layer 7 load balancer mengakhiri traffic jaringan, membaca pesan, membuat keputusan load balancing, lalu membuka koneksi ke server yang dipilih. Misalnya, layer 7 load balancer dapat mengarahkan traffic video ke server yang menyimpan video, sementara traffic penagihan pengguna yang lebih sensitif diarahkan ke server dengan keamanan yang diperkuat.

Dengan mengorbankan fleksibilitas, layer 4 load balancing memerlukan waktu dan resource komputasi lebih sedikit dibanding Layer 7, meskipun dampak performance-nya bisa kecil pada commodity hardware modern.

### Horizontal scaling

Load balancer juga dapat membantu horizontal scaling untuk meningkatkan performance dan availability. Scaling out menggunakan mesin umum lebih hemat biaya dan menghasilkan availability yang lebih tinggi dibanding meningkatkan kapasitas satu server dengan hardware yang lebih mahal, yang disebut **Vertical Scaling**. Mencari tenaga ahli yang bekerja dengan commodity hardware juga lebih mudah dibanding mencari tenaga ahli untuk sistem enterprise khusus.

<a id="disadvantages-horizontal-scaling"></a>

#### Kekurangan: horizontal scaling

* Horizontal scaling menambah kompleksitas dan melibatkan cloning server
    * Server sebaiknya stateless: server sebaiknya tidak menyimpan data terkait pengguna seperti session atau foto profil
    * Session dapat disimpan dalam data store terpusat seperti [database](#database) (SQL, NoSQL) atau [cache](#cache) persisten (Redis, Memcached)
* Downstream server seperti cache dan database perlu menangani lebih banyak koneksi secara bersamaan ketika upstream server melakukan scaling out

<a id="disadvantages-load-balancer"></a>

### Kekurangan: load balancer

* Load balancer dapat menjadi bottleneck performance jika resource-nya tidak cukup atau konfigurasinya tidak tepat.
* Penambahan load balancer untuk membantu menghilangkan single point of failure meningkatkan kompleksitas.
* Satu load balancer merupakan single point of failure; konfigurasi beberapa load balancer semakin meningkatkan kompleksitas.

<a id="sources-and-further-reading-7"></a>

### Sumber dan bacaan lanjutan

* [Arsitektur NGINX](https://www.nginx.com/blog/inside-nginx-how-we-designed-for-performance-scale/)
* [Panduan arsitektur HAProxy](http://www.haproxy.org/download/1.2/doc/architecture.txt)
* [Scalability](https://web.archive.org/web/20220530193911/https://www.lecloud.net/post/7295452622/scalability-for-dummies-part-1-clones)
* [Wikipedia](https://en.wikipedia.org/wiki/Load_balancing_(computing))
* [Layer 4 load balancing](https://www.nginx.com/resources/glossary/layer-4-load-balancing/)
* [Layer 7 load balancing](https://www.nginx.com/resources/glossary/layer-7-load-balancing/)
* [Konfigurasi ELB listener](http://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-listener-config.html)

## Reverse proxy (web server)

<p align="center">
  <img src="images/n41Azff.png" alt="Reverse proxy">
  <br/>
  <i><a href=https://upload.wikimedia.org/wikipedia/commons/6/67/Reverse_proxy_h2g2bob.svg>Sumber: Wikipedia</a></i>
  <br/>
  <span class="diagram-caption" data-diagram="n41azff">Keterangan: Permintaan dari Internet masuk ke Proxy yang mewakili example.com, lalu diteruskan ke Web server di dalam internal network. Dari luar hanya Proxy yang terlihat; Web server berada di internal network.</span>
</p>

Reverse proxy adalah web server yang memusatkan layanan internal dan menyediakan interface terpadu untuk publik. Request dari client diteruskan ke server yang dapat menanganinya, lalu reverse proxy mengembalikan respons server tersebut ke client.

Manfaat tambahan meliputi:

* **Peningkatan keamanan** - Menyembunyikan informasi tentang backend server, memasukkan IP ke blacklist, membatasi jumlah koneksi per client
* **Peningkatan scalability dan fleksibilitas** - Client hanya melihat IP reverse proxy, sehingga Anda dapat meningkatkan skala server atau mengubah konfigurasinya
* **SSL termination** - Mendekripsi request yang masuk dan mengenkripsi respons server agar backend server tidak perlu melakukan operasi yang berpotensi mahal ini
    * Menghilangkan kebutuhan memasang [sertifikat X.509](https://en.wikipedia.org/wiki/X.509) pada setiap server
* **Compression** - Mengompresi respons server
* **Caching** - Mengembalikan respons untuk request yang tersimpan dalam cache
* **Konten statis** - Menyajikan konten statis secara langsung
    * HTML/CSS/JS
    * Foto
    * Video
    * Dan sebagainya

### Load balancer vs reverse proxy

* Menggunakan load balancer berguna ketika Anda memiliki beberapa server. Load balancer sering mengarahkan traffic ke sekumpulan server yang menjalankan fungsi yang sama.
* Reverse proxy dapat berguna meskipun hanya ada satu web server atau application server, dengan memberikan manfaat yang dijelaskan pada bagian sebelumnya.
* Solusi seperti NGINX dan HAProxy dapat mendukung layer 7 reverse proxying sekaligus load balancing.

<a id="disadvantages-reverse-proxy"></a>

### Kekurangan: reverse proxy

* Penambahan reverse proxy meningkatkan kompleksitas.
* Satu reverse proxy merupakan single point of failure; konfigurasi beberapa reverse proxy (yaitu [failover](https://en.wikipedia.org/wiki/Failover)) semakin meningkatkan kompleksitas.

<a id="sources-and-further-reading-8"></a>

### Sumber dan bacaan lanjutan

* [Reverse proxy vs load balancer](https://www.nginx.com/resources/glossary/reverse-proxy-vs-load-balancer/)
* [Arsitektur NGINX](https://www.nginx.com/blog/inside-nginx-how-we-designed-for-performance-scale/)
* [Panduan arsitektur HAProxy](http://www.haproxy.org/download/1.2/doc/architecture.txt)
* [Wikipedia](https://en.wikipedia.org/wiki/Reverse_proxy)

## Application layer

<p align="center">
  <img src="images/yB5SYwm.png" alt="Application layer">
  <br/>
  <i><a href=http://lethain.com/introduction-to-architecting-systems-for-scale/#platform_layer>Sumber: Pengantar perancangan arsitektur sistem berskala besar</a></i>
  <span class="diagram-caption" data-diagram="yb5sywm">Keterangan: Request melewati Load Balancer yang membaginya ke beberapa Web Server. Setiap Web Server memanggil Platform Server, lalu Platform Server membaca atau menulis ke salah satu Database. Lapisan aplikasi dan platform dipisahkan agar tiap bagian dapat diskalakan sendiri.</span>
</p>

Memisahkan web layer dari application layer (juga disebut platform layer) memungkinkan Anda meningkatkan skala dan mengonfigurasi kedua layer secara independen. Penambahan API baru berarti menambahkan application server tanpa harus menambahkan web server. **Single responsibility principle** menganjurkan layanan kecil dan mandiri yang bekerja sama. Tim kecil dengan layanan kecil dapat menyusun rencana yang lebih agresif untuk pertumbuhan pesat.

Worker pada application layer juga membantu memungkinkan [asynchronism](#asynchronism).

### Microservices

Pembahasan ini berkaitan dengan [microservices](https://en.wikipedia.org/wiki/Microservices), yang dapat dijelaskan sebagai sekumpulan layanan kecil dan modular yang dapat di-deploy secara independen. Setiap layanan menjalankan proses tersendiri dan berkomunikasi melalui mekanisme ringan yang didefinisikan dengan jelas untuk memenuhi tujuan bisnis. <sup><a href=https://smartbear.com/learn/api-design/what-are-microservices>1</a></sup>

Pinterest, misalnya, dapat memiliki microservices berikut: profil pengguna, follower, feed, pencarian, unggah foto, dan sebagainya.

### Service Discovery

Sistem seperti [Consul](https://www.consul.io/docs/index.html), [Etcd](https://coreos.com/etcd/docs/latest), dan [Zookeeper](http://www.slideshare.net/sauravhaloi/introduction-to-apache-zookeeper) dapat membantu layanan saling menemukan dengan melacak nama, alamat, dan port yang terdaftar. [Health check](https://www.consul.io/intro/getting-started/checks.html) membantu memverifikasi kondisi layanan dan sering dilakukan menggunakan endpoint [HTTP](#hypertext-transfer-protocol-http). Consul dan Etcd sama-sama memiliki [key-value store](#key-value-store) bawaan yang dapat digunakan untuk menyimpan nilai konfigurasi dan data bersama lainnya.

<a id="disadvantages-application-layer"></a>

### Kekurangan: application layer

* Penambahan application layer dengan layanan yang loosely coupled memerlukan pendekatan berbeda dari sisi arsitektur, operasi, dan proses (dibandingkan sistem monolithic).
* Microservices dapat menambah kompleksitas deployment dan operasi.

<a id="sources-and-further-reading-9"></a>

### Sumber dan bacaan lanjutan

* [Pengantar perancangan arsitektur sistem berskala besar](http://lethain.com/introduction-to-architecting-systems-for-scale)
* [Menghadapi wawancara system design](http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview)
* [Service oriented architecture](https://en.wikipedia.org/wiki/Service-oriented_architecture)
* [Pengantar Zookeeper](http://www.slideshare.net/sauravhaloi/introduction-to-apache-zookeeper)
* [Hal yang perlu Anda ketahui tentang membangun microservices](https://cloudncode.wordpress.com/2016/07/22/msa-getting-started/)

## Database

<p align="center">
  <img src="images/Xkm5CXz.png" alt="Replikasi dengan cache di depan read replica">
  <br/>
  <i><a href=https://www.youtube.com/watch?v=kKjm4ehYiMs>Sumber: Meningkatkan skala hingga 10 juta pengguna pertama</a></i>
  <span class="diagram-caption" data-diagram="xkm5cxz">Keterangan: Beberapa Web Instance menulis ke Write Master dan membaca dari dua Read Replica. Panah hijau dari setiap Web Instance menuju CACHE menunjukkan akses cache. Replikasi dari master ke replica dijelaskan pada bagian teks, bukan digambarkan sebagai panah di sini.</span>
</p>

### Relational database management system (RDBMS)

Relational database seperti SQL merupakan kumpulan item data yang disusun dalam tabel.

**ACID** adalah sekumpulan properti [transaksi](https://en.wikipedia.org/wiki/Database_transaction) relational database.

* **Atomicity** - Setiap transaksi dijalankan sepenuhnya atau tidak sama sekali
* **Consistency** - Setiap transaksi membawa database dari satu state yang valid ke state valid lainnya
* **Isolation** - Eksekusi transaksi secara bersamaan menghasilkan hasil yang sama seperti jika transaksi dijalankan secara berurutan
* **Durability** - Setelah transaksi di-commit, hasilnya akan tetap tersimpan

Ada banyak teknik untuk meningkatkan skala relational database: **master-slave replication**, **master-master replication**, **federation**, **sharding**, **denormalization**, dan **SQL tuning**.

#### Master-slave replication

Master melayani read dan write, serta mereplikasi write ke satu atau beberapa slave yang hanya melayani read. Slave juga dapat mereplikasi ke slave tambahan dengan struktur menyerupai pohon. Jika master offline, sistem dapat terus beroperasi dalam mode read-only sampai sebuah slave dipromosikan menjadi master atau master baru disiapkan.

<p align="center">
  <img src="images/C9ioGtn.png" alt="Master-slave replication">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/>Sumber: Scalability, availability, stability, patterns</a></i>
  <span class="diagram-caption" data-diagram="c9iogtn">Keterangan: Satu Client mengirim Reads/Writes ke Master, lalu Master mereplikasi perubahan ke dua Slave. Client lain hanya mengirim Reads ke Slave. Dengan pola ini penulisan tetap terpusat di master, sedangkan pembacaan dibagi ke beberapa slave.</span>
</p>

<a id="disadvantages-master-slave-replication"></a>

##### Kekurangan: master-slave replication

* Diperlukan logika tambahan untuk mempromosikan slave menjadi master.
* Lihat [Kekurangan: replication](#disadvantages-replication) untuk poin yang berlaku bagi **keduanya**, master-slave dan master-master.

#### Master-master replication

Kedua master melayani read dan write serta saling berkoordinasi untuk write. Jika salah satu master gagal, sistem dapat terus beroperasi untuk read maupun write.

<p align="center">
  <img src="images/krAHLGg.png" alt="Master-master replication">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/>Sumber: Scalability, availability, stability, patterns</a></i>
  <span class="diagram-caption" data-diagram="krahlgg">Keterangan: Masing-masing Client membaca dan menulis ke salah satu Master. Kedua Master mereplikasi perubahan satu sama lain, sehingga keduanya menerima operasi tulis dan harus menyelesaikan konflik bila terjadi.</span>
</p>

<a id="disadvantages-master-master-replication"></a>

##### Kekurangan: master-master replication

* Anda memerlukan load balancer atau perlu mengubah logika aplikasi untuk menentukan tujuan write.
* Sebagian besar sistem master-master memiliki consistency yang longgar (melanggar ACID) atau mengalami peningkatan write latency akibat sinkronisasi.
* Conflict resolution semakin berperan ketika jumlah write node bertambah dan latency meningkat.
* Lihat [Kekurangan: replication](#disadvantages-replication) untuk poin yang berlaku bagi **keduanya**, master-slave dan master-master.

<a id="disadvantages-replication"></a>

##### Kekurangan: replication

* Ada potensi kehilangan data jika master gagal sebelum data yang baru ditulis sempat direplikasi ke node lain.
* Write dijalankan ulang pada read replica. Jika jumlah write banyak, read replica dapat terbebani oleh proses ini sehingga tidak mampu melayani read sebanyak biasanya.
* Semakin banyak read slave, semakin banyak data yang harus direplikasi, sehingga replication lag meningkat.
* Pada beberapa sistem, write ke master dapat memulai beberapa thread untuk menulis secara paralel, sedangkan read replica hanya mendukung penulisan berurutan dengan satu thread.
* Replication memerlukan lebih banyak hardware dan menambah kompleksitas.

<a id="sources-and-further-reading-replication"></a>

##### Sumber dan bacaan lanjutan: replication

* [Scalability, availability, stability, patterns](http://www.slideshare.net/jboner/scalability-availability-stability-patterns/)
* [Multi-master replication](https://en.wikipedia.org/wiki/Multi-master_replication)

#### Federation

<p align="center">
  <img src="images/U3qV33e.png" alt="Federation">
  <br/>
  <i><a href=https://www.youtube.com/watch?v=kKjm4ehYiMs>Sumber: Meningkatkan skala hingga 10 juta pengguna pertama</a></i>
  <span class="diagram-caption" data-diagram="u3qv33e">Keterangan: Federation memecah data menurut fungsi ke database terpisah: Forums DB, Users DB, dan Products DB. Masing-masing memiliki master (M), slave (S), dan read replica (R) sendiri, sehingga tiap kelompok dapat diskala dan dikelola secara terpisah.</span>
</p>

Federation (atau functional partitioning) memisahkan database berdasarkan fungsi. Misalnya, alih-alih satu database monolithic, Anda dapat memiliki tiga database: **forum**, **pengguna**, dan **produk**. Hasilnya, traffic read dan write ke setiap database berkurang sehingga replication lag juga berkurang. Database yang lebih kecil memungkinkan lebih banyak data muat dalam memory, yang meningkatkan cache hit karena cache locality lebih baik. Tanpa satu master pusat yang mengurutkan write, Anda dapat menulis secara paralel untuk meningkatkan throughput.

<a id="disadvantages-federation"></a>

##### Kekurangan: federation

* Federation tidak efektif jika schema Anda memerlukan fungsi atau tabel yang sangat besar.
* Anda perlu memperbarui logika aplikasi untuk menentukan database tujuan read dan write.
* Menggabungkan data dari dua database menjadi lebih rumit dengan [server link](http://stackoverflow.com/questions/5145637/querying-data-by-joining-two-tables-in-two-database-on-different-servers).
* Federation memerlukan lebih banyak hardware dan menambah kompleksitas.

<a id="sources-and-further-reading-federation"></a>

##### Sumber dan bacaan lanjutan: federation

* [Meningkatkan skala hingga 10 juta pengguna pertama](https://www.youtube.com/watch?v=kKjm4ehYiMs)

#### Sharding

<p align="center">
  <img src="images/wU8x5Id.png" alt="Sharding">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/>Sumber: Scalability, availability, stability, patterns</a></i>
  <span class="diagram-caption" data-diagram="wu8x5id">Keterangan: Application mengirim User[Adam] ke Load balancer, yang mengarahkan data ke shard berdasarkan rentang kunci: User [A-C], User [D-F], User [G-I], dan User [X-Y]. Setiap shard menyimpan sebagian baris, sehingga satu tabel tidak harus ditangani oleh satu server.</span>
</p>

Sharding mendistribusikan data ke beberapa database sehingga setiap database hanya mengelola sebagian data. Dengan database pengguna sebagai contoh, semakin banyak pengguna, semakin banyak shard yang ditambahkan ke cluster.

Serupa dengan manfaat [federation](#federation), sharding mengurangi traffic read dan write serta replication, sekaligus meningkatkan cache hit. Ukuran index juga berkurang, yang umumnya meningkatkan performance melalui query yang lebih cepat. Jika satu shard gagal, shard lainnya tetap beroperasi, meskipun Anda sebaiknya menambahkan suatu bentuk replication untuk menghindari kehilangan data. Seperti federation, tidak ada satu master pusat yang mengurutkan write, sehingga Anda dapat menulis secara paralel dengan throughput yang lebih tinggi.

Cara umum melakukan sharding pada tabel pengguna adalah berdasarkan inisial nama belakang atau lokasi geografis pengguna.

<a id="disadvantages-sharding"></a>

##### Kekurangan: sharding

* Anda perlu memperbarui logika aplikasi agar dapat bekerja dengan shard, yang bisa menghasilkan SQL query yang rumit.
* Distribusi data dalam suatu shard dapat menjadi tidak seimbang. Misalnya, sekumpulan pengguna yang sangat aktif dalam satu shard dapat meningkatkan beban shard tersebut dibandingkan shard lain.
    * Rebalancing menambah kompleksitas. Fungsi sharding berdasarkan [consistent hashing](http://www.paperplanes.de/2011/12/9/the-magic-of-consistent-hashing.html) dapat mengurangi jumlah data yang dipindahkan.
* Menggabungkan data dari beberapa shard lebih rumit.
* Sharding memerlukan lebih banyak hardware dan menambah kompleksitas.

<a id="sources-and-further-reading-sharding"></a>

##### Sumber dan bacaan lanjutan: sharding

* [Kehadiran shard](http://highscalability.com/blog/2009/8/6/an-unorthodox-approach-to-database-design-the-coming-of-the.html)
* [Arsitektur database shard](https://en.wikipedia.org/wiki/Shard_(database_architecture))
* [Consistent hashing](http://www.paperplanes.de/2011/12/9/the-magic-of-consistent-hashing.html)

#### Denormalization

Denormalization berupaya meningkatkan read performance dengan mengorbankan sebagian write performance. Salinan data yang redundan ditulis ke beberapa tabel untuk menghindari join yang mahal. Beberapa RDBMS seperti [PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) dan Oracle mendukung [materialized view](https://en.wikipedia.org/wiki/Materialized_view), yang menangani penyimpanan informasi redundan dan menjaga konsistensi salinannya.

Setelah data didistribusikan dengan teknik seperti [federation](#federation) dan [sharding](#sharding), pengelolaan join lintas data center semakin menambah kompleksitas. Denormalization mungkin dapat menghindarkan kebutuhan akan join yang rumit tersebut.

Pada sebagian besar sistem, jumlah read dapat jauh melampaui write dengan rasio 100:1 atau bahkan 1000:1. Read yang menghasilkan join database yang rumit bisa sangat mahal, karena menghabiskan banyak waktu untuk operasi disk.

<a id="disadvantages-denormalization"></a>

##### Kekurangan: denormalization

* Data diduplikasi.
* Constraint dapat membantu menjaga sinkronisasi salinan informasi yang redundan, tetapi menambah kompleksitas desain database.
* Database yang di-denormalize dengan beban write tinggi mungkin memiliki performance lebih buruk dibanding database yang di-normalize.

<a id="sources-and-further-reading-denormalization"></a>

###### Sumber dan bacaan lanjutan: denormalization

* [Denormalization](https://en.wikipedia.org/wiki/Denormalization)

#### SQL tuning

SQL tuning adalah topik yang luas dan banyak [buku](https://www.amazon.com/s/ref=nb_sb_noss_2?url=search-alias%3Daps&field-keywords=sql+tuning) telah ditulis sebagai referensi.

Melakukan **benchmark** dan **profile** penting untuk menyimulasikan serta mengungkap bottleneck.

* **Benchmark** - Simulasikan kondisi beban tinggi dengan alat seperti [ab](http://httpd.apache.org/docs/2.2/programs/ab.html).
* **Profile** - Aktifkan alat seperti [slow query log](http://dev.mysql.com/doc/refman/5.7/en/slow-query-log.html) untuk membantu melacak masalah performance.

Benchmarking dan profiling mungkin mengarahkan Anda pada optimasi berikut.

<a id="tighten-up-the-schema"></a>

##### Optimalkan schema

* MySQL menulis data ke disk dalam block yang berurutan untuk akses cepat.
* Gunakan `CHAR` alih-alih `VARCHAR` untuk field dengan panjang tetap.
    * `CHAR` memungkinkan random access yang cepat, sedangkan dengan `VARCHAR`, Anda harus menemukan akhir suatu string sebelum berpindah ke string berikutnya.
* Gunakan `TEXT` untuk block teks besar seperti artikel blog. `TEXT` juga memungkinkan pencarian boolean. Penggunaan field `TEXT` membuat pointer disimpan di disk untuk menemukan block teks tersebut.
* Gunakan `INT` untuk angka yang lebih besar hingga 2^32 atau 4 miliar.
* Gunakan `DECIMAL` untuk nilai mata uang agar terhindar dari error representasi floating point.
* Hindari menyimpan `BLOBS` berukuran besar; simpan lokasi untuk mengambil object tersebut.
* `VARCHAR(255)` merupakan jumlah karakter terbesar yang dapat dihitung dengan angka 8 bit, sehingga sering memaksimalkan penggunaan satu byte pada beberapa RDBMS.
* Tetapkan constraint `NOT NULL` jika sesuai untuk [meningkatkan performance pencarian](http://stackoverflow.com/questions/1017239/how-do-null-values-affect-performance-in-a-database-search).

<a id="use-good-indices"></a>

##### Gunakan index yang tepat

* Kolom yang Anda query (`SELECT`, `GROUP BY`, `ORDER BY`, `JOIN`) bisa lebih cepat dengan index.
* Index biasanya direpresentasikan sebagai [B-tree](https://en.wikipedia.org/wiki/B-tree) yang self-balancing, menjaga data tetap terurut, dan memungkinkan pencarian, akses berurutan, penyisipan, serta penghapusan dalam waktu logaritmik.
* Penambahan index dapat menjaga data tetap berada dalam memory, sehingga memerlukan lebih banyak ruang.
* Write juga bisa lebih lambat karena index perlu diperbarui.
* Saat memuat data dalam jumlah besar, mungkin lebih cepat menonaktifkan index, memuat data, lalu membangun ulang index.

<a id="avoid-expensive-joins"></a>

##### Hindari join yang mahal

* Lakukan [denormalization](#denormalization) jika tuntutan performance mengharuskannya.

<a id="partition-tables"></a>

##### Partisi tabel

* Pecah tabel dengan menempatkan hot spot di tabel terpisah agar lebih mudah dipertahankan dalam memory.

<a id="tune-the-query-cache"></a>

##### Sesuaikan query cache

* Dalam beberapa kasus, [query cache](https://dev.mysql.com/doc/refman/5.7/en/query-cache.html) dapat menyebabkan [masalah performance](https://www.percona.com/blog/2016/10/12/mysql-5-7-performance-tuning-immediately-after-installation/).

<a id="sources-and-further-reading-sql-tuning"></a>

##### Sumber dan bacaan lanjutan: SQL tuning

* [Tips mengoptimalkan MySQL query](http://aiddroid.com/10-tips-optimizing-mysql-queries-dont-suck/)
* [Mengapa VARCHAR(255) begitu sering digunakan?](http://stackoverflow.com/questions/1217466/is-there-a-good-reason-i-see-varchar255-used-so-often-as-opposed-to-another-l)
* [Bagaimana nilai null memengaruhi performance?](http://stackoverflow.com/questions/1017239/how-do-null-values-affect-performance-in-a-database-search)
* [Slow query log](http://dev.mysql.com/doc/refman/5.7/en/slow-query-log.html)

### NoSQL

NoSQL merupakan kumpulan item data yang direpresentasikan dalam **key-value store**, **document store**, **wide column store**, atau **graph database**. Data di-denormalize, dan join umumnya dilakukan dalam kode aplikasi. Sebagian besar NoSQL store tidak memiliki transaksi ACID penuh dan mengutamakan [eventual consistency](#eventual-consistency).

**BASE** sering digunakan untuk menjelaskan properti database NoSQL. Jika dibandingkan dengan [CAP Theorem](#cap-theorem), BASE memilih availability dibanding consistency.

* **Basically available** - Sistem menjamin availability.
* **Soft state** - State sistem dapat berubah seiring waktu, bahkan tanpa input.
* **Eventual consistency** - Sistem akan menjadi konsisten dalam suatu jangka waktu, asalkan sistem tidak menerima input selama periode tersebut.

Selain memilih antara [SQL atau NoSQL](#sql-or-nosql), memahami jenis database NoSQL yang paling sesuai dengan use case Anda juga membantu. Kita akan membahas **key-value store**, **document store**, **wide column store**, dan **graph database** pada bagian berikutnya.

#### Key-value store

> Abstraksi: hash table

Key-value store umumnya memungkinkan read dan write O(1) dan sering menggunakan memory atau SSD. Data store dapat mempertahankan key dalam [urutan leksikografis](https://en.wikipedia.org/wiki/Lexicographical_order), sehingga rentang key dapat diambil secara efisien. Key-value store dapat memungkinkan penyimpanan metadata bersama value.

Key-value store memberikan performance tinggi dan sering digunakan untuk model data sederhana atau data yang berubah cepat, seperti in-memory cache layer. Karena operasi yang disediakan terbatas, kompleksitas beralih ke application layer jika diperlukan operasi tambahan.

Key-value store merupakan dasar bagi sistem yang lebih kompleks seperti document store dan, dalam beberapa kasus, graph database.

<a id="sources-and-further-reading-key-value-store"></a>

##### Sumber dan bacaan lanjutan: key-value store

* [Key-value database](https://en.wikipedia.org/wiki/Key-value_database)
* [Kekurangan key-value store](http://stackoverflow.com/questions/4056093/what-are-the-disadvantages-of-using-a-key-value-table-over-nullable-columns-or)
* [Arsitektur Redis](http://qnimate.com/overview-of-redis-architecture/)
* [Arsitektur Memcached](https://adayinthelifeof.nl/2011/02/06/memcache-internals/)

#### Document store

> Abstraksi: key-value store dengan dokumen yang disimpan sebagai value

Document store berpusat pada dokumen (XML, JSON, binary, dan sebagainya), dengan setiap dokumen menyimpan seluruh informasi tentang suatu object. Document store menyediakan API atau query language untuk melakukan query berdasarkan struktur internal dokumen itu sendiri. *Perhatikan bahwa banyak key-value store menyertakan fitur untuk bekerja dengan metadata suatu value, sehingga batas antara kedua jenis storage ini menjadi kabur.*

Bergantung pada implementasi dasarnya, dokumen disusun berdasarkan collection, tag, metadata, atau direktori. Meskipun dokumen dapat disusun atau dikelompokkan bersama, field antar dokumen bisa sama sekali berbeda.

Beberapa document store seperti [MongoDB](https://www.mongodb.com/mongodb-architecture) dan [CouchDB](https://blog.couchdb.org/2016/08/01/couchdb-2-0-architecture/) juga menyediakan bahasa menyerupai SQL untuk melakukan query yang kompleks. [DynamoDB](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/decandia07dynamo.pdf) mendukung key-value maupun dokumen.

Document store memberikan fleksibilitas tinggi dan sering digunakan untuk bekerja dengan data yang sesekali berubah.

<a id="sources-and-further-reading-document-store"></a>

##### Sumber dan bacaan lanjutan: document store

* [Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database)
* [Arsitektur MongoDB](https://www.mongodb.com/mongodb-architecture)
* [Arsitektur CouchDB](https://blog.couchdb.org/2016/08/01/couchdb-2-0-architecture/)
* [Arsitektur Elasticsearch](https://www.elastic.co/blog/found-elasticsearch-from-the-bottom-up)

#### Wide column store

<p align="center">
  <img src="images/n16iOGk.png" alt="Wide column store">
  <br/>
  <i><a href=http://blog.grio.com/2015/11/sql-nosql-a-brief-history.html>Sumber: Sejarah singkat SQL & NoSQL</a></i>
  <span class="diagram-caption" data-diagram="n16iogk">Keterangan: Contoh struktur wide column store: super column family companies membungkus dua column family, address dan website. Satu row key menampung keduanya, dan setiap column family berisi kolom seperti city, state, street, subdomain, domain, dan protocol. Istilah penyusunnya dipertahankan dalam bahasa Inggris.</span>
</p>

> Abstraksi: nested map `ColumnFamily<RowKey, Columns<ColKey, Value, Timestamp>>`

Unit data dasar wide column store adalah column (pasangan name/value). Column dapat dikelompokkan dalam column family (serupa dengan tabel SQL). Super column family mengelompokkan column family lebih lanjut. Anda dapat mengakses setiap column secara independen dengan row key, dan column dengan row key yang sama membentuk sebuah row. Setiap value memuat timestamp untuk versioning dan conflict resolution.

Google memperkenalkan [Bigtable](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf) sebagai wide column store pertama, yang memengaruhi [HBase](https://www.edureka.co/blog/hbase-architecture/) open source yang sering digunakan dalam ekosistem Hadoop, serta [Cassandra](http://docs.datastax.com/en/cassandra/3.0/cassandra/architecture/archIntro.html) dari Facebook. Store seperti BigTable, HBase, dan Cassandra mempertahankan key dalam urutan leksikografis, sehingga rentang key tertentu dapat diambil secara efisien.

Wide column store menawarkan availability dan scalability tinggi. Jenis ini sering digunakan untuk dataset yang sangat besar.

<a id="sources-and-further-reading-wide-column-store"></a>

##### Sumber dan bacaan lanjutan: wide column store

* [Sejarah singkat SQL & NoSQL](http://blog.grio.com/2015/11/sql-nosql-a-brief-history.html)
* [Arsitektur Bigtable](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf)
* [Arsitektur HBase](https://www.edureka.co/blog/hbase-architecture/)
* [Arsitektur Cassandra](http://docs.datastax.com/en/cassandra/3.0/cassandra/architecture/archIntro.html)

#### Graph database

<p align="center">
  <img src="images/fNcl65g.png" alt="Graph database">
  <br/>
  <i><a href=https://en.wikipedia.org/wiki/File:GraphDatabase_PropertyGraph.png>Sumber: Graph database</a></i>
  <span class="diagram-caption" data-diagram="fncl65g">Keterangan: Graf memuat node Alice, Bob, dan grup Chess beserta edge berlabel knows dan is_member. Dua edge lain berlabel Members, kemungkinan salah ketik untuk is_member pada sumber asli. Edge dapat menyimpan properti seperti Id dan Since, sehingga hubungan ikut menjadi bagian dari model data.</span>
</p>

> Abstraksi: graph

Dalam graph database, setiap node merupakan record dan setiap arc merupakan hubungan antara dua node. Graph database dioptimalkan untuk merepresentasikan hubungan kompleks dengan banyak foreign key atau hubungan many-to-many.

Graph database menawarkan performance tinggi untuk model data dengan hubungan kompleks, seperti jejaring sosial. Jenis ini relatif baru dan belum digunakan secara luas; alat pengembangan serta sumber belajar mungkin lebih sulit ditemukan. Banyak graph hanya dapat diakses dengan [REST API](#representational-state-transfer-rest).

<a id="sources-and-further-reading-graph"></a>

##### Sumber dan bacaan lanjutan: graph

* [Graph database](https://en.wikipedia.org/wiki/Graph_database)
* [Neo4j](https://neo4j.com/)
* [FlockDB](https://blog.twitter.com/2010/introducing-flockdb)

<a id="sources-and-further-reading-nosql"></a>

#### Sumber dan bacaan lanjutan: NoSQL

* [Penjelasan istilah BASE](http://stackoverflow.com/questions/3342497/explanation-of-base-terminology)
* [Survei database NoSQL dan panduan pemilihan](https://medium.com/baqend-blog/nosql-databases-a-survey-and-decision-guidance-ea7823a822d#.wskogqenq)
* [Scalability](https://web.archive.org/web/20220602114024/https://www.lecloud.net/post/7994751381/scalability-for-dummies-part-2-database)
* [Pengantar NoSQL](https://www.youtube.com/watch?v=qI_g07C_Q5I)
* [NoSQL patterns](http://horicky.blogspot.com/2009/11/nosql-patterns.html)

<a id="sql-or-nosql"></a>

### SQL atau NoSQL

<p align="center">
  <img src="images/wXGqG5f.png" alt="SQL atau NoSQL: dua model data">
  <br/>
  <i><a href=https://www.infoq.com/articles/Transition-RDBMS-NoSQL/>Sumber: Beralih dari RDBMS ke NoSQL</a></i>
  <span class="diagram-caption" data-diagram="wxgqg5f">Keterangan: Perbandingan model data relasional dan model data dokumen. Tabel relasional menata baris dan kolom dengan format yang kaku, sedangkan model dokumen menyimpan dokumen kompleks yang bersarang dengan format record yang bervariasi.</span>
</p>

Alasan memilih **SQL**:

* Data terstruktur
* Schema ketat
* Data relasional
* Kebutuhan akan join yang kompleks
* Transaksi
* Pola scaling yang jelas
* Lebih mapan: developer, komunitas, kode, alat, dan sebagainya
* Lookup melalui index sangat cepat

Alasan memilih **NoSQL**:

* Data semi-terstruktur
* Schema dinamis atau fleksibel
* Data non-relasional
* Tidak memerlukan join yang kompleks
* Menyimpan banyak TB (atau PB) data
* Workload yang sangat intensif data
* Throughput IOPS yang sangat tinggi

Contoh data yang cocok untuk NoSQL:

* Ingest data clickstream dan log secara cepat
* Data leaderboard atau penilaian
* Data sementara, seperti keranjang belanja
* Tabel yang sering diakses ('hot')
* Tabel metadata/lookup

<a id="sources-and-further-reading-sql-or-nosql"></a>

##### Sumber dan bacaan lanjutan: SQL atau NoSQL

* [Meningkatkan skala hingga 10 juta pengguna pertama](https://www.youtube.com/watch?v=kKjm4ehYiMs)
* [Perbedaan SQL vs NoSQL](https://www.sitepoint.com/sql-vs-nosql-differences/)

## Cache

<p align="center">
  <img src="images/Q6z24La.png" alt="Cache di depan worker pool">
  <br/>
  <i><a href=http://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html>Sumber: Pola scalable system design</a></i>
  <span class="diagram-caption" data-diagram="q6z24la">Keterangan: Dispatcher memeriksa Cache lebih dahulu. Jika hasilnya ada, hasil itu langsung dikembalikan ke Client. Jika tidak ada, request diteruskan ke salah satu Worker di Worker Pool, lalu hasilnya disimpan ke Cache dan dikembalikan ke Client.</span>
</p>

Caching mempercepat waktu pemuatan halaman dan dapat mengurangi beban server serta database Anda. Dalam model ini, dispatcher terlebih dahulu memeriksa apakah request pernah dibuat sebelumnya dan mencoba menemukan hasil terdahulu untuk dikembalikan, sehingga eksekusi sebenarnya dapat dihindari.

Database sering mendapat manfaat dari distribusi read dan write yang merata di seluruh partition-nya. Item populer dapat membuat distribusi tidak seimbang sehingga menyebabkan bottleneck. Menempatkan cache di depan database dapat membantu menyerap beban yang tidak merata dan lonjakan traffic.

### Client caching

Cache dapat ditempatkan di sisi client (OS atau browser), [sisi server](#reverse-proxy-web-server), atau dalam cache layer tersendiri.

### CDN caching

[CDN](#content-delivery-network) dianggap sebagai salah satu jenis cache.

### Web server caching

[Reverse proxy](#reverse-proxy-web-server) dan cache seperti [Varnish](https://www.varnish-cache.org/) dapat menyajikan konten statis maupun dinamis secara langsung. Web server juga dapat menyimpan request dalam cache dan mengembalikan respons tanpa harus menghubungi application server.

### Database caching

Database Anda biasanya memiliki suatu bentuk caching dalam konfigurasi default, yang dioptimalkan untuk use case umum. Menyesuaikan pengaturan ini untuk pola penggunaan tertentu dapat semakin meningkatkan performance.

### Application caching

In-memory cache seperti Memcached dan Redis merupakan key-value store di antara aplikasi dan storage data Anda. Karena data berada di RAM, aksesnya jauh lebih cepat daripada database biasa yang menyimpan data di disk. Kapasitas RAM lebih terbatas daripada disk, sehingga algoritma [cache invalidation](https://en.wikipedia.org/wiki/Cache_algorithms) seperti [least recently used (LRU)](https://en.wikipedia.org/wiki/Cache_replacement_policies#Least_recently_used_(LRU)) dapat membantu menghapus entry 'cold' dan mempertahankan data 'hot' dalam RAM.

Redis memiliki fitur tambahan berikut:

* Opsi persistence
* Struktur data bawaan seperti sorted set dan list

Ada beberapa tingkat caching yang terbagi dalam dua kategori umum: **database query** dan **object**:

* Tingkat row
* Tingkat query
* Object lengkap yang dapat diserialisasi
* HTML yang sudah dirender sepenuhnya

Umumnya, Anda sebaiknya mencoba menghindari caching berbasis file karena menyulitkan cloning dan auto-scaling.

<a id="caching-at-the-database-query-level"></a>

### Caching pada tingkat database query

Setiap kali melakukan query ke database, buat hash dari query sebagai key dan simpan hasilnya dalam cache. Pendekatan ini memiliki masalah terkait expiration:

* Hasil cache dari query yang kompleks sulit dihapus
* Jika satu bagian data berubah, seperti satu cell tabel, Anda perlu menghapus seluruh query dalam cache yang mungkin menyertakan cell yang berubah tersebut

<a id="caching-at-the-object-level"></a>

### Caching pada tingkat object

Pandang data Anda sebagai object, serupa dengan yang Anda lakukan dalam kode aplikasi. Buat aplikasi Anda menyusun dataset dari database menjadi instance class atau struktur data:

* Hapus object dari cache jika data yang mendasarinya berubah
* Memungkinkan pemrosesan asynchronous: worker menyusun object dengan menggunakan object terbaru dalam cache

Saran data yang dapat disimpan dalam cache:

* Session pengguna
* Halaman web yang sudah dirender sepenuhnya
* Activity stream
* Data graph pengguna

<a id="when-to-update-the-cache"></a>

### Kapan memperbarui cache

Karena jumlah data yang dapat disimpan dalam cache terbatas, Anda perlu menentukan strategi pembaruan cache yang paling sesuai dengan use case Anda.

#### Cache-aside

<p align="center">
  <img src="images/ONjORqk.png" alt="Cache-aside">
  <br/>
  <i><a href=http://www.slideshare.net/tmatyashovsky/from-cache-to-in-memory-data-grid-introduction-to-hazelcast>Sumber: Dari cache ke in-memory data grid</a></i>
  <span class="diagram-caption" data-diagram="onjorqk">Keterangan: Client membaca dari Cache; bila data tidak ada di sana, Client membaca dari Storage. Aplikasi lalu menyimpan hasilnya ke Cache agar permintaan berikutnya dapat dilayani lebih cepat.</span>
</p>

Aplikasi bertanggung jawab melakukan read dan write ke storage. Cache tidak berinteraksi langsung dengan storage. Aplikasi melakukan langkah berikut:

* Mencari entry dalam cache, yang menghasilkan cache miss
* Memuat entry dari database
* Menambahkan entry ke cache
* Mengembalikan entry

```python
def get_user(self, user_id):
    user = cache.get("user.{0}", user_id)
    if user is None:
        user = db.query("SELECT * FROM users WHERE user_id = {0}", user_id)
        if user is not None:
            key = "user.{0}".format(user_id)
            cache.set(key, json.dumps(user))
    return user
```

[Memcached](https://memcached.org/) umumnya digunakan dengan cara ini.

Read berikutnya atas data yang ditambahkan ke cache akan cepat. Cache-aside juga disebut lazy loading. Hanya data yang diminta yang disimpan dalam cache, sehingga cache tidak dipenuhi data yang tidak diminta.

<a id="disadvantages-cache-aside"></a>

##### Kekurangan: cache-aside

* Setiap cache miss memerlukan tiga perjalanan, yang dapat menyebabkan penundaan yang terasa.
* Data dapat menjadi usang jika diperbarui di database. Masalah ini dapat dikurangi dengan menetapkan time-to-live (TTL) yang memaksa pembaruan entry cache, atau dengan menggunakan write-through.
* Ketika node gagal, node tersebut digantikan oleh node baru yang kosong, sehingga latency meningkat.

#### Write-through

<p align="center">
  <img src="images/0vBc0hN.png" alt="Write-through">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/>Sumber: Scalability, availability, stability, patterns</a></i>
  <span class="diagram-caption" data-diagram="0vbc0hn">Keterangan: Alur write-through: data ditulis ke Cache lebih dahulu, lalu disimpan ke DB, dan setelah itu jawaban dikembalikan ke User. Cache dan database diperbarui pada jalur penulisan yang sama, sehingga keduanya cenderung konsisten.</span>
</p>

Aplikasi menggunakan cache sebagai data store utama untuk read dan write, sementara cache bertanggung jawab melakukan read dan write ke database:

* Aplikasi menambahkan/memperbarui entry dalam cache
* Cache menulis entry ke data store secara synchronous
* Mengembalikan hasil

Kode aplikasi:

```python
set_user(12345, {"foo":"bar"})
```

Kode cache:

```python
def set_user(user_id, values):
    user = db.query("UPDATE Users WHERE id = {0}", user_id, values)
    cache.set(user_id, user)
```

Write-through merupakan operasi yang lambat secara keseluruhan karena operasi write, tetapi read berikutnya atas data yang baru ditulis akan cepat. Pengguna umumnya lebih toleran terhadap latency saat memperbarui data daripada saat membaca data. Data dalam cache tidak usang.

<a id="disadvantages-write-through"></a>

##### Kekurangan: write through

* Ketika node baru dibuat akibat kegagalan atau scaling, node tersebut tidak akan menyimpan entry dalam cache sampai entry diperbarui di database. Penggunaan cache-aside bersama write-through dapat mengurangi masalah ini.
* Sebagian besar data yang ditulis mungkin tidak pernah dibaca; dampaknya dapat dikurangi dengan TTL.

#### Write-behind (write-back)

<p align="center">
  <img src="images/rgSrvjG.png" alt="Write-behind (write-back)">
  <br/>
  <i><a href=http://www.slideshare.net/jboner/scalability-availability-stability-patterns/>Sumber: Scalability, availability, stability, patterns</a></i>
  <span class="diagram-caption" data-diagram="rgsrvjg">Keterangan: Alur write-behind mengikuti urutan pada gambar: User menulis ke Cache, Cache menambahkan event ke Queue, lalu jawaban dikembalikan ke User tanpa menunggu DB. Event processor mengambil event dari Queue secara asinkron dan menuliskannya ke DB.</span>
</p>

Dalam write-behind, aplikasi melakukan langkah berikut:

* Menambahkan/memperbarui entry dalam cache
* Menulis entry ke data store secara asynchronous untuk meningkatkan write performance

<a id="disadvantages-write-behind"></a>

##### Kekurangan: write-behind

* Data dapat hilang jika cache gagal sebelum isinya mencapai data store.
* Implementasi write-behind lebih kompleks daripada cache-aside atau write-through.

#### Refresh-ahead

<p align="center">
  <img src="images/kxtjqgE.png" alt="Refresh-ahead">
  <br/>
  <i><a href=http://www.slideshare.net/tmatyashovsky/from-cache-to-in-memory-data-grid-introduction-to-hazelcast>Sumber: Dari cache ke in-memory data grid</a></i>
  <span class="diagram-caption" data-diagram="kxtjqge">Keterangan: Cache menyajikan data ke Client dan memperbarui entry sebelum kedaluwarsa dengan membaca ulang dari Storage. Garis putus-putus menandai pembaruan proaktif itu, sehingga permintaan berikutnya tidak perlu menunggu cache miss.</span>
</p>

Anda dapat mengonfigurasi cache agar secara otomatis memperbarui entry yang baru-baru ini diakses sebelum entry tersebut kedaluwarsa.

Refresh-ahead dapat mengurangi latency dibanding read-through jika cache dapat memprediksi dengan akurat item mana yang kemungkinan diperlukan di masa mendatang.

<a id="disadvantages-refresh-ahead"></a>

##### Kekurangan: refresh-ahead

* Prediksi yang tidak akurat tentang item yang kemungkinan diperlukan di masa mendatang dapat menghasilkan performance yang lebih rendah dibanding tanpa refresh-ahead.

<a id="disadvantages-cache"></a>

### Kekurangan: cache

* Perlu menjaga consistency antara cache dan source of truth seperti database melalui [cache invalidation](https://en.wikipedia.org/wiki/Cache_algorithms).
* Cache invalidation merupakan masalah yang sulit, dengan kompleksitas tambahan untuk menentukan kapan cache diperbarui.
* Perlu mengubah aplikasi, misalnya dengan menambahkan Redis atau memcached.

<a id="sources-and-further-reading-10"></a>

### Sumber dan bacaan lanjutan

* [Dari cache ke in-memory data grid](http://www.slideshare.net/tmatyashovsky/from-cache-to-in-memory-data-grid-introduction-to-hazelcast)
* [Pola scalable system design](http://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html)
* [Pengantar perancangan arsitektur sistem berskala besar](http://lethain.com/introduction-to-architecting-systems-for-scale/)
* [Scalability, availability, stability, patterns](http://www.slideshare.net/jboner/scalability-availability-stability-patterns/)
* [Scalability](https://web.archive.org/web/20230126233752/https://www.lecloud.net/post/9246290032/scalability-for-dummies-part-3-cache)
* [Strategi AWS ElastiCache](http://docs.aws.amazon.com/AmazonElastiCache/latest/UserGuide/Strategies.html)
* [Wikipedia](https://en.wikipedia.org/wiki/Cache_(computing))

## Asynchronism

<p align="center">
  <img src="images/54GYsSx.png" alt="Alur asynchronism dengan message queue">
  <br/>
  <i><a href=http://lethain.com/introduction-to-architecting-systems-for-scale/#platform_layer>Sumber: Pengantar perancangan arsitektur sistem berskala besar</a></i>
  <span class="diagram-caption" data-diagram="54gyssx">Keterangan: Request masuk ke Web Server. Web Server menulis ke Database dan mengirim pesan ke Message Queue; Queue Consumer mengambil pesan dari antrean lalu memperbarui Database. Pola ini memisahkan pekerjaan lambat dari jalur permintaan yang menunggu jawaban.</span>
</p>

Alur kerja asynchronous membantu mengurangi waktu request untuk operasi mahal yang jika tidak demikian akan dilakukan langsung dalam alur request. Alur ini juga dapat membantu dengan mengerjakan pekerjaan yang memakan waktu lebih awal, seperti agregasi data berkala.

### Message queues

Message queue menerima, menahan, dan mengirim pesan. Jika suatu operasi terlalu lambat untuk dilakukan langsung dalam alur request, Anda dapat menggunakan message queue dengan alur kerja berikut:

* Aplikasi memublikasikan job ke queue, lalu memberi tahu pengguna tentang status job
* Worker mengambil job dari queue, memprosesnya, lalu memberi sinyal bahwa job selesai

Pengguna tidak terhambat dan job diproses di background. Selama itu, client dapat melakukan sedikit pemrosesan agar task tampak sudah selesai. Misalnya, saat mengirim tweet, tweet dapat langsung tampil di timeline Anda, tetapi mungkin diperlukan waktu sebelum tweet benar-benar terkirim ke semua follower Anda.

**[Redis](https://redis.io/)** berguna sebagai message broker sederhana, tetapi pesan dapat hilang.

**[RabbitMQ](https://www.rabbitmq.com/)** populer, tetapi mengharuskan Anda menyesuaikan diri dengan protokol 'AMQP' dan mengelola node sendiri.

**[Amazon SQS](https://aws.amazon.com/sqs/)** merupakan layanan hosted, tetapi dapat memiliki latency tinggi dan kemungkinan pesan dikirim dua kali.

### Task queues

Task queue menerima task beserta data terkait, menjalankannya, lalu mengirimkan hasilnya. Task queue dapat mendukung scheduling dan digunakan untuk menjalankan job yang membutuhkan komputasi intensif di background.

**[Celery](https://docs.celeryproject.org/en/stable/)** mendukung scheduling dan terutama mendukung python.

### Back pressure

Jika queue mulai bertambah besar secara signifikan, ukurannya dapat melampaui memory, sehingga terjadi cache miss, read dari disk, dan performance yang semakin lambat. [Back pressure](http://mechanical-sympathy.blogspot.com/2012/05/apply-back-pressure-when-overloaded.html) dapat membantu dengan membatasi ukuran queue, sehingga throughput tetap tinggi dan waktu respons job yang sudah berada dalam queue tetap baik. Setelah queue penuh, client menerima status server busy atau kode status HTTP 503 untuk mencoba lagi nanti. Client dapat mengulangi request di lain waktu, mungkin dengan [exponential backoff](https://en.wikipedia.org/wiki/Exponential_backoff).

<a id="disadvantages-asynchronism"></a>

### Kekurangan: asynchronism

* Use case seperti perhitungan ringan dan alur kerja real-time mungkin lebih cocok menggunakan operasi synchronous karena penambahan queue dapat menambah penundaan dan kompleksitas.

<a id="sources-and-further-reading-11"></a>

### Sumber dan bacaan lanjutan

* [Semuanya soal angka](https://www.youtube.com/watch?v=1KRYH75wgy4)
* [Menerapkan back pressure saat kelebihan beban](http://mechanical-sympathy.blogspot.com/2012/05/apply-back-pressure-when-overloaded.html)
* [Little's law](https://en.wikipedia.org/wiki/Little%27s_law)
* [Apa perbedaan message queue dan task queue?](https://www.quora.com/What-is-the-difference-between-a-message-queue-and-a-task-queue-Why-would-a-task-queue-require-a-message-broker-like-RabbitMQ-Redis-Celery-or-IronMQ-to-function)

<a id="communication"></a>

## Komunikasi

<p align="center">
  <img src="images/5KeocQs.jpg" alt="Model tujuh lapisan OSI">
  <br/>
  <i><a href=http://www.escotal.com/osilayer.html>Sumber: Model OSI 7 layer</a></i>
  <span class="diagram-caption" data-diagram="5keocqs">Keterangan: Tabel model OSI dari lapisan Application (7) sampai Physical (1), beserta contoh aplikasi, protokol, dan perangkat pada kolom ketiga. Nama lapisan, protokol, dan perangkat dipertahankan dalam bahasa Inggris; teks penjelas dan judul kolom diterjemahkan pada halaman Keterangan diagram.</span>
</p>

### Hypertext transfer protocol (HTTP)

HTTP adalah metode untuk mengodekan dan mengangkut data antara client dan server. HTTP merupakan protokol request/response: client mengirim request dan server mengirim respons berisi konten yang relevan serta informasi status penyelesaian request. HTTP bersifat self-contained, sehingga request dan respons dapat melewati banyak router dan server perantara yang melakukan load balancing, caching, encryption, dan compression.

HTTP request dasar terdiri dari verb (method) dan resource (endpoint). Berikut beberapa HTTP verb yang umum:

| Verb | Penjelasan | Idempotent* | Safe | Cacheable |
|---|---|---|---|---|
| GET | Membaca resource | Ya | Ya | Ya |
| POST | Membuat resource atau memicu proses yang menangani data | Tidak | Tidak | Ya jika respons memuat informasi freshness |
| PUT | Membuat atau mengganti resource | Ya | Tidak | Tidak |
| PATCH | Memperbarui sebagian resource | Tidak | Tidak | Ya jika respons memuat informasi freshness |
| DELETE | Menghapus resource | Ya | Tidak | Tidak |

*Dapat dipanggil berkali-kali tanpa menghasilkan hasil yang berbeda.

HTTP adalah protokol application layer yang bergantung pada protokol tingkat lebih rendah seperti **TCP** dan **UDP**.

<a id="sources-and-further-reading-http"></a>

#### Sumber dan bacaan lanjutan: HTTP

* [Apa itu HTTP?](https://www.nginx.com/resources/glossary/http/)
* [Perbedaan HTTP dan TCP](https://www.quora.com/What-is-the-difference-between-HTTP-protocol-and-TCP-protocol)
* [Perbedaan PUT dan PATCH](https://laracasts.com/discuss/channels/general-discussion/whats-the-differences-between-put-and-patch?page=1)

### Transmission control protocol (TCP)

<p align="center">
  <img src="images/JdAsdvG.jpg" alt="Transmission control protocol (TCP)">
  <br/>
  <i><a href=http://www.wildbunny.co.uk/blog/2012/10/09/how-to-make-a-multi-player-game-part-1/>Sumber: Cara membuat game multiplayer</a></i>
  <span class="diagram-caption" data-diagram="jdasdvg">Keterangan: TCP bersifat connection oriented. Data dikirim sebagai paket berurutan dan penerima memeriksa keutuhannya; jika data rusak, penerima meminta pengiriman ulang.</span>
</p>

TCP adalah protokol connection-oriented pada [jaringan IP](https://en.wikipedia.org/wiki/Internet_Protocol). Koneksi dibuat dan diakhiri menggunakan [handshake](https://en.wikipedia.org/wiki/Handshaking). Seluruh packet yang dikirim dijamin mencapai tujuan dalam urutan aslinya dan tanpa kerusakan melalui:

* Sequence number dan [checksum field](https://en.wikipedia.org/wiki/Transmission_Control_Protocol#Checksum_computation) untuk setiap packet
* Packet [acknowledgement](https://en.wikipedia.org/wiki/Acknowledgement_(data_networks)) dan pengiriman ulang otomatis

Jika pengirim tidak menerima respons yang benar, packet akan dikirim ulang. Jika terjadi beberapa timeout, koneksi diputus. TCP juga menerapkan [flow control](https://en.wikipedia.org/wiki/Flow_control_(data)) dan [congestion control](https://en.wikipedia.org/wiki/Network_congestion#Congestion_control). Jaminan ini menimbulkan penundaan dan umumnya menghasilkan transmisi yang kurang efisien dibanding UDP.

Untuk menjamin throughput tinggi, web server dapat mempertahankan banyak koneksi TCP terbuka, sehingga penggunaan memory tinggi. Mempertahankan banyak koneksi terbuka antara thread web server dan, misalnya, server [memcached](https://memcached.org/) dapat memerlukan resource besar. [Connection pooling](https://en.wikipedia.org/wiki/Connection_pool) dapat membantu, selain beralih ke UDP jika sesuai.

TCP berguna untuk aplikasi yang memerlukan keandalan tinggi tetapi tidak terlalu kritis terhadap waktu. Contohnya adalah web server, informasi database, SMTP, FTP, dan SSH.

Gunakan TCP daripada UDP ketika:

* Anda memerlukan seluruh data tiba secara utuh
* Anda ingin memanfaatkan throughput jaringan secara otomatis berdasarkan perkiraan terbaik

### User datagram protocol (UDP)

<p align="center">
  <img src="images/yzDrJtA.jpg" alt="User datagram protocol (UDP)">
  <br/>
  <i><a href=http://www.wildbunny.co.uk/blog/2012/10/09/how-to-make-a-multi-player-game-part-1/>Sumber: Cara membuat game multiplayer</a></i>
  <span class="diagram-caption" data-diagram="yzdrjta">Keterangan: UDP bersifat connectionless. Paket dikirim tanpa jaminan urutan atau kelengkapan, dan penerima tidak meminta pengiriman ulang ketika ada data yang hilang.</span>
</p>

UDP bersifat connectionless. Jaminan datagram (serupa dengan packet) hanya berlaku pada tingkat datagram. Datagram mungkin tiba di tujuan tidak berurutan atau bahkan tidak tiba sama sekali. UDP tidak mendukung congestion control. Tanpa jaminan yang didukung TCP, UDP umumnya lebih efisien.

UDP dapat melakukan broadcast, yaitu mengirim datagram ke semua perangkat dalam subnet. Ini berguna untuk [DHCP](https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol) karena client belum menerima alamat IP, sehingga TCP tidak dapat mengalirkan data tanpa alamat IP tersebut.

UDP kurang andal, tetapi cocok untuk use case real-time seperti VoIP, video chat, streaming, dan game multiplayer real-time.

Gunakan UDP daripada TCP ketika:

* Anda memerlukan latency serendah mungkin
* Data yang terlambat lebih buruk daripada data yang hilang
* Anda ingin mengimplementasikan error correction sendiri

<a id="sources-and-further-reading-tcp-and-udp"></a>

#### Sumber dan bacaan lanjutan: TCP dan UDP

* [Networking untuk pemrograman game](https://gafferongames.com/post/udp_vs_tcp/)
* [Perbedaan utama protokol TCP dan UDP](http://www.cyberciti.biz/faq/key-differences-between-tcp-and-udp-protocols/)
* [Perbedaan TCP dan UDP](http://stackoverflow.com/questions/5970383/difference-between-tcp-and-udp)
* [Transmission control protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol)
* [User datagram protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol)
* [Scaling memcache di Facebook](http://www.cs.bu.edu/~jappavoo/jappavoo.github.com/451/papers/memcache-fb.pdf)

### Remote procedure call (RPC)

<p align="center">
  <img src="images/iF4Mkb5.png" alt="Remote procedure call (RPC)">
  <br/>
  <i><a href=http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview>Sumber: Menghadapi wawancara system design</a></i>
  <span class="diagram-caption" data-diagram="if4mkb5">Keterangan: Client process memuat client program, client stub procedure, dan communication module. Request dikirim ke server process, yang memuat communication module, dispatcher, server stub procedure, dan service procedure; jawabannya kembali sebagai Reply dari server stub ke client stub. Stub menyembunyikan detail komunikasi dari program pemanggil.</span>
</p>

Dalam RPC, client menyebabkan sebuah prosedur dieksekusi di address space yang berbeda, biasanya pada remote server. Prosedur ditulis seolah-olah merupakan local procedure call, dengan menyembunyikan detail komunikasi dengan server dari program client. Remote call biasanya lebih lambat dan kurang andal daripada local call, sehingga membedakan RPC call dari local call akan membantu. Framework RPC yang populer meliputi [Protobuf](https://developers.google.com/protocol-buffers/), [Thrift](https://thrift.apache.org/), dan [Avro](https://avro.apache.org/docs/current/).

RPC adalah protokol request-response:

* **Client program** - Memanggil client stub procedure. Parameter dimasukkan ke stack seperti pada local procedure call.
* **Client stub procedure** - Melakukan marshalling (mengemas) procedure id dan argumen menjadi pesan request.
* **Client communication module** - OS mengirim pesan dari client ke server.
* **Server communication module** - OS meneruskan packet yang masuk ke server stub procedure.
* **Server stub procedure** - Melakukan unmarshalling hasil, memanggil prosedur server yang sesuai dengan procedure id, dan meneruskan argumen yang diberikan.
* Respons server mengulangi langkah-langkah di atas dalam urutan terbalik.

Contoh RPC call:

```
GET /someoperation?data=anId

POST /anotheroperation
{
  "data":"anId";
  "anotherdata": "another value"
}
```

RPC berfokus pada penyediaan akses ke perilaku. RPC sering digunakan untuk komunikasi internal demi performance, karena Anda dapat membuat native call secara khusus agar lebih sesuai dengan use case Anda.

Pilih native library (juga disebut SDK) ketika:

* Anda mengetahui platform tujuan Anda.
* Anda ingin mengontrol cara "logika" Anda diakses.
* Anda ingin mengontrol bagaimana penanganan error dilakukan di luar library Anda.
* Performance dan pengalaman pengguna akhir merupakan perhatian utama Anda.

HTTP API yang mengikuti **REST** cenderung lebih sering digunakan untuk API publik.

<a id="disadvantages-rpc"></a>

#### Kekurangan: RPC

* RPC client menjadi tightly coupled dengan implementasi layanan.
* API baru harus didefinisikan untuk setiap operasi atau use case baru.
* Debugging RPC bisa sulit.
* Anda mungkin tidak dapat langsung menggunakan teknologi yang sudah ada. Misalnya, mungkin diperlukan upaya tambahan untuk memastikan [RPC call disimpan dengan benar dalam cache](https://web.archive.org/web/20170608193645/http://etherealbits.com/2012/12/debunking-the-myths-of-rpc-rest/) pada caching server seperti [Squid](http://www.squid-cache.org/).

### Representational state transfer (REST)

REST adalah gaya arsitektur yang menerapkan model client/server, dengan client melakukan tindakan pada sekumpulan resource yang dikelola server. Server menyediakan representasi resource dan tindakan yang dapat memanipulasi atau memperoleh representasi baru dari resource. Semua komunikasi harus stateless dan cacheable.

Ada empat karakteristik RESTful interface:

* **Identifikasi resource (URI dalam HTTP)** - Gunakan URI yang sama terlepas dari operasi apa pun.
* **Perubahan melalui representasi (Verb dalam HTTP)** - Gunakan verb, header, dan body.
* **Pesan error yang menjelaskan dirinya sendiri (status respons dalam HTTP)** - Gunakan status code, jangan membuat ulang sesuatu yang sudah tersedia.
* **[HATEOAS](http://restcookbook.com/Basics/hateoas/) (HTML interface untuk HTTP)** - Layanan web Anda sebaiknya dapat diakses sepenuhnya melalui browser.

Contoh REST call:

```
GET /someresources/anId

PUT /someresources/anId
{"anotherdata": "another value"}
```

REST berfokus pada penyediaan akses ke data. REST meminimalkan coupling antara client/server dan sering digunakan untuk HTTP API publik. REST menggunakan cara yang lebih umum dan seragam untuk menyediakan akses ke resource melalui URI, [representasi melalui header](https://github.com/for-GET/know-your-http-well/blob/master/headers.md), serta tindakan melalui verb seperti GET, POST, PUT, DELETE, dan PATCH. Karena stateless, REST cocok untuk horizontal scaling dan partitioning.

<a id="disadvantages-rest"></a>

#### Kekurangan: REST

* Karena REST berfokus pada penyediaan akses ke data, pendekatan ini mungkin kurang cocok jika resource tidak secara alami tersusun atau diakses dalam hierarki sederhana. Misalnya, mengembalikan seluruh record yang diperbarui selama satu jam terakhir dan cocok dengan sekumpulan event tertentu tidak mudah dinyatakan sebagai path. Dengan REST, ini kemungkinan diimplementasikan melalui kombinasi URI path, query parameter, dan mungkin request body.
* REST biasanya bergantung pada beberapa verb (GET, POST, PUT, DELETE, dan PATCH) yang terkadang tidak sesuai dengan use case Anda. Misalnya, memindahkan dokumen kedaluwarsa ke folder arsip mungkin tidak dapat dinyatakan dengan pas melalui verb tersebut.
* Pengambilan resource yang rumit dengan hierarki bertingkat memerlukan beberapa round trip antara client dan server untuk merender satu tampilan, misalnya mengambil isi artikel blog beserta komentarnya. Untuk aplikasi mobile yang beroperasi dalam kondisi jaringan yang berubah-ubah, beberapa round trip ini sangat tidak diinginkan.
* Seiring waktu, lebih banyak field mungkin ditambahkan ke respons API dan client lama akan menerima semua field data baru, termasuk yang tidak diperlukan. Akibatnya, ukuran payload membengkak dan latency meningkat.

<a id="rpc-and-rest-calls-comparison"></a>

### Perbandingan RPC dan REST call

| Operasi | RPC | REST |
|---|---|---|
| Mendaftar    | **POST** /signup | **POST** /persons |
| Mengundurkan diri    | **POST** /resign<br/>{<br/>"personid": "1234"<br/>} | **DELETE** /persons/1234 |
| Membaca data seseorang | **GET** /readPerson?personid=1234 | **GET** /persons/1234 |
| Membaca daftar item seseorang | **GET** /readUsersItemsList?personid=1234 | **GET** /persons/1234/items |
| Menambahkan item ke daftar item seseorang | **POST** /addItemToUsersItemsList<br/>{<br/>"personid": "1234";<br/>"itemid": "456"<br/>} | **POST** /persons/1234/items<br/>{<br/>"itemid": "456"<br/>} |
| Memperbarui item    | **POST** /modifyItem<br/>{<br/>"itemid": "456";<br/>"key": "value"<br/>} | **PUT** /items/456<br/>{<br/>"key": "value"<br/>} |
| Menghapus item | **POST** /removeItem<br/>{<br/>"itemid": "456"<br/>} | **DELETE** /items/456 |

<p align="center">
  <i><a href=https://apihandyman.io/do-you-really-know-why-you-prefer-rest-over-rpc/>Sumber: Apakah Anda benar-benar tahu mengapa lebih memilih REST daripada RPC</a></i>
</p>

<a id="sources-and-further-reading-rest-and-rpc"></a>

#### Sumber dan bacaan lanjutan: REST dan RPC

* [Apakah Anda benar-benar tahu mengapa lebih memilih REST daripada RPC](https://apihandyman.io/do-you-really-know-why-you-prefer-rest-over-rpc/)
* [Kapan pendekatan seperti RPC lebih sesuai daripada REST?](http://programmers.stackexchange.com/a/181186)
* [REST vs JSON-RPC](http://stackoverflow.com/questions/15056878/rest-vs-json-rpc)
* [Membongkar mitos RPC dan REST](https://web.archive.org/web/20170608193645/http://etherealbits.com/2012/12/debunking-the-myths-of-rpc-rest/)
* [Apa kekurangan penggunaan REST](https://www.quora.com/What-are-the-drawbacks-of-using-RESTful-APIs)
* [Menghadapi wawancara system design](http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview)
* [Thrift](https://code.facebook.com/posts/1468950976659943/)
* [Mengapa menggunakan REST untuk penggunaan internal, bukan RPC](http://arstechnica.com/civis/viewtopic.php?t=1190508)

<a id="security"></a>

## Keamanan

Bagian ini bisa menggunakan beberapa pembaruan. Pertimbangkan untuk [berkontribusi](#contributing)!

Keamanan adalah topik yang luas. Kecuali Anda memiliki pengalaman yang cukup, latar belakang keamanan, atau sedang melamar posisi yang membutuhkan pengetahuan keamanan, Anda mungkin tidak perlu mengetahui lebih dari dasar-dasarnya:

* Enkripsi saat transit dan saat tersimpan.
* Sanitasi semua input pengguna atau parameter input apa pun yang terekspos ke pengguna untuk mencegah [XSS](https://en.wikipedia.org/wiki/Cross-site_scripting) dan [SQL injection](https://en.wikipedia.org/wiki/SQL_injection).
* Gunakan parameterized query untuk mencegah SQL injection.
* Gunakan prinsip [least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege).

<a id="sources-and-further-reading-12"></a>

### Sumber dan bacaan lanjutan

* [Checklist keamanan API](https://github.com/shieldfy/API-Security-Checklist)
* [Panduan keamanan untuk developer](https://github.com/FallibleInc/security-guide-for-developers)
* [Sepuluh besar OWASP](https://www.owasp.org/index.php/OWASP_Top_Ten_Cheat_Sheet)
<a id="appendix"></a>

## Lampiran

Anda terkadang akan diminta membuat perkiraan 'back-of-the-envelope'. Misalnya, Anda mungkin perlu menentukan berapa lama waktu yang dibutuhkan untuk menghasilkan 100 thumbnail gambar dari disk atau berapa banyak memori yang akan digunakan suatu struktur data. **Tabel pangkat dua** dan **Angka latency yang harus diketahui setiap programmer** adalah referensi yang berguna.

<a id="powers-of-two-table"></a>

### Tabel pangkat dua

```
Power           Exact Value         Approx Value        Bytes
---------------------------------------------------------------
7                             128
8                             256
10                           1024   1 thousand           1 KB
16                         65,536                       64 KB
20                      1,048,576   1 million            1 MB
30                  1,073,741,824   1 billion            1 GB
32                  4,294,967,296                        4 GB
40              1,099,511,627,776   1 trillion           1 TB
```

<a id="sources-and-further-reading-13"></a>

#### Sumber dan bacaan lanjutan

* [Pangkat dua](https://en.wikipedia.org/wiki/Power_of_two)

<a id="latency-numbers-every-programmer-should-know"></a>

### Angka latency yang harus diketahui setiap programmer

```
Latency Comparison Numbers
--------------------------
L1 cache reference                           0.5 ns
Branch mispredict                            5   ns
L2 cache reference                           7   ns                      14x L1 cache
Mutex lock/unlock                           25   ns
Main memory reference                      100   ns                      20x L2 cache, 200x L1 cache
Compress 1K bytes with Zippy            10,000   ns       10 us
Send 1 KB bytes over 1 Gbps network     10,000   ns       10 us
Read 4 KB randomly from SSD*           150,000   ns      150 us          ~1GB/sec SSD
Read 1 MB sequentially from memory     250,000   ns      250 us
Round trip within same datacenter      500,000   ns      500 us
Read 1 MB sequentially from SSD*     1,000,000   ns    1,000 us    1 ms  ~1GB/sec SSD, 4X memory
HDD seek                            10,000,000   ns   10,000 us   10 ms  20x datacenter roundtrip
Read 1 MB sequentially from 1 Gbps  10,000,000   ns   10,000 us   10 ms  40x memory, 10X SSD
Read 1 MB sequentially from HDD     30,000,000   ns   30,000 us   30 ms 120x memory, 30X SSD
Send packet CA->Netherlands->CA    150,000,000   ns  150,000 us  150 ms

Notes
-----
1 ns = 10^-9 seconds
1 us = 10^-6 seconds = 1,000 ns
1 ms = 10^-3 seconds = 1,000 us = 1,000,000 ns
```

Metrik berguna berdasarkan angka di atas:

* Membaca secara berurutan dari HDD pada 30 MB/s
* Membaca secara berurutan dari Ethernet 1 Gbps pada 100 MB/s
* Membaca secara berurutan dari SSD pada 1 GB/s
* Membaca secara berurutan dari main memory pada 4 GB/s
* 6-7 round trip seluruh dunia per detik
* 2.000 round trip per detik di dalam data center

<a id="latency-numbers-visualized"></a>

#### Angka latency dalam visualisasi

![Angka latency dalam visualisasi](assets/diagrams/sdp_id_5516da0a747f6b7b043c.png)

<span class="diagram-caption" data-diagram="latency-numbers">Keterangan: Visualisasi angka latency yang perlu diketahui programmer, dari L1 cache reference (0,5 ns) sampai packet roundtrip California-Belanda (150 ms). Tiap kolom memakai satuan yang berbeda (1 ns, 100 ns, 10 us, 1 ms), sehingga jumlah kotak sebanding dengan latency pada skala kolomnya. Angka dan satuan tidak diubah; label yang mengandung prosa diterjemahkan pada halaman Keterangan diagram.</span>

<a id="sources-and-further-reading-14"></a>

#### Sumber dan bacaan lanjutan

* [Angka latency yang harus diketahui setiap programmer - 1](https://gist.github.com/jboner/2841832)
* [Angka latency yang harus diketahui setiap programmer - 2](https://gist.github.com/hellerbarde/2843375)
* [Designs, lessons, and advice from building large distributed systems](http://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf)
* [Software Engineering Advice from Building Large-Scale Distributed Systems](https://static.googleusercontent.com/media/research.google.com/en//people/jeff/stanford-295-talk.pdf)

<a id="additional-system-design-interview-questions"></a>

### Pertanyaan wawancara system design tambahan

> Pertanyaan wawancara system design yang umum, dengan tautan ke resource tentang cara menyelesaikan masing-masing.

| Pertanyaan | Referensi |
|---|---|
| Rancang layanan file sync seperti Dropbox | [youtube.com](https://www.youtube.com/watch?v=PE4gwstWhmc) |
| Rancang search engine seperti Google | [queue.acm.org](http://queue.acm.org/detail.cfm?id=988407)<br/>[stackexchange.com](http://programmers.stackexchange.com/questions/38324/interview-question-how-would-you-implement-google-search)<br/>[ardendertat.com](http://www.ardendertat.com/2012/01/11/implementing-search-engines/)<br/>[stanford.edu](http://infolab.stanford.edu/~backrub/google.html) |
| Rancang web crawler yang scalable seperti Google | [quora.com](https://www.quora.com/How-can-I-build-a-web-crawler-from-scratch) |
| Rancang Google docs | [code.google.com](https://code.google.com/p/google-mobwrite/)<br/>[neil.fraser.name](https://neil.fraser.name/writing/sync/) |
| Rancang key-value store seperti Redis | [codecapsule.com](http://codecapsule.com/2012/11/07/ikvs-implementing-a-key-value-store-table-of-contents/)<br/>[allthingsdistributed.com](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) |
| Rancang sistem cache seperti Memcached | [slideshare.net](http://www.slideshare.net/oemebamo/introduction-to-memcached) |
| Rancang sistem rekomendasi seperti milik Amazon | [hulu.com](https://web.archive.org/web/20170406065247/http://tech.hulu.com/blog/2011/09/19/recommendation-system.html)<br/>[ijcai13.org](http://ijcai13.org/files/tutorial_slides/td3.pdf) |
| Rancang sistem tinyurl seperti Bitly | [n00tc0d3r.blogspot.com](http://n00tc0d3r.blogspot.com/) |
| Rancang aplikasi chat seperti WhatsApp | [highscalability.com](http://highscalability.com/blog/2014/2/26/the-whatsapp-architecture-facebook-bought-for-19-billion.html)
| Rancang sistem berbagi gambar seperti Instagram | [highscalability.com](http://highscalability.com/flickr-architecture)<br/>[highscalability.com](http://highscalability.com/blog/2011/12/6/instagram-architecture-14-million-users-terabytes-of-photos.html) |
| Rancang fungsi news feed Facebook | [quora.com](http://www.quora.com/What-are-best-practices-for-building-something-like-a-News-Feed)<br/>[quora.com](http://www.quora.com/Activity-Streams/What-are-the-scaling-issues-to-keep-in-mind-while-developing-a-social-network-feed)<br/>[slideshare.net](http://www.slideshare.net/danmckinley/etsy-activity-feeds-architecture) |
| Rancang fungsi timeline Facebook | [facebook.com](https://www.facebook.com/note.php?note_id=10150468255628920)<br/>[highscalability.com](http://highscalability.com/blog/2012/1/23/facebook-timeline-brought-to-you-by-the-power-of-denormaliza.html) |
| Rancang fungsi chat Facebook | [erlang-factory.com](http://www.erlang-factory.com/upload/presentations/31/EugeneLetuchy-ErlangatFacebook.pdf)<br/>[facebook.com](https://www.facebook.com/note.php?note_id=14218138919&id=9445547199&index=0) |
| Rancang fungsi graph search seperti milik Facebook | [facebook.com](https://www.facebook.com/notes/facebook-engineering/under-the-hood-building-out-the-infrastructure-for-graph-search/10151347573598920)<br/>[facebook.com](https://www.facebook.com/notes/facebook-engineering/under-the-hood-indexing-and-ranking-in-graph-search/10151361720763920)<br/>[facebook.com](https://www.facebook.com/notes/facebook-engineering/under-the-hood-the-natural-language-interface-of-graph-search/10151432733048920) |
| Rancang content delivery network seperti CloudFlare | [figshare.com](https://figshare.com/articles/Globally_distributed_content_delivery/6605972) |
| Rancang sistem trending topic seperti milik Twitter | [michael-noll.com](http://www.michael-noll.com/blog/2013/01/18/implementing-real-time-trending-topics-in-storm/)<br/>[snikolov .wordpress.com](http://snikolov.wordpress.com/2012/11/14/early-detection-of-twitter-trends/) |
| Rancang sistem pembangkitan ID acak | [blog.twitter.com](https://blog.twitter.com/2010/announcing-snowflake)<br/>[github.com](https://github.com/twitter/snowflake/) |
| Kembalikan k request teratas selama interval waktu tertentu | [cs.ucsb.edu](https://www.cs.ucsb.edu/sites/default/files/documents/2005-23.pdf)<br/>[wpi.edu](http://davis.wpi.edu/xmdv/docs/EDBT11-diyang.pdf) |
| Rancang sistem yang menyajikan data dari beberapa data center | [highscalability.com](http://highscalability.com/blog/2009/8/24/how-google-serves-data-from-multiple-datacenters.html) |
| Rancang game kartu multiplayer online | [indieflashblog.com](https://web.archive.org/web/20180929181117/http://www.indieflashblog.com/how-to-create-an-asynchronous-multiplayer-game.html)<br/>[buildnewgames.com](http://buildnewgames.com/real-time-multiplayer/) |
| Rancang sistem garbage collection | [stuffwithstuff.com](http://journal.stuffwithstuff.com/2013/12/08/babys-first-garbage-collector/)<br/>[washington.edu](http://courses.cs.washington.edu/courses/csep521/07wi/prj/rick.pdf) |
| Rancang API rate limiter | [https://stripe.com/blog/](https://stripe.com/blog/rate-limiters) |
| Rancang Stock Exchange (seperti NASDAQ atau Binance) | [Jane Street](https://youtu.be/b1e4t2k2KJY)<br/>[Golang Implementation](https://around25.com/blog/building-a-trading-engine-for-a-crypto-exchange/)<br/>[Go Implementation](http://bhomnick.net/building-a-simple-limit-order-in-go/) |
| Tambahkan pertanyaan system design | [Berkontribusi](#contributing) |

<a id="real-world-architectures"></a>

### Arsitektur dunia nyata

> Artikel tentang bagaimana sistem dunia nyata dirancang.

<p align="center">
  <img src="images/TcUo2fw.png" alt="Arsitektur dunia nyata">
  <br/>
  <i><a href=https://www.infoq.com/presentations/Twitter-Timeline-Scalability>Source: Twitter timelines at scale</a></i>
  <span class="diagram-caption" data-diagram="tcuo2fw">Keterangan: Arsitektur timeline Twitter: Write API meneruskan pekerjaan ke Ingester, Fanout, HTTP Push, Mobile Push, dan Hadoop. Ingester mengisi Search Index lewat Earlybird, Fanout mengisi Timeline Cache di Redis, HTTP Push dan Mobile Push mengirim notifikasi ke perangkat, sedangkan Batch Compute memproses data di Hadoop. Blender menyusun halaman pencarian untuk web dan Timeline Service menyusun timeline untuk web; Push Compute mengirim hasil ke perangkat mobile.</span>
</p>

**Jangan berfokus pada detail remeh untuk artikel berikut; sebaliknya:**

* Identifikasi prinsip bersama, teknologi umum, dan pola dalam artikel-artikel ini
* Pelajari masalah apa yang diselesaikan oleh setiap komponen, di mana pendekatan itu berhasil, dan di mana tidak
* Tinjau pelajaran yang didapat

|Jenis | Sistem | Referensi |
|---|---|---|
| Pemrosesan data | **MapReduce** - Pemrosesan data terdistribusi dari Google | [research.google.com](http://static.googleusercontent.com/media/research.google.com/zh-CN/us/archive/mapreduce-osdi04.pdf) |
| Pemrosesan data | **Spark** - Pemrosesan data terdistribusi dari Databricks | [slideshare.net](http://www.slideshare.net/AGrishchenko/apache-spark-architecture) |
| Pemrosesan data | **Storm** - Pemrosesan data terdistribusi dari Twitter | [slideshare.net](http://www.slideshare.net/previa/storm-16094009) |
| | | |
| Penyimpanan data | **Bigtable** - Database column-oriented terdistribusi dari Google | [harvard.edu](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf) |
| Penyimpanan data | **HBase** - Implementasi open source Bigtable | [slideshare.net](http://www.slideshare.net/alexbaranau/intro-to-hbase) |
| Penyimpanan data | **Cassandra** - Database column-oriented terdistribusi dari Facebook | [slideshare.net](http://www.slideshare.net/planetcassandra/cassandra-introduction-features-30103666)
| Penyimpanan data | **DynamoDB** - Database document-oriented dari Amazon | [harvard.edu](http://www.read.seas.harvard.edu/~kohler/class/cs239-w08/decandia07dynamo.pdf) |
| Penyimpanan data | **MongoDB** - Database document-oriented | [slideshare.net](http://www.slideshare.net/mdirolf/introduction-to-mongodb) |
| Penyimpanan data | **Spanner** - Database terdistribusi global dari Google | [research.google.com](http://research.google.com/archive/spanner-osdi2012.pdf) |
| Penyimpanan data | **Memcached** - Sistem caching memori terdistribusi | [slideshare.net](http://www.slideshare.net/oemebamo/introduction-to-memcached) |
| Penyimpanan data | **Redis** - Sistem caching memori terdistribusi dengan persistence dan value type | [slideshare.net](http://www.slideshare.net/dvirsky/introduction-to-redis) |
| | | |
| Sistem berkas | **Google File System (GFS)** - Sistem berkas terdistribusi | [research.google.com](http://static.googleusercontent.com/media/research.google.com/zh-CN/us/archive/gfs-sosp2003.pdf) |
| Sistem berkas | **Hadoop File System (HDFS)** - Implementasi open source GFS | [apache.org](http://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html) |
| | | |
| Lain-lain | **Chubby** - Layanan lock untuk sistem terdistribusi yang loosely-coupled dari Google | [research.google.com](http://static.googleusercontent.com/external_content/untrusted_dlcp/research.google.com/en/us/archive/chubby-osdi06.pdf) |
| Lain-lain | **Dapper** - Infrastruktur tracing sistem terdistribusi | [research.google.com](http://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36356.pdf)
| Lain-lain | **Kafka** - Message queue pub/sub dari LinkedIn | [slideshare.net](http://www.slideshare.net/mumrah/kafka-talk-tri-hug) |
| Lain-lain | **Zookeeper** - Infrastruktur dan layanan terpusat yang memungkinkan sinkronisasi | [slideshare.net](http://www.slideshare.net/sauravhaloi/introduction-to-apache-zookeeper) |
| | Tambahkan arsitektur | [Berkontribusi](#contributing) |

<a id="company-architectures"></a>

### Arsitektur perusahaan

| Perusahaan | Referensi |
|---|---|
| Amazon | [Arsitektur Amazon](http://highscalability.com/amazon-architecture) |
| Cinchcast | [Menghasilkan 1.500 jam audio setiap hari](http://highscalability.com/blog/2012/7/16/cinchcast-architecture-producing-1500-hours-of-audio-every-d.html) |
| DataSift | [Datamining realtime pada 120.000 tweet per detik](http://highscalability.com/blog/2011/11/29/datasift-architecture-realtime-datamining-at-120000-tweets-p.html) |
| Dropbox | [Bagaimana kami melakukan scaling pada Dropbox](https://www.youtube.com/watch?v=PE4gwstWhmc) |
| ESPN | [Beroperasi pada 100.000 duh nuh nuh per detik](http://highscalability.com/blog/2013/11/4/espns-architecture-at-scale-operating-at-100000-duh-nuh-nuhs.html) |
| Google | [Arsitektur Google](http://highscalability.com/google-architecture) |
| Instagram | [14 juta pengguna, terabyte foto](http://highscalability.com/blog/2011/12/6/instagram-architecture-14-million-users-terabytes-of-photos.html)<br/>[Apa yang menggerakkan Instagram](http://instagram-engineering.tumblr.com/post/13649370142/what-powers-instagram-hundreds-of-instances) |
| Justin.tv | [Arsitektur siaran video langsung Justin.Tv](http://highscalability.com/blog/2010/3/16/justintvs-live-video-broadcasting-architecture.html) |
| Facebook | [Scaling memcached di Facebook](https://cs.uwaterloo.ca/~brecht/courses/854-Emerging-2014/readings/key-value/fb-memcached-nsdi-2013.pdf)<br/>[TAO: Distributed data store Facebook untuk social graph](https://cs.uwaterloo.ca/~brecht/courses/854-Emerging-2014/readings/data-store/tao-facebook-distributed-datastore-atc-2013.pdf)<br/>[Penyimpanan foto Facebook](https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Beaver.pdf)<br/>[Bagaimana Facebook Live Streaming ke 800.000 Penonton Simultan](http://highscalability.com/blog/2016/6/27/how-facebook-live-streams-to-800000-simultaneous-viewers.html) |
| Flickr | [Arsitektur Flickr](http://highscalability.com/flickr-architecture) |
| Mailbox | [Dari 0 menjadi satu juta pengguna dalam 6 minggu](http://highscalability.com/blog/2013/6/18/scaling-mailbox-from-0-to-one-million-users-in-6-weeks-and-1.html) |
| Netflix | [Pandangan 360 Derajat atas Seluruh Stack Netflix](http://highscalability.com/blog/2015/11/9/a-360-degree-view-of-the-entire-netflix-stack.html)<br/>[Netflix: Apa yang Terjadi Saat Anda Menekan Play?](http://highscalability.com/blog/2017/12/11/netflix-what-happens-when-you-press-play.html) |
| Pinterest | [Dari 0 menjadi puluhan miliar page view per bulan](http://highscalability.com/blog/2013/4/15/scaling-pinterest-from-0-to-10s-of-billions-of-page-views-a.html)<br/>[18 juta pengunjung, pertumbuhan 10x, 12 karyawan](http://highscalability.com/blog/2012/5/21/pinterest-architecture-update-18-million-visitors-10x-growth.html) |
| Playfish | [50 juta pengguna bulanan dan terus bertumbuh](http://highscalability.com/blog/2010/9/21/playfishs-social-gaming-architecture-50-million-monthly-user.html) |
| PlentyOfFish | [Arsitektur PlentyOfFish](http://highscalability.com/plentyoffish-architecture) |
| Salesforce | [Bagaimana mereka menangani 1,3 miliar transaksi per hari](http://highscalability.com/blog/2013/9/23/salesforce-architecture-how-they-handle-13-billion-transacti.html) |
| Stack Overflow | [Arsitektur Stack Overflow](http://highscalability.com/blog/2009/8/5/stack-overflow-architecture.html) |
| TripAdvisor | [40 juta pengunjung, 200 juta dynamic page view, data 30TB](http://highscalability.com/blog/2011/6/27/tripadvisor-architecture-40m-visitors-200m-dynamic-page-view.html) |
| Tumblr | [15 miliar page view per bulan](http://highscalability.com/blog/2012/2/13/tumblr-architecture-15-billion-page-views-a-month-and-harder.html) |
| Twitter | [Membuat Twitter 10000 persen lebih cepat](http://highscalability.com/scaling-twitter-making-twitter-10000-percent-faster)<br/>[Menyimpan 250 juta tweet per hari menggunakan MySQL](http://highscalability.com/blog/2011/12/19/how-twitter-stores-250-million-tweets-a-day-using-mysql.html)<br/>[150 juta pengguna aktif, 300K QPS, firehose 22 MB/S](http://highscalability.com/blog/2013/7/8/the-architecture-twitter-uses-to-deal-with-150m-active-users.html)<br/>[Timeline dalam skala besar](https://www.infoq.com/presentations/Twitter-Timeline-Scalability)<br/>[Big data dan small data di Twitter](https://www.youtube.com/watch?v=5cKTP36HVgI)<br/>[Operasi di Twitter: scaling melampaui 100 juta pengguna](https://www.youtube.com/watch?v=z8LU0Cj6BOU)<br/>[Bagaimana Twitter Menangani 3.000 Gambar Per Detik](http://highscalability.com/blog/2016/4/20/how-twitter-handles-3000-images-per-second.html) |
| Uber | [Bagaimana Uber melakukan scaling pada platform market real-time mereka](http://highscalability.com/blog/2015/9/14/how-uber-scales-their-real-time-market-platform.html)<br/>[Pelajaran dari Scaling Uber menjadi 2000 Engineer, 1000 Service, dan 8000 Repositori Git](http://highscalability.com/blog/2016/10/12/lessons-learned-from-scaling-uber-to-2000-engineers-1000-ser.html) |
| WhatsApp | [Arsitektur WhatsApp yang dibeli Facebook seharga $19 miliar](http://highscalability.com/blog/2014/2/26/the-whatsapp-architecture-facebook-bought-for-19-billion.html) |
| YouTube | [Scalability YouTube](https://www.youtube.com/watch?v=w5WVu624fY8)<br/>[Arsitektur YouTube](http://highscalability.com/youtube-architecture) |

<a id="company-engineering-blogs"></a>

### Blog engineering perusahaan

> Arsitektur untuk perusahaan tempat Anda sedang wawancara.
>
> Pertanyaan yang Anda temui mungkin berasal dari domain yang sama.

* [Airbnb Engineering](http://nerds.airbnb.com/)
* [Atlassian Developers](https://developer.atlassian.com/blog/)
* [AWS Blog](https://aws.amazon.com/blogs/aws/)
* [Bitly Engineering Blog](http://word.bitly.com/)
* [Box Blogs](https://blog.box.com/blog/category/engineering)
* [Cloudera Developer Blog](http://blog.cloudera.com/)
* [Dropbox Tech Blog](https://tech.dropbox.com/)
* [Engineering at Quora](https://www.quora.com/q/quoraengineering)
* [Ebay Tech Blog](http://www.ebaytechblog.com/)
* [Evernote Tech Blog](https://blog.evernote.com/tech/)
* [Etsy Code as Craft](http://codeascraft.com/)
* [Facebook Engineering](https://www.facebook.com/Engineering)
* [Flickr Code](http://code.flickr.net/)
* [Foursquare Engineering Blog](http://engineering.foursquare.com/)
* [GitHub Engineering Blog](https://github.blog/category/engineering)
* [Google Research Blog](http://googleresearch.blogspot.com/)
* [Groupon Engineering Blog](https://engineering.groupon.com/)
* [Heroku Engineering Blog](https://engineering.heroku.com/)
* [Hubspot Engineering Blog](http://product.hubspot.com/blog/topic/engineering)
* [High Scalability](http://highscalability.com/)
* [Instagram Engineering](http://instagram-engineering.tumblr.com/)
* [Intel Software Blog](https://software.intel.com/en-us/blogs/)
* [Jane Street Tech Blog](https://blogs.janestreet.com/category/ocaml/)
* [LinkedIn Engineering](http://engineering.linkedin.com/blog)
* [Microsoft Engineering](https://engineering.microsoft.com/)
* [Microsoft Python Engineering](https://blogs.msdn.microsoft.com/pythonengineering/)
* [Netflix Tech Blog](http://techblog.netflix.com/)
* [Paypal Developer Blog](https://developer.paypal.com/community/blog/)
* [Pinterest Engineering Blog](https://medium.com/@Pinterest_Engineering)
* [Reddit Blog](http://www.redditblog.com/)
* [Salesforce Engineering Blog](https://developer.salesforce.com/blogs/engineering/)
* [Slack Engineering Blog](https://slack.engineering/)
* [Spotify Labs](https://labs.spotify.com/)
* [Stripe Engineering Blog](https://stripe.com/blog/engineering)
* [Twilio Engineering Blog](http://www.twilio.com/engineering)
* [Twitter Engineering](https://blog.twitter.com/engineering/)
* [Uber Engineering Blog](http://eng.uber.com/)
* [Yahoo Engineering Blog](http://yahooeng.tumblr.com/)
* [Yelp Engineering Blog](http://engineeringblog.yelp.com/)
* [Zynga Engineering Blog](https://www.zynga.com/blogs/engineering)

<a id="sources-and-further-reading-15"></a>

#### Sumber dan bacaan lanjutan

Ingin menambahkan blog? Untuk menghindari duplikasi pekerjaan, pertimbangkan menambahkan blog perusahaan Anda ke repo berikut:

* [kilimchoi/engineering-blogs](https://github.com/kilimchoi/engineering-blogs)
<a id="under-development"></a>

## Sedang dikembangkan

Tertarik menambahkan bagian atau membantu menyelesaikan bagian yang sedang dikerjakan? [Berkontribusi](#contributing)!

* Distributed computing dengan MapReduce
* Consistent hashing
* Scatter gather
* [Berkontribusi](#contributing)
<a id="credits"></a>

## Kredit

Kredit dan sumber disediakan di seluruh repo ini.

Terima kasih khusus kepada:

* [Hired in tech](http://www.hiredintech.com/system-design/the-system-design-process/)
* [Cracking the coding interview](https://www.amazon.com/dp/0984782850/)
* [High scalability](http://highscalability.com/)
* [checkcheckzz/system-design-interview](https://github.com/checkcheckzz/system-design-interview)
* [shashank88/system_design](https://github.com/shashank88/system_design)
* [mmcgrana/services-engineering](https://github.com/mmcgrana/services-engineering)
* [System design cheat sheet](https://gist.github.com/vasanthk/485d1c25737e8e72759f)
* [A distributed systems reading list](http://dancres.github.io/Pages/)
* [Cracking the system design interview](http://www.puncsky.com/blog/2016-02-13-crack-the-system-design-interview)
<a id="contact-info"></a>

## Informasi kontak

Jangan ragu menghubungi saya untuk membahas masalah, pertanyaan, atau komentar apa pun.

Informasi kontak saya dapat ditemukan di [halaman GitHub](https://github.com/donnemartin) saya.
<a id="license"></a>

## Lisensi

*Saya menyediakan kode dan resource di repositori ini kepada Anda di bawah lisensi open source. Karena ini repositori pribadi saya, lisensi yang Anda terima untuk kode dan resource saya berasal dari saya dan bukan dari pemberi kerja saya (Facebook).*

    Copyright 2017 Donne Martin

    Creative Commons Attribution 4.0 International License (CC BY 4.0)

    http://creativecommons.org/licenses/by/4.0/
