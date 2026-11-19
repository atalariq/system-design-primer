---
layout: reader
lang: id
title: "Keterangan diagram — System Design Primer Indonesia"
permalink: /id/diagram-labels/
---

# Keterangan diagram

Halaman ini menemani 50 gambar berbeda yang dipakai 59 kali di 9 dokumen terjemahan (57 URL unik, 45 di antaranya tertanam di kartu Anki). Gambar sumber tidak diubah, tidak diganti, dan tidak diringkas; keterangan di bawah menjelaskan isinya dalam bahasa Indonesia.

Label teknis seperti nama komponen, protokol, pola, dan produk dipertahankan dalam bahasa Inggris. Teks penjelas yang terbaca di dalam gambar diterjemahkan pada tabel "Teks asli" dan "Terjemahan". Keterangan ini disusun dengan bantuan AI dan telah diperiksa agent terpisah; belum ada review manusia.

Keterangan yang sama juga muncul tepat di bawah gambar pada dokumen terkait dan pada kartu Anki yang memuat gambar tersebut. Halaman ini adalah indeks lengkapnya, termasuk gambar yang hanya muncul di kartu.

## Daftar isi

* **README**
    * [Arsitektur akhir pada skala besar](#diagram-jj3a5n8)
    * [Deck Anki System Design dan System Design Exercises](#diagram-zdcakb3)
    * [Deck coding Interactive Coding Challenges](#diagram-b4ytaen)
    * [Arsitektur timeline dan pencarian Twitter](#diagram-jrubaf7)
    * [Panduan belajar](#diagram-ofvllex)
    * [Arsitektur akhir Pastebin](#diagram-4edxg0t)
    * [Desain web crawler](#diagram-bwxptqa)
    * [Desain akhir Mint.com](#diagram-v5q57vu)
    * [Desain struktur data jejaring sosial](#diagram-cdcv5g7)
    * [Desain key-value store untuk search engine](#diagram-4j99mhe)
    * [Desain peringkat penjualan Amazon](#diagram-mzexp06)
    * [Teorema CAP](#diagram-bglmi2u)
    * [Alur resolusi nama DNS](#diagram-ioylj4i)
    * [Content delivery network](#diagram-h9taugi)
    * [Load balancer dan worker pool](#diagram-h81n9ik)
    * [Reverse proxy](#diagram-n41azff)
    * [Application layer](#diagram-yb5sywm)
    * [Replikasi dengan cache di depan read replica](#diagram-xkm5cxz)
    * [Master-slave replication](#diagram-c9iogtn)
    * [Master-master replication](#diagram-krahlgg)
    * [Federation](#diagram-u3qv33e)
    * [Sharding](#diagram-wu8x5id)
    * [Wide column store](#diagram-n16iogk)
    * [Graph database](#diagram-fncl65g)
    * [SQL atau NoSQL: dua model data](#diagram-wxgqg5f)
    * [Cache di depan worker pool](#diagram-q6z24la)
    * [Cache-aside](#diagram-onjorqk)
    * [Write-through](#diagram-0vbc0hn)
    * [Write-behind (write-back)](#diagram-rgsrvjg)
    * [Refresh-ahead](#diagram-kxtjqge)
    * [Alur asynchronism dengan message queue](#diagram-54gyssx)
    * [Model tujuh lapisan OSI](#diagram-5keocqs)
    * [Transmission control protocol (TCP)](#diagram-jdasdvg)
    * [User datagram protocol (UDP)](#diagram-yzdrjta)
    * [Remote procedure call (RPC)](#diagram-if4mkb5)
    * [Angka latency dalam visualisasi](#diagram-latency-numbers)
    * [Arsitektur dunia nyata](#diagram-tcuo2fw)
* **Rancang Mint.com**
    * [Desain tingkat tinggi Mint.com](#diagram-mint-step2)
* **Rancang Pastebin.com**
    * [Desain tingkat tinggi Pastebin](#diagram-pastebin-step2)
* **Rancang key-value store**
    * [Desain tingkat tinggi key-value store](#diagram-query-cache-step2)
* **Rancang peringkat penjualan**
    * [Desain tingkat tinggi peringkat penjualan](#diagram-sales-rank-step2)
* **Scaling ke jutaan pengguna di AWS**
    * [Desain awal sistem yang melakukan scaling](#diagram-scaling-aws-step2)
    * [Scaling tahap satu: pisahkan database dan object store](#diagram-scaling-aws-stage1)
    * [Scaling tahap dua: load balancer, CDN, dan replikasi](#diagram-scaling-aws-stage2)
    * [Scaling tahap tiga: cache dan read replica](#diagram-scaling-aws-stage3)
    * [Scaling tahap empat: autoscaling](#diagram-scaling-aws-stage4)
* **Rancang struktur data jejaring sosial**
    * [Desain tingkat tinggi struktur data jejaring sosial](#diagram-social-graph-step2)
* **Rancang timeline dan pencarian Twitter**
    * [Desain tingkat tinggi Twitter](#diagram-twitter-step2)
* **Rancang web crawler**
    * [Desain tingkat tinggi web crawler](#diagram-web-crawler-step2)
* **Kartu Anki saja**
    * [Reverse proxy (ilustrasi kartu Anki)](#diagram-p7xhs4z)

## README

### Arsitektur akhir pada skala besar

<a id="diagram-jj3a5n8"></a>

![Arsitektur akhir pada skala besar](../../images/jj3A5N8.png)

Keterangan: Arsitektur akhir latihan scaling: Client memakai DNS dan dilayani CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Jalur tulis memakai Write API dan Write API Async dengan bantuan Queue serta Worker Service; jalur baca memakai Read API dan Memory Cache. Penyimpanan mencakup NoSQL, SQL Write Master-Slave, SQL Read Replicas, dan Object Store. Dua shard Customers A-M SQL serta Customers N-Z SQL menunjukkan Sharding, sedangkan Customers SQL dan Products SQL menunjukkan Federation.

* Berkas gambar: images/jj3A5N8.png
* SHA-256: 963c16b9d49f788d04bbe0ed2d74de50e438a47426e37fe9393a416121970686
* Ukuran: 1234 x 1666 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_963c16b9d49f788d04bb.png, images/jj3A5N8.png
* Media Anki: _sdp_id_963c16b9d49f788d04bb.png
* Muncul di: [The System Design Primer](../../README-id.html); [Rancang sistem yang dapat menangani jutaan pengguna di AWS](../../README-id.html#design-a-system-that-scales-to-millions-of-users-on-aws); [Users+++++](../../solutions/system_design/scaling_aws/README-id.html)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Worker Service, Queue, Write API Async, Write API, Read API, Memory Cache, NoSQL, SQL Write Master-Slave, SQL Read Replicas, Object Store, Customers A-M SQL, Customers N-Z SQL, Customers SQL, Products SQL, Sharding, Federation

### Deck Anki System Design dan System Design Exercises

<a id="diagram-zdcakb3"></a>

![Deck Anki System Design dan System Design Exercises](../../images/zdCAkB3.png)

Keterangan: Dua tangkapan layar aplikasi Anki yang menampilkan kartu dari deck System Design dan System Design Exercises. Teks antarmuka dan isi kartu tetap dalam bahasa Inggris karena gambar sumber tidak diubah; teks penjelas pada kedua kartu diterjemahkan pada halaman Keterangan diagram.

* Berkas gambar: images/zdCAkB3.png
* SHA-256: 4f33f4578d9f4b7dbe874ea17790fa8911b108c5f70e2f20fa429c6728465762
* Ukuran: 2880 x 2560 piksel
* Rujukan berkas: images/zdCAkB3.png
* Media Anki: tidak ada; gambar ini tidak muncul di kartu
* Muncul di: [Anki flashcards](../../README-id.html)

**Label teknis yang dipertahankan:** System Design, System Design Exercises, User datagram protocol (UDP), Step 2: Create a high level design, UDP, connectionless, DHCP, TCP, VoIP, AGAIN, HARD, GOOD, EASY, Client, Web Server, Search API, User Graph Service, Lookup Service, Person Server

| Teks asli | Terjemahan |
| --- | --- |
| Not all data is present. Do not resend. | Tidak semua data tersedia. Jangan kirim ulang. |
| Source: How to make a multiplayer game | Sumber: How to make a multiplayer game |
| UDP is connectionless. Datagrams (analogous to packets) are guaranteed only at the datagram level. | UDP bersifat connectionless. Datagram, yang serupa dengan paket, hanya dijamin pada tingkat datagram. |
| Datagrams might reach their destination out of order or not at all. UDP does not support congestion control. | Datagram dapat tiba tidak berurutan atau tidak tiba sama sekali. UDP tidak mendukung congestion control. |
| Without the guarantees that TCP support, UDP is generally more efficient. | Tanpa jaminan yang dimiliki TCP, UDP umumnya lebih efisien. |
| UDP can broadcast, sending datagrams to all devices on the subnet. | UDP dapat melakukan broadcast, yaitu mengirim datagram ke semua perangkat di subnet. |
| This is useful with DHCP because the client has not yet received an IP address, thus preventing a way for TCP to stream without the IP address. | Ini berguna pada DHCP karena client belum menerima alamat IP, sehingga TCP tidak dapat mengalirkan data tanpa alamat tersebut. |
| UDP is less reliable but works well in real time use cases such as VoIP, video chat, streaming, and realtime gaming. | UDP kurang andal tetapi cocok untuk penggunaan real time seperti VoIP, video chat, streaming, dan game real time. |
| Outline a high level design with all important components. | Uraikan desain tingkat tinggi dengan semua komponen penting. |

### Deck coding Interactive Coding Challenges

<a id="diagram-b4ytaen"></a>

![Deck coding Interactive Coding Challenges](../../images/b4YtAEN.png)

Keterangan: Dua tangkapan layar aplikasi Anki untuk deck Coding: satu kartu berisi algoritma extract_min pada heap, satu kartu berisi kode Python untuk Node dan LinkedList. Kode dan nama fungsi dipertahankan; teks penjelas pada kartu kiri diterjemahkan pada halaman Keterangan diagram.

* Berkas gambar: images/b4YtAEN.png
* SHA-256: 823f173ce3a3312a71cf1007febb9df318872529b6ad8a9450a274acb7aea66f
* Ukuran: 2926 x 2560 piksel
* Rujukan berkas: images/b4YtAEN.png
* Media Anki: tidak ada; gambar ini tidak muncul di kartu
* Muncul di: [Sumber belajar coding: Interactive Coding Challenges](../../README-id.html#coding-resource-interactive-coding-challenges)

**Label teknis yang dipertahankan:** Coding, Algorithm, extract_min, Node, LinkedList, Python, AGAIN, HARD, GOOD, EASY

| Teks asli | Terjemahan |
| --- | --- |
| A heap is a complete binary tree where each node is smaller than its children. | Heap adalah complete binary tree yang setiap node-nya lebih kecil daripada anak-anaknya. |
| Save the root as the value to be returned: 5 | Simpan root sebagai nilai yang akan dikembalikan: 5 |
| Move the right most element to the root: 25 | Pindahkan elemen paling kanan ke root: 25 |
| Bubble down 25: Swap 25 and 15 (the smaller child) | Turunkan 25: tukar 25 dan 15 (anak yang lebih kecil) |

### Arsitektur timeline dan pencarian Twitter

<a id="diagram-jrubaf7"></a>

![Arsitektur timeline dan pencarian Twitter](../../images/jrUBAF7.png)

Keterangan: Desain akhir Twitter: Client memakai DNS dan CDN untuk konten statis; permintaan dinamis masuk lewat Load Balancer ke Web Server. Web Server memanggil Read API, Write API, dan Search API. Read API memakai Timeline Service, yang mengambil data dari Tweet Info Service dan User Info Service; Write API memakai Fan Out Service, yang memakai User Graph Service; Search API memakai Search Service. Fan Out Service mengisi Notification Service dan Memory Cache, sedangkan Timeline Service juga membaca Memory Cache. Data tersimpan di SQL Read Replicas, SQL Write Master-Slave, dan Object Store.

* Berkas gambar: images/jrUBAF7.png
* SHA-256: c3a14a67452816f4eebb9f506324b3977810887900948a37558d8dac047db287
* Ukuran: 1348 x 1390 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_c3a14a67452816f4eebb.png, images/jrUBAF7.png
* Media Anki: _sdp_id_c3a14a67452816f4eebb.png
* Muncul di: [Indeks topik system design](../../README-id.html#index-of-system-design-topics); [Rancang timeline dan pencarian Twitter (atau feed dan pencarian Facebook)](../../README-id.html#design-the-twitter-timeline-and-search-or-facebook-feed-and-search); [Langkah 4: Lakukan scaling pada desain](../../solutions/system_design/twitter/README-id.html#step-4-scale-the-design)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Read API, Write API, Search API, Tweet Info Service, Timeline Service, Fan Out Service, User Graph Service, User Info Service, Search Service, Notification Service, Memory Cache, SQL Read Replicas, SQL Write Master-Slave, Object Store

### Panduan belajar

<a id="diagram-ofvllex"></a>

![Panduan belajar](../../images/OfVllex.png)

Keterangan: Peta belajar System Design Topics: Short, Medium, dan Long mengarah ke topik Load Balancer. Kotak Review di kanan memuat How To Approach A System Design Interview Question, Real-World Architectures, dan Company Engineering Blogs. Dari Load Balancer, tiga cabang menuju kumpulan soal System Design, kumpulan soal Object-Oriented, dan Additional System Design Interview Questions.

* Berkas gambar: images/OfVllex.png
* SHA-256: 5ab30ea6f0265eafbcc16b5863d65ad79792328c61682fcc9f3ad10bcc51ef9b
* Ukuran: 1128 x 906 piksel
* Rujukan berkas: images/OfVllex.png
* Media Anki: tidak ada; gambar ini tidak muncul di kartu
* Muncul di: [Panduan belajar](../../README-id.html#study-guide)

**Label teknis yang dipertahankan:** System Design Topics, Short, Medium, Long, Load Balancer, How To Approach A System Design Interview Question, Real-World Architectures, Company Engineering Blogs, System Design Interview Questions & Solutions, Object-Oriented Interview Questions & Solutions, Additional System Design Interview Questions

| Teks asli | Terjemahan |
| --- | --- |
| Review | Ulasan |
| Timeline | Lini masa |
| Work Through Most | Kerjakan sebagian besar |
| Work Through Many | Kerjakan banyak |
| Work Through Some | Kerjakan sebagian |
| Aim For Breadth | Targetkan keluasan |
| Aim For Breadth + Some Depth | Targetkan keluasan + sedikit kedalaman |
| Aim For Breadth + More Depth | Targetkan keluasan + lebih banyak kedalaman |

### Arsitektur akhir Pastebin

<a id="diagram-4edxg0t"></a>

![Arsitektur akhir Pastebin](../../images/4edXG0T.png)

Keterangan: Alur desain akhir Pastebin: Client diarahkan oleh DNS dan dilayani CDN, lalu Load Balancer meneruskan permintaan ke Web Server. Web Server melayani Write API dan Read API; Analytics mengolah log secara batch. Read API memakai Memory Cache, sedangkan data permanen tersebar ke SQL Write Master-Slave, SQL Read Replicas, SQL Analytics, dan Object Store.

* Berkas gambar: images/4edXG0T.png
* SHA-256: a978d3792ad7088935f8fff137cc38392ee6f547b5e7c06f0bc4e99e0cd6fcc0
* Ukuran: 936 x 1360 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_a978d3792ad7088935f8.png, images/4edXG0T.png
* Media Anki: _sdp_id_a978d3792ad7088935f8.png
* Muncul di: [Rancang Pastebin.com (atau Bit.ly)](../../README-id.html#design-pastebincom-or-bitly); [Langkah 4: Lakukan scaling pada desain](../../solutions/system_design/pastebin/README-id.html#step-4-scale-the-design)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Write API, Read API, Analytics, Memory Cache, SQL Write Master-Slave, SQL Read Replicas, SQL Analytics, Object Store

### Desain web crawler

<a id="diagram-bwxptqa"></a>

![Desain web crawler](../../images/bWxPtQA.png)

Keterangan: Desain akhir web crawler: Web Server memanggil Query API, yang membaca hasil dari Reverse Index Service dan Document Service dengan bantuan Memory Cache. Crawler Service menyimpan halaman ke NoSQL, lalu menaruh tugas ke Queue untuk Reverse Index Service dan Queue untuk Document Service. Garis putus-putus menandai alur pencarian pengguna, sedangkan garis penuh menandai alur data crawler.

* Berkas gambar: images/bWxPtQA.png
* SHA-256: e7cf3121a4e1da52df5d78cca8ef75a0f6d95d23fef8b3bc9faf90b6d8886c4a
* Ukuran: 1078 x 1304 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_e7cf3121a4e1da52df5d.png, images/bWxPtQA.png
* Media Anki: _sdp_id_e7cf3121a4e1da52df5d.png
* Muncul di: [Rancang web crawler](../../README-id.html#design-a-web-crawler); [Langkah 4: Lakukan scaling pada desain](../../solutions/system_design/web_crawler/README-id.html#step-4-scale-the-design)

**Label teknis yang dipertahankan:** Client, DNS, Load Balancer, Web Server, Query API, Reverse Index Service, Document Service, Queue, Crawler Service, Memory Cache, NoSQL

| Teks asli | Terjemahan |
| --- | --- |
| User search data flow | Alur pencarian pengguna |
| Crawler data flow | Alur data crawler |

### Desain akhir Mint.com

<a id="diagram-v5q57vu"></a>

![Desain akhir Mint.com](../../images/V5q57vU.png)

Keterangan: Desain akhir Mint.com: Web Server memanggil Accounts API dan Read API. Accounts API menaruh job ke Queue yang diambil Transaction Extraction Service; layanan itu memakai Category Service dan Budget Service, sedangkan Budget Service memakai Notification Service untuk memberi tahu pengguna. Data tersimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store, dengan Memory Cache di jalur baca.

* Berkas gambar: images/V5q57vU.png
* SHA-256: a17f30f093921f143d53115fdce50ecf18c6c7888ed7614b110b0b8536521ed3
* Ukuran: 1308 x 1332 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_a17f30f093921f143d53.png, images/V5q57vU.png
* Media Anki: _sdp_id_a17f30f093921f143d53.png
* Muncul di: [Rancang Mint.com](../../README-id.html#design-mintcom); [Langkah 4: Lakukan scaling pada desain](../../solutions/system_design/mint/README-id.html#step-4-scale-the-design)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Category Service, Budget Service, Notification Service, Transaction Extraction Service, Queue, Accounts API, Read API, Memory Cache, SQL Write Master-Slave, SQL Read Replicas, Object Store

### Desain struktur data jejaring sosial

<a id="diagram-cdcv5g7"></a>

![Desain struktur data jejaring sosial](../../images/cdCv5g7.png)

Keterangan: Query API menerima permintaan dari Web Server dan memanggil User Graph Service. Layanan graf itu memakai Lookup Service untuk menemukan orang, Person Server untuk mengambil data orang, dan Memory Cache untuk mempercepat pembacaan hubungan.

* Berkas gambar: images/cdCv5g7.png
* SHA-256: 3ddaad49d0e6f990a85005d48d1bac2f7f3a0b669398fe6730f2831310def2eb
* Ukuran: 774 x 1042 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_3ddaad49d0e6f990a850.png, images/cdCv5g7.png
* Media Anki: _sdp_id_3ddaad49d0e6f990a850.png
* Muncul di: [Rancang struktur data untuk jejaring sosial](../../README-id.html#design-the-data-structures-for-a-social-network); [Langkah 4: Lakukan scaling pada desain](../../solutions/system_design/social_graph/README-id.html#step-4-scale-the-design)

**Label teknis yang dipertahankan:** Client, DNS, Load Balancer, Web Server, Query API, User Graph Service, Lookup Service, Person Server, Memory Cache

### Desain key-value store untuk search engine

<a id="diagram-4j99mhe"></a>

![Desain key-value store untuk search engine](../../images/4j99mhe.png)

Keterangan: Client melakukan lookup DNS, lalu permintaan masuk lewat Load Balancer dan Web Server ke Query API. Query API memakai Memory Cache dan meneruskan pencarian ke Reverse Index Service serta Document Service. Reverse Index Service mengembalikan daftar dokumen yang cocok, lalu Document Service menyusun isi dokumen itu.

* Berkas gambar: images/4j99mhe.png
* SHA-256: 0add63466555e5b378d54b0a223b010dd35930a0b536b93ceb73dee80cb334e0
* Ukuran: 542 x 1096 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_0add63466555e5b378d5.png, images/4j99mhe.png
* Media Anki: _sdp_id_0add63466555e5b378d5.png
* Muncul di: [Rancang key-value store untuk search engine](../../README-id.html#design-a-key-value-store-for-a-search-engine); [Langkah 4: Lakukan scaling pada desain](../../solutions/system_design/query_cache/README-id.html#step-4-scale-the-design)

**Label teknis yang dipertahankan:** Client, DNS, Load Balancer, Web Server, Query API, Reverse Index Service, Document Service, Memory Cache

### Desain peringkat penjualan Amazon

<a id="diagram-mzexp06"></a>

![Desain peringkat penjualan Amazon](../../images/MzExP06.png)

Keterangan: Desain akhir fitur peringkat penjualan: Web Server melayani Sales API dan Read API, dengan Sales Rank Service menghitung peringkat. Memory Cache mempercepat pembacaan, sedangkan data disimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store.

* Berkas gambar: images/MzExP06.png
* SHA-256: b8db8707b6e52e4b89aeb118c3dd3f8c2634d4be3bc0bc60a3d58e8b69146428
* Ukuran: 924 x 1376 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_b8db8707b6e52e4b89ae.png, images/MzExP06.png
* Media Anki: _sdp_id_b8db8707b6e52e4b89ae.png
* Muncul di: [Rancang fitur peringkat penjualan berdasarkan kategori milik Amazon](../../README-id.html#design-amazons-sales-ranking-by-category-feature); [Langkah 4: Lakukan scaling pada desain](../../solutions/system_design/sales_rank/README-id.html#step-4-scale-the-design)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Sales API, Read API, Sales Rank Service, Memory Cache, SQL Write Master-Slave, SQL Read Replicas, Object Store

### Teorema CAP

<a id="diagram-bglmi2u"></a>

![Teorema CAP](../../images/bgLMI2u.png)

Keterangan: Teorema CAP menyatakan bahwa sistem terdistribusi hanya dapat memenuhi dua dari tiga jaminan: Consistency, Availability, dan Partition Tolerance. Sketsa menunjukkan dua node N1 dan N2: pada Consistency keduanya memegang nilai x yang sama, pada Availability keduanya menjawab permintaan, dan pada Partition Tolerance hubungan antar-node terputus; dalam definisi CAP, sistem harus tetap beroperasi saat itu terjadi.

* Berkas gambar: images/bgLMI2u.png
* SHA-256: 6e2f3dbae2f0a3ccef4c10ac61de24337cefa111a7f7ca481e0b4aaf75e39bfa
* Ukuran: 500 x 303 piksel
* Rujukan berkas: images/bgLMI2u.png
* Media Anki: _sdp_id_6e2f3dbae2f0a3ccef4c.png
* Muncul di: [CAP theorem](../../README-id.html)

**Label teknis yang dipertahankan:** Consistency, Availability, Partition Tolerance, N1, N2, x

### Alur resolusi nama DNS

<a id="diagram-ioylj4i"></a>

![Alur resolusi nama DNS](../../images/IOyLj4i.jpg)

Keterangan: Client meminta alamat untuk www.google.com. ISP DNS Server belum menyimpan jawabannya, lalu bertanya ke ROOT DNS SERVER. Jawaban 173.194.115.96 dikembalikan, disimpan di cache ISP DNS Server, dan diteruskan ke client. Percakapan pada gambar diterjemahkan pada halaman Keterangan diagram.

* Berkas gambar: images/IOyLj4i.jpg
* SHA-256: 4376ed66c93b2261534f41394b0c51bab8a5287fd036160e011368df79b613a6
* Ukuran: 638 x 449 piksel
* Rujukan berkas: images/IOyLj4i.jpg
* Media Anki: _sdp_id_4376ed66c93b2261534f.jpg
* Muncul di: [Domain name system](../../README-id.html)

**Label teknis yang dipertahankan:** DNS, ROOT DNS SERVER, ISP DNS SERVER, www.google.com, 173.194.115.96

| Teks asli | Terjemahan |
| --- | --- |
| How Does DNS Work? | Bagaimana DNS bekerja? |
| I need directions to www.google.com | Saya butuh petunjuk arah ke www.google.com |
| That domain is not in my server. I will ask another DNS Server | Domain itu tidak ada di server saya. Saya akan bertanya ke DNS Server lain |
| That's in my cache, it maps to: 173.194.115.96 | Itu ada di cache saya, dipetakan ke: 173.194.115.96 |
| Great, I put that in my cache in case I get another request | Bagus, saya simpan di cache kalau ada permintaan lain |
| Great, now I know how to get to www.google.com | Bagus, sekarang saya tahu cara mencapai www.google.com |

### Content delivery network

<a id="diagram-h9taugi"></a>

![Content delivery network](../../images/h9TAuGI.jpg)

Keterangan: Content delivery network: server asal di tengah mengirimkan konten ke edge server yang tersebar di banyak wilayah. Setiap edge server melayani client di sekitarnya, sehingga permintaan konten tidak selalu harus menempuh perjalanan jauh ke server asal.

* Berkas gambar: images/h9TAuGI.jpg
* SHA-256: cdfefab29aa6779051209ac1cb1696b6b2ce5634fd9f09e7f76a5cac34c0cd20
* Ukuran: 1000 x 555 piksel
* Rujukan berkas: images/h9TAuGI.jpg
* Media Anki: _sdp_id_cdfefab29aa677905120.jpg
* Muncul di: [Content delivery network](../../README-id.html)

### Load balancer dan worker pool

<a id="diagram-h81n9ik"></a>

![Load balancer dan worker pool](../../images/h81n9iK.png)

Keterangan: Dispatcher menerima request dari Client, memilih satu Worker di Worker Pool, menunggu jawabannya, lalu meneruskan jawaban itu ke Client. Pemilihan worker dapat memakai Random, Round robin, Least busy, Sticky session atau cookies, maupun berdasarkan parameter request.

* Berkas gambar: images/h81n9iK.png
* SHA-256: 6d9d7104fcf2f1a673133040203d84f9a4bf81295d2f46964262b20bf5a6fe8e
* Ukuran: 1019 x 681 piksel
* Rujukan berkas: images/h81n9iK.png
* Media Anki: _sdp_id_6d9d7104fcf2f1a67313.png
* Muncul di: [Load balancer](../../README-id.html)

**Label teknis yang dipertahankan:** Client, Dispatcher, Worker Pool, Worker, Random, Round robin, Least busy, Sticky session, cookies, request parameters

| Teks asli | Terjemahan |
| --- | --- |
| Pick a worker to forward request | Pilih worker untuk meneruskan request |
| Wait for its response | Tunggu jawabannya |
| Forward the response to client | Teruskan jawaban ke client |

### Reverse proxy

<a id="diagram-n41azff"></a>

![Reverse proxy](../../images/n41Azff.png)

Keterangan: Permintaan dari Internet masuk ke Proxy yang mewakili example.com, lalu diteruskan ke Web server di dalam internal network. Dari luar hanya Proxy yang terlihat; Web server berada di internal network.

* Berkas gambar: images/n41Azff.png
* SHA-256: ad98e630b154f666cbf52d731e230bfa1c9d4f7450b8e572a9eb164466272523
* Ukuran: 421 x 161 piksel
* Rujukan berkas: images/n41Azff.png
* Media Anki: tidak ada; gambar ini tidak muncul di kartu
* Muncul di: [Reverse proxy (web server)](../../README-id.html)

**Label teknis yang dipertahankan:** Internet, Proxy, Web server, example.com, Internal network

### Application layer

<a id="diagram-yb5sywm"></a>

![Application layer](../../images/yB5SYwm.png)

Keterangan: Request melewati Load Balancer yang membaginya ke beberapa Web Server. Setiap Web Server memanggil Platform Server, lalu Platform Server membaca atau menulis ke salah satu Database. Lapisan aplikasi dan platform dipisahkan agar tiap bagian dapat diskalakan sendiri.

* Berkas gambar: images/yB5SYwm.png
* SHA-256: 7ad1157d587eeb590e7a7935df3d29d5ac34b28ccc6e1f344b8b359c0abb7515
* Ukuran: 1000 x 300 piksel
* Rujukan berkas: images/yB5SYwm.png
* Media Anki: _sdp_id_7ad1157d587eeb590e7a.png
* Muncul di: [Application layer](../../README-id.html)

**Label teknis yang dipertahankan:** Request, Load Balancer, Web Server, Platform Server, Database

### Replikasi dengan cache di depan read replica

<a id="diagram-xkm5cxz"></a>

![Replikasi dengan cache di depan read replica](../../images/Xkm5CXz.png)

Keterangan: Beberapa Web Instance menulis ke Write Master dan membaca dari dua Read Replica. Panah hijau dari setiap Web Instance menuju CACHE menunjukkan akses cache. Replikasi dari master ke replica dijelaskan pada bagian teks, bukan digambarkan sebagai panah di sini.

* Berkas gambar: images/Xkm5CXz.png
* SHA-256: f40c78739f67aa3b4c8d22443a5f80a88f3c110d5c811da293c3c458173b4fdb
* Ukuran: 2184 x 1276 piksel
* Rujukan berkas: images/Xkm5CXz.png
* Media Anki: _sdp_id_f40c78739f67aa3b4c8d.png
* Muncul di: [Database](../../README-id.html)

**Label teknis yang dipertahankan:** Web Instance, CACHE, Read Replica, Write Master, M, R

### Master-slave replication

<a id="diagram-c9iogtn"></a>

![Master-slave replication](../../images/C9ioGtn.png)

Keterangan: Satu Client mengirim Reads/Writes ke Master, lalu Master mereplikasi perubahan ke dua Slave. Client lain hanya mengirim Reads ke Slave. Dengan pola ini penulisan tetap terpusat di master, sedangkan pembacaan dibagi ke beberapa slave.

* Berkas gambar: images/C9ioGtn.png
* SHA-256: e2fab6ed9801ad600df87083e668f2f67817bd5fddb465234875f8c2ac82f538
* Ukuran: 1246 x 839 piksel
* Rujukan berkas: images/C9ioGtn.png
* Media Anki: _sdp_id_e2fab6ed9801ad600df8.png
* Muncul di: [Master-slave replication](../../README-id.html)

**Label teknis yang dipertahankan:** Client, Master, Slave, Replication, Reads/Writes, Reads

### Master-master replication

<a id="diagram-krahlgg"></a>

![Master-master replication](../../images/krAHLGg.png)

Keterangan: Masing-masing Client membaca dan menulis ke salah satu Master. Kedua Master mereplikasi perubahan satu sama lain, sehingga keduanya menerima operasi tulis dan harus menyelesaikan konflik bila terjadi.

* Berkas gambar: images/krAHLGg.png
* SHA-256: 58667ada7347b168cdec7b0f1a384dcd9a3dc31b4640f5d4e8ae1604eb6010f3
* Ukuran: 1028 x 610 piksel
* Rujukan berkas: images/krAHLGg.png
* Media Anki: _sdp_id_58667ada7347b168cdec.png
* Muncul di: [Master-master replication](../../README-id.html)

**Label teknis yang dipertahankan:** Client, Master, Replication, Reads/Writes

### Federation

<a id="diagram-u3qv33e"></a>

![Federation](../../images/U3qV33e.png)

Keterangan: Federation memecah data menurut fungsi ke database terpisah: Forums DB, Users DB, dan Products DB. Masing-masing memiliki master (M), slave (S), dan read replica (R) sendiri, sehingga tiap kelompok dapat diskala dan dikelola secara terpisah.

* Berkas gambar: images/U3qV33e.png
* SHA-256: 19b6a7aa257fcffb784601ec0e7b6c2f7b3c5219f42af2ee4e86e80914ee4e26
* Ukuran: 594 x 768 piksel
* Rujukan berkas: images/U3qV33e.png
* Media Anki: _sdp_id_19b6a7aa257fcffb7846.png
* Muncul di: [Federation](../../README-id.html)

**Label teknis yang dipertahankan:** Forums DB, Users DB, Products DB, M, S, R

### Sharding

<a id="diagram-wu8x5id"></a>

![Sharding](../../images/wU8x5Id.png)

Keterangan: Application mengirim User[Adam] ke Load balancer, yang mengarahkan data ke shard berdasarkan rentang kunci: User [A-C], User [D-F], User [G-I], dan User [X-Y]. Setiap shard menyimpan sebagian baris, sehingga satu tabel tidak harus ditangani oleh satu server.

* Berkas gambar: images/wU8x5Id.png
* SHA-256: a16bc2d5f5fdcc72b887e8d48e1915abfcbd53c2ad2c48d34f6db3012185cd9d
* Ukuran: 642 x 728 piksel
* Rujukan berkas: images/wU8x5Id.png
* Media Anki: _sdp_id_a16bc2d5f5fdcc72b887.png
* Muncul di: [Sharding](../../README-id.html)

**Label teknis yang dipertahankan:** Application, Load balancer, User[Adam], User [A-C], User [D-F], User [G-I], User [X-Y]

### Wide column store

<a id="diagram-n16iogk"></a>

![Wide column store](../../images/n16iOGk.png)

Keterangan: Contoh struktur wide column store: super column family companies membungkus dua column family, address dan website. Satu row key menampung keduanya, dan setiap column family berisi kolom seperti city, state, street, subdomain, domain, dan protocol. Istilah penyusunnya dipertahankan dalam bahasa Inggris.

* Berkas gambar: images/n16iOGk.png
* SHA-256: 8fa7530e6fa08b12dd1ca13e84fcec1c10db4453aae225231b54eaf57a574de0
* Ukuran: 581 x 231 piksel
* Rujukan berkas: images/n16iOGk.png
* Media Anki: _sdp_id_8fa7530e6fa08b12dd1c.png
* Muncul di: [Wide column store](../../README-id.html)

**Label teknis yang dipertahankan:** super column family, companies, row key, column family, column, address, website, city, state, street, subdomain, domain, protocol, San Francisco, California, Kearny St., www, grio.com, http

### Graph database

<a id="diagram-fncl65g"></a>

![Graph database](../../images/fNcl65g.png)

Keterangan: Graf memuat node Alice, Bob, dan grup Chess beserta edge berlabel knows dan is_member. Dua edge lain berlabel Members, kemungkinan salah ketik untuk is_member pada sumber asli. Edge dapat menyimpan properti seperti Id dan Since, sehingga hubungan ikut menjadi bagian dari model data.

* Berkas gambar: images/fNcl65g.png
* SHA-256: a7e3445cb70756d849a845c044aea3bff030b748082386331018427cb87a31e8
* Ukuran: 616 x 436 piksel
* Rujukan berkas: images/fNcl65g.png
* Media Anki: _sdp_id_a7e3445cb70756d849a8.png
* Muncul di: [Graph database](../../README-id.html)

**Label teknis yang dipertahankan:** Id, Name, Age, Type, Label: knows, Label: is_member, Since, Alice, Bob, Chess, Group, Members

### SQL atau NoSQL: dua model data

<a id="diagram-wxgqg5f"></a>

![SQL atau NoSQL: dua model data](../../images/wXGqG5f.png)

Keterangan: Perbandingan model data relasional dan model data dokumen. Tabel relasional menata baris dan kolom dengan format yang kaku, sedangkan model dokumen menyimpan dokumen kompleks yang bersarang dengan format record yang bervariasi.

* Berkas gambar: images/wXGqG5f.png
* SHA-256: 41fedb1ed08709f189616a75c900157a101b78ad9ffb4cad316f235abb3a9a30
* Ukuran: 553 x 316 piksel
* Rujukan berkas: images/wXGqG5f.png
* Media Anki: _sdp_id_41fedb1ed08709f18961.png
* Muncul di: [SQL atau NoSQL](../../README-id.html#sql-or-nosql)

**Label teknis yang dipertahankan:** Relational data model, Document data model, C1, C2, C3, C4, JSON

| Teks asli | Terjemahan |
| --- | --- |
| Highly-structured table organization with rigidly-defined data formats and record structure. | Organisasi tabel yang sangat terstruktur dengan format data dan struktur record yang ditetapkan secara kaku. |
| Collection of complex documents with arbitrary, nested data formats and varying record format. | Kumpulan dokumen kompleks dengan format data bersarang yang bebas dan format record yang bervariasi. |

### Cache di depan worker pool

<a id="diagram-q6z24la"></a>

![Cache di depan worker pool](../../images/Q6z24La.png)

Keterangan: Dispatcher memeriksa Cache lebih dahulu. Jika hasilnya ada, hasil itu langsung dikembalikan ke Client. Jika tidak ada, request diteruskan ke salah satu Worker di Worker Pool, lalu hasilnya disimpan ke Cache dan dikembalikan ke Client.

* Berkas gambar: images/Q6z24La.png
* SHA-256: c35d7c17f875b8045f12ee1f2b64db192d2a23e1c25fd53a5582473a3e277219
* Ukuran: 1032 x 596 piksel
* Rujukan berkas: images/Q6z24La.png
* Media Anki: _sdp_id_c35d7c17f875b8045f12.png
* Muncul di: [Cache](../../README-id.html)

**Label teknis yang dipertahankan:** Client, Dispatcher, Cache, Worker Pool, Worker

| Teks asli | Terjemahan |
| --- | --- |
| Lookup cache | Periksa cache |
| If found result, return to client | Jika hasil ditemukan, kembalikan ke client |
| Otherwise, forward to worker, store result to cache | Jika tidak, teruskan ke worker dan simpan hasilnya ke cache |

### Cache-aside

<a id="diagram-onjorqk"></a>

![Cache-aside](../../images/ONjORqk.png)

Keterangan: Client membaca dari Cache; bila data tidak ada di sana, Client membaca dari Storage. Aplikasi lalu menyimpan hasilnya ke Cache agar permintaan berikutnya dapat dilayani lebih cepat.

* Berkas gambar: images/ONjORqk.png
* SHA-256: f8baa030832f403c4b4a9d91c7b8c404b02a8e0e5c3aa4078d141c0f4ce58ace
* Ukuran: 1290 x 494 piksel
* Rujukan berkas: images/ONjORqk.png
* Media Anki: _sdp_id_f8baa030832f403c4b4a.png
* Muncul di: [Cache-aside](../../README-id.html)

**Label teknis yang dipertahankan:** Client, Cache, Storage

### Write-through

<a id="diagram-0vbc0hn"></a>

![Write-through](../../images/0vBc0hN.png)

Keterangan: Alur write-through: data ditulis ke Cache lebih dahulu, lalu disimpan ke DB, dan setelah itu jawaban dikembalikan ke User. Cache dan database diperbarui pada jalur penulisan yang sama, sehingga keduanya cenderung konsisten.

* Berkas gambar: images/0vBc0hN.png
* SHA-256: 7f42296d6c314a3c12fae2460d004970ff04a4427564ff06937a55a813a51705
* Ukuran: 514 x 728 piksel
* Rujukan berkas: images/0vBc0hN.png
* Media Anki: _sdp_id_7f42296d6c314a3c12fa.png
* Muncul di: [Write-through](../../README-id.html)

**Label teknis yang dipertahankan:** User, Cache, DB

| Teks asli | Terjemahan |
| --- | --- |
| Write to cache | Tulis ke cache |
| Store in DB | Simpan di DB |
| Return to user | Kembalikan ke user |

### Write-behind (write-back)

<a id="diagram-rgsrvjg"></a>

![Write-behind (write-back)](../../images/rgSrvjG.png)

Keterangan: Alur write-behind mengikuti urutan pada gambar: User menulis ke Cache, Cache menambahkan event ke Queue, lalu jawaban dikembalikan ke User tanpa menunggu DB. Event processor mengambil event dari Queue secara asinkron dan menuliskannya ke DB.

* Berkas gambar: images/rgSrvjG.png
* SHA-256: af90c715a18871045382df81e6fa9c012e415aa5355c728f17eee259d4571dd4
* Ukuran: 786 x 728 piksel
* Rujukan berkas: images/rgSrvjG.png
* Media Anki: _sdp_id_af90c715a18871045382.png
* Muncul di: [Write-behind (write-back)](../../README-id.html)

**Label teknis yang dipertahankan:** User, Cache, Queue, Event processor, DB

| Teks asli | Terjemahan |
| --- | --- |
| Write to cache | Tulis ke cache |
| Add event to queue | Tambahkan event ke queue |
| Return to user | Kembalikan ke user |
| Asynchronously: select and execute event | Secara asinkron: pilih dan jalankan event |

### Refresh-ahead

<a id="diagram-kxtjqge"></a>

![Refresh-ahead](../../images/kxtjqgE.png)

Keterangan: Cache menyajikan data ke Client dan memperbarui entry sebelum kedaluwarsa dengan membaca ulang dari Storage. Garis putus-putus menandai pembaruan proaktif itu, sehingga permintaan berikutnya tidak perlu menunggu cache miss.

* Berkas gambar: images/kxtjqgE.png
* SHA-256: 920751970586291bddd8db82ffb37f40447fd7fd81e4a1b54d1e37e10b14b1c9
* Ukuran: 1290 x 296 piksel
* Rujukan berkas: images/kxtjqgE.png
* Media Anki: _sdp_id_920751970586291bddd8.png
* Muncul di: [Refresh-ahead](../../README-id.html)

**Label teknis yang dipertahankan:** Client, Cache, Storage

### Alur asynchronism dengan message queue

<a id="diagram-54gyssx"></a>

![Alur asynchronism dengan message queue](../../images/54GYsSx.png)

Keterangan: Request masuk ke Web Server. Web Server menulis ke Database dan mengirim pesan ke Message Queue; Queue Consumer mengambil pesan dari antrean lalu memperbarui Database. Pola ini memisahkan pekerjaan lambat dari jalur permintaan yang menunggu jawaban.

* Berkas gambar: images/54GYsSx.png
* SHA-256: b975ef346a0935ca296e6efdb06b77f96b0499bab50e6d394105f340789e39fa
* Ukuran: 1000 x 228 piksel
* Rujukan berkas: images/54GYsSx.png
* Media Anki: _sdp_id_b975ef346a0935ca296e.png
* Muncul di: [Asynchronism](../../README-id.html)

**Label teknis yang dipertahankan:** Request, Web Server, Message Queue, Queue Consumer, Database

### Model tujuh lapisan OSI

<a id="diagram-5keocqs"></a>

![Model tujuh lapisan OSI](../../images/5KeocQs.jpg)

Keterangan: Tabel model OSI dari lapisan Application (7) sampai Physical (1), beserta contoh aplikasi, protokol, dan perangkat pada kolom ketiga. Nama lapisan, protokol, dan perangkat dipertahankan dalam bahasa Inggris; teks penjelas dan judul kolom diterjemahkan pada halaman Keterangan diagram.

* Berkas gambar: images/5KeocQs.jpg
* SHA-256: fbd67a9febe6b55a01fc738e63766d24ffe219826804ec49e82d87f832c488d6
* Ukuran: 710 x 619 piksel
* Rujukan berkas: images/5KeocQs.jpg
* Media Anki: _sdp_id_fbd67a9febe6b55a01fc.jpg
* Muncul di: [Komunikasi](../../README-id.html#communication)

**Label teknis yang dipertahankan:** Application (7), Presentation (6), Session (5), Transport (4), Network (3), Data Link (2), Physical (1), SMTP, JPEG/ASCII, EBCDIC/TIFF/GIF, PICT, RPC/SQL/NFS, NetBIOS, TCP/SPX/UDP, IP/IPX/ICMP, PPP/SLIP, Switch, Bridge, WAP, Router, Hub, Routing

| Teks asli | Terjemahan |
| --- | --- |
| Serves as the window for users and application processes to access the network services. | Menjadi jendela bagi pengguna dan proses aplikasi untuk mengakses layanan jaringan. |
| Formats the data to be presented to the Application layer. It can be viewed as the Translator for the network. | Memformat data agar dapat disajikan ke lapisan Application; dapat dianggap sebagai penerjemah bagi jaringan. |
| Allows session establishment between processes running on different stations. | Memungkinkan pembentukan sesi antara proses yang berjalan di station berbeda. |
| Ensures that messages are delivered error-free, in sequence, and with no losses or duplications. | Memastikan pesan terkirim tanpa error, berurutan, dan tanpa kehilangan atau duplikasi. |
| Controls the operations of the subnet, deciding which physical path the data takes. | Mengendalikan operasi subnet dan menentukan jalur fisik yang ditempuh data. |
| Provides error-free transfer of data frames from one node to another over the Physical layer. | Menyediakan transfer frame data tanpa error dari satu node ke node lain melalui lapisan Physical. |
| Concerned with the transmission and reception of the unstructured raw bit stream over the physical medium. | Menangani transmisi dan penerimaan aliran bit mentah yang tidak terstruktur melalui media fisik. |
| Host to Host, Flow Control | Host ke host, kontrol aliran |
| Packets (letter, contains IP address) | Paket (berisi alamat IP) |
| Frames (envelopes, contains MAC address) | Frame (berisi alamat MAC) |
| Physical structure: Cables, hubs, etc. | Struktur fisik: kabel, hub, dan sebagainya |
| Layer | Lapisan |
| Application/Example | Aplikasi/contoh |
| Central Device/Protocols | Perangkat pusat/protokol |
| Application (7) | Application (7) — lapisan aplikasi |
| End User layer | Lapisan pengguna akhir |
| Program that opens what was sent or creates what is to be sent | Program yang membuka data yang dikirim atau membuat data yang akan dikirim |
| Resource sharing | Berbagi resource |
| Remote file access | Akses file jarak jauh |
| Remote printer access | Akses printer jarak jauh |
| Directory services | Layanan direktori |
| Network management | Manajemen jaringan |
| Presentation (6) | Presentation (6) — lapisan presentasi |
| Syntax layer | Lapisan sintaks |
| encrypt & decrypt (if needed) | enkripsi dan dekripsi (bila perlu) |
| Character code translation | Terjemahan kode karakter |
| Data conversion | Konversi data |
| Data compression | Kompresi data |
| Data encryption | Enkripsi data |
| Character set translation | Terjemahan set karakter |
| Session (5) | Session (5) — lapisan sesi |
| Synch & send to ports (logical ports) | Sinkronisasi dan pengiriman ke port (port logis) |
| Session establishment, maintenance and termination | Pembentukan, pemeliharaan, dan penghentian sesi |
| Session support: perform security, name recognition, logging, etc. | Dukungan sesi: keamanan, pengenalan nama, pencatatan, dan sebagainya |
| Transport (4) | Transport (4) — lapisan transport |
| Message segmentation | Segmentasi pesan |
| Message acknowledgment | Acknowledgment pesan |
| Message traffic control | Kontrol lalu lintas pesan |
| Session multiplexing | Multiplexing sesi |
| Network (3) | Network (3) — lapisan jaringan |
| Subnet traffic control | Kontrol lalu lintas subnet |
| Frame fragmentation | Fragmentasi frame |
| Logical-physical address mapping | Pemetaan alamat logis ke fisik |
| Subnet usage accounting | Akuntansi penggunaan subnet |
| Data Link (2) | Data Link (2) — lapisan data link |
| Establishes and terminates the logical link between nodes | Membentuk dan mengakhiri tautan logis antar-node |
| Frame traffic control | Kontrol lalu lintas frame |
| Frame sequencing | Pengurutan frame |
| Frame acknowledgment | Acknowledgment frame |
| Frame delimiting | Pembatasan frame |
| Frame error checking | Pemeriksaan error frame |
| Media access control | Kontrol akses media |
| Physical (1) | Physical (1) — lapisan fisik |
| Data encoding | Pengodean data |
| Physical medium attachment | Attachment media fisik |
| Transmission technique - Baseband or Broadband | Teknik transmisi - baseband atau broadband |
| Physical medium transmission Bits & Volts | Transmisi media fisik: bit dan volt |
| PACKETING | PEMAKETAN |
| Land Based Layers | Lapisan berbasis darat |

### Transmission control protocol (TCP)

<a id="diagram-jdasdvg"></a>

![Transmission control protocol (TCP)](../../images/JdAsdvG.jpg)

Keterangan: TCP bersifat connection oriented. Data dikirim sebagai paket berurutan dan penerima memeriksa keutuhannya; jika data rusak, penerima meminta pengiriman ulang.

* Berkas gambar: images/JdAsdvG.jpg
* SHA-256: dca499936e7eb6e8a153f29f54942a8738d6e6b562cc8a5935f8f017251fc447
* Ukuran: 495 x 188 piksel
* Rujukan berkas: images/JdAsdvG.jpg
* Media Anki: _sdp_id_dca499936e7eb6e8a153.jpg
* Muncul di: [Transmission control protocol (TCP)](../../README-id.html)

**Label teknis yang dipertahankan:** TCP, connection oriented

| Teks asli | Terjemahan |
| --- | --- |
| Error! Data is corrupted, please resend. | Error! Data rusak, mohon kirim ulang. |

### User datagram protocol (UDP)

<a id="diagram-yzdrjta"></a>

![User datagram protocol (UDP)](../../images/yzDrJtA.jpg)

Keterangan: UDP bersifat connectionless. Paket dikirim tanpa jaminan urutan atau kelengkapan, dan penerima tidak meminta pengiriman ulang ketika ada data yang hilang.

* Berkas gambar: images/yzDrJtA.jpg
* SHA-256: b424404dc63dfde3481e297f114739af5f60d2123fa41f3e474079ed10952e03
* Ukuran: 495 x 173 piksel
* Rujukan berkas: images/yzDrJtA.jpg
* Media Anki: _sdp_id_b424404dc63dfde3481e.jpg
* Muncul di: [User datagram protocol (UDP)](../../README-id.html)

**Label teknis yang dipertahankan:** UDP, connectionless

| Teks asli | Terjemahan |
| --- | --- |
| Not all data is present. Do not resend. | Tidak semua data tersedia. Jangan kirim ulang. |

### Remote procedure call (RPC)

<a id="diagram-if4mkb5"></a>

![Remote procedure call (RPC)](../../images/iF4Mkb5.png)

Keterangan: Client process memuat client program, client stub procedure, dan communication module. Request dikirim ke server process, yang memuat communication module, dispatcher, server stub procedure, dan service procedure; jawabannya kembali sebagai Reply dari server stub ke client stub. Stub menyembunyikan detail komunikasi dari program pemanggil.

* Berkas gambar: images/iF4Mkb5.png
* SHA-256: ec17fdedbc6778b36b4b6115b90b5cd2161f6ea0958bb34065ae6a9906e9c511
* Ukuran: 762 x 294 piksel
* Rujukan berkas: images/iF4Mkb5.png
* Media Anki: _sdp_id_ec17fdedbc6778b36b4b.png
* Muncul di: [Remote procedure call (RPC)](../../README-id.html)

**Label teknis yang dipertahankan:** client process, server process, client program, client stub procedure, communication module, dispatcher, server stub procedure, service procedure, Request, Reply, RPC

### Angka latency dalam visualisasi

<a id="diagram-latency-numbers"></a>

![Angka latency dalam visualisasi](../../assets/diagrams/sdp_id_5516da0a747f6b7b043c.png)

Keterangan: Visualisasi angka latency yang perlu diketahui programmer, dari L1 cache reference (0,5 ns) sampai packet roundtrip California-Belanda (150 ms). Tiap kolom memakai satuan yang berbeda (1 ns, 100 ns, 10 us, 1 ms), sehingga jumlah kotak sebanding dengan latency pada skala kolomnya. Angka dan satuan tidak diubah; label yang mengandung prosa diterjemahkan pada halaman Keterangan diagram.

* Berkas gambar: assets/diagrams/sdp_id_5516da0a747f6b7b043c.png
* SHA-256: 5516da0a747f6b7b043cc4c8349815dcf462d748a2f5d1fa35c06637bef075ef
* Ukuran: 1024 x 512 piksel
* Sumber asli: https://camo.githubusercontent.com/77f72259e1eb58596b564d1ad823af1853bc60a3/687474703a2f2f692e696d6775722e636f6d2f6b307431652e706e67
* Rujukan berkas: assets/diagrams/sdp_id_5516da0a747f6b7b043c.png
* Media Anki: _sdp_id_5516da0a747f6b7b043c.png
* Catatan ketersediaan: URL camo asli mengembalikan HTTP 403; byte gambar diambil dari cache image-cache/k0t1e.png dengan sha256 5516da0a747f6b7b043cc4c8349815dcf462d748a2f5d1fa35c06637bef075ef, sama dengan berkas lokal.
* Muncul di: [Angka latency dalam visualisasi](../../README-id.html#latency-numbers-visualized)

**Label teknis yang dipertahankan:** 1 ns, 100 ns, 1 us, 10 us, 1 ms, L1 cache reference, Branch mispredict, L2 cache reference, Main memory reference, Mutex lock/unlock, Compress 1KB with Zippy, Send 1KB over 1Gbps network, SSD random read, SSD, Read 1MB sequentially from memory, Round trip in same datacenter, Read 1MB sequentially from SSD, Read 1MB sequentially from disk, Disk seek, 1Gbps, 1MB, 1KB, 1GB/s

| Teks asli | Terjemahan |
| --- | --- |
| Latency Numbers Every Programmer Should Know | Angka latency yang perlu diketahui setiap programmer |
| Packet roundtrip CA to Netherlands | Round trip paket dari California ke Belanda |
| Source: https://gist.github.com/2841832 | Sumber: https://gist.github.com/2841832 |

### Arsitektur dunia nyata

<a id="diagram-tcuo2fw"></a>

![Arsitektur dunia nyata](../../images/TcUo2fw.png)

Keterangan: Arsitektur timeline Twitter: Write API meneruskan pekerjaan ke Ingester, Fanout, HTTP Push, Mobile Push, dan Hadoop. Ingester mengisi Search Index lewat Earlybird, Fanout mengisi Timeline Cache di Redis, HTTP Push dan Mobile Push mengirim notifikasi ke perangkat, sedangkan Batch Compute memproses data di Hadoop. Blender menyusun halaman pencarian untuk web dan Timeline Service menyusun timeline untuk web; Push Compute mengirim hasil ke perangkat mobile.

* Berkas gambar: images/TcUo2fw.png
* SHA-256: 687fb2dc2a94cd167ff2fa327ff2bfd9942499f0585b6eb24ccd7c426e2e2286
* Ukuran: 1475 x 1101 piksel
* Rujukan berkas: images/TcUo2fw.png
* Media Anki: tidak ada; gambar ini tidak muncul di kartu
* Muncul di: [Arsitektur dunia nyata](../../README-id.html#real-world-architectures)

**Label teknis yang dipertahankan:** Write API, Ingester, Fanout, Earlybird, Redis, HTTP Push, Mobile Push, Hadoop, Blender, Timeline Service, Search Index, Timeline Cache, Push Compute, Batch Compute

## Rancang Mint.com

### Desain tingkat tinggi Mint.com

<a id="diagram-mint-step2"></a>

![Desain tingkat tinggi Mint.com](../../assets/diagrams/sdp_id_93123bfb16cd645cf105.png)

Keterangan: Desain awal Mint.com: Client memanggil Web Server, yang meneruskan permintaan ke Accounts API. Accounts API menaruh job ekstraksi ke Queue, lalu Transaction Extraction Service mengambilnya dan memakai Category Service, Budget Service, serta Notification Service. Data disimpan di satu SQL dan satu Object Store.

* Berkas gambar: assets/diagrams/sdp_id_93123bfb16cd645cf105.png
* SHA-256: 93123bfb16cd645cf1057c1b179f4b306402079b2a684f3844ac8061ba8b48ca
* Ukuran: 978 x 912 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_93123bfb16cd645cf105.png
* Media Anki: _sdp_id_93123bfb16cd645cf105.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/mint/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, Web Server, Category Service, Budget Service, Notification Service, Transaction Extraction Service, Queue, Accounts API, SQL, Object Store

## Rancang Pastebin.com

### Desain tingkat tinggi Pastebin

<a id="diagram-pastebin-step2"></a>

![Desain tingkat tinggi Pastebin](../../assets/diagrams/sdp_id_64cfcc1b99fa41050fc9.png)

Keterangan: Desain awal Pastebin: Client memanggil Web Server, yang meneruskan permintaan ke Write API dan Read API. Analytics mengolah log Web Server secara batch, bukan berada di jalur permintaan. Penyimpanan masih berupa satu basis data SQL dan satu Object Store.

* Berkas gambar: assets/diagrams/sdp_id_64cfcc1b99fa41050fc9.png
* SHA-256: 64cfcc1b99fa41050fc9c8cc6e59cb028f253c2364ec668f7f4ec97c43563af6
* Ukuran: 848 x 934 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_64cfcc1b99fa41050fc9.png
* Media Anki: _sdp_id_64cfcc1b99fa41050fc9.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/pastebin/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, Web Server, Write API, Read API, Analytics, SQL, Object Store

## Rancang key-value store

### Desain tingkat tinggi key-value store

<a id="diagram-query-cache-step2"></a>

![Desain tingkat tinggi key-value store](../../assets/diagrams/sdp_id_2c037135cc611650a12f.png)

Keterangan: Desain awal key-value store: Client memanggil Web Server, yang meneruskan ke Query API. Query API memeriksa Memory Cache lebih dahulu; bila terjadi cache miss, Reverse Index Service mencari dokumen dan Document Service mengembalikan judul serta snippet-nya.

* Berkas gambar: assets/diagrams/sdp_id_2c037135cc611650a12f.png
* SHA-256: 2c037135cc611650a12ffc6ad8e1f275e882a9a40871bbc638b242b5664f184d
* Ukuran: 490 x 812 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_2c037135cc611650a12f.png
* Media Anki: _sdp_id_2c037135cc611650a12f.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/query_cache/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, Web Server, Query API, Reverse Index Service, Document Service, Memory Cache

## Rancang peringkat penjualan

### Desain tingkat tinggi peringkat penjualan

<a id="diagram-sales-rank-step2"></a>

![Desain tingkat tinggi peringkat penjualan](../../assets/diagrams/sdp_id_e826f36a2e6f5b10a46c.png)

Keterangan: Desain awal fitur peringkat penjualan: Client memanggil Web Server, yang melayani Sales API dan Read API. Sales Rank Service menghitung peringkat; log penjualan mentah disimpan di Object Store, sedangkan hasil peringkat ditulis ke SQL.

* Berkas gambar: assets/diagrams/sdp_id_e826f36a2e6f5b10a46c.png
* SHA-256: e826f36a2e6f5b10a46c3489f04144553e547d5d5a1e8d149b6321d289d200c0
* Ukuran: 692 x 864 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_e826f36a2e6f5b10a46c.png
* Media Anki: _sdp_id_e826f36a2e6f5b10a46c.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/sales_rank/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, Web Server, Sales API, Read API, Sales Rank Service, SQL, Object Store

## Scaling ke jutaan pengguna di AWS

### Desain awal sistem yang melakukan scaling

<a id="diagram-scaling-aws-step2"></a>

![Desain awal sistem yang melakukan scaling](../../assets/diagrams/sdp_id_aea041245649a04d0551.png)

Keterangan: Titik awal latihan scaling AWS: hanya ada Client, DNS, dan satu Web Server. Belum ada database, cache, atau komponen lain; tahap berikutnya menambahkan komponen untuk menangani pengguna yang makin banyak.

* Berkas gambar: assets/diagrams/sdp_id_aea041245649a04d0551.png
* SHA-256: aea041245649a04d0551760a348504b6ebabd69dbe02063135df436489f5fb89
* Ukuran: 494 x 354 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_aea041245649a04d0551.png
* Media Anki: _sdp_id_aea041245649a04d0551.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/scaling_aws/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, DNS, Web Server

### Scaling tahap satu: pisahkan database dan object store

<a id="diagram-scaling-aws-stage1"></a>

![Scaling tahap satu: pisahkan database dan object store](../../assets/diagrams/sdp_id_fcc27a244313dedf4fab.png)

Keterangan: Tahap pertama memindahkan penyimpanan keluar dari kotak web server: Web Server memakai SQL dan Object Store yang dikelola terpisah. Setiap komponen masih satu instans, jadi belum ada redundansi.

* Berkas gambar: assets/diagrams/sdp_id_fcc27a244313dedf4fab.png
* SHA-256: fcc27a244313dedf4fabebc5cdba691a96e64412bace8161f54ed315b78a9d2a
* Ukuran: 494 x 524 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_fcc27a244313dedf4fab.png
* Media Anki: _sdp_id_fcc27a244313dedf4fab.png
* Muncul di: [Users+](../../solutions/system_design/scaling_aws/README-id.html)

**Label teknis yang dipertahankan:** Client, DNS, Web Server, SQL, Object Store

### Scaling tahap dua: load balancer, CDN, dan replikasi

<a id="diagram-scaling-aws-stage2"></a>

![Scaling tahap dua: load balancer, CDN, dan replikasi](../../assets/diagrams/sdp_id_702e9006bda2f01b740f.png)

Keterangan: Tahap kedua memisahkan jalur baca dan tulis: Load Balancer berada di depan beberapa Web Server, yang memanggil Write API dan Read API. CDN menyajikan konten statis dari Object Store, dan penulisan masuk ke SQL Write Master-Slave.

* Berkas gambar: assets/diagrams/sdp_id_702e9006bda2f01b740f.png
* SHA-256: 702e9006bda2f01b740f9f2cdeee77059f495e1b380f3558aeffc35631cb45a2
* Ukuran: 488 x 1098 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_702e9006bda2f01b740f.png
* Media Anki: _sdp_id_702e9006bda2f01b740f.png
* Muncul di: [Users++](../../solutions/system_design/scaling_aws/README-id.html)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Write API, Read API, SQL Write Master-Slave, Object Store

### Scaling tahap tiga: cache dan read replica

<a id="diagram-scaling-aws-stage3"></a>

![Scaling tahap tiga: cache dan read replica](../../assets/diagrams/sdp_id_67c846a1b3ebb758802e.png)

Keterangan: Karena beban didominasi pembacaan, tahap ketiga menambahkan Memory Cache dan SQL Read Replicas. Read API kini dapat mengambil data dari cache atau replica, sehingga master tidak menanggung seluruh lalu lintas baca.

* Berkas gambar: assets/diagrams/sdp_id_67c846a1b3ebb758802e.png
* SHA-256: 67c846a1b3ebb758802ec58f66baf3160997060810b24b9070860bd519e63b45
* Ukuran: 636 x 1322 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_67c846a1b3ebb758802e.png
* Media Anki: _sdp_id_67c846a1b3ebb758802e.png
* Muncul di: [Users+++](../../solutions/system_design/scaling_aws/README-id.html)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Write API, Read API, Memory Cache, SQL Write Master-Slave, SQL Read Replicas, Object Store

### Scaling tahap empat: autoscaling

<a id="diagram-scaling-aws-stage4"></a>

![Scaling tahap empat: autoscaling](../../assets/diagrams/sdp_id_1ed021d166c31a24f845.png)

Keterangan: Tahap keempat menambahkan Autoscaling agar kapasitas mengikuti lonjakan lalu lintas dan turun kembali saat beban berkurang. Autoscaling tidak muncul pada diagram ini; komponen lain sama dengan tahap sebelumnya.

* Berkas gambar: assets/diagrams/sdp_id_1ed021d166c31a24f845.png
* SHA-256: 1ed021d166c31a24f845645733fcd51a1054d674441c9d268aa03155154f892b
* Ukuran: 680 x 1322 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_1ed021d166c31a24f845.png
* Media Anki: _sdp_id_1ed021d166c31a24f845.png
* Muncul di: [Users++++](../../solutions/system_design/scaling_aws/README-id.html)

**Label teknis yang dipertahankan:** Client, DNS, CDN, Load Balancer, Web Server, Write API, Read API, Memory Cache, SQL Write Master-Slave, SQL Read Replicas, Object Store

## Rancang struktur data jejaring sosial

### Desain tingkat tinggi struktur data jejaring sosial

<a id="diagram-social-graph-step2"></a>

![Desain tingkat tinggi struktur data jejaring sosial](../../assets/diagrams/sdp_id_b099a33d602e32b624af.png)

Keterangan: Desain awal jejaring sosial: Web Server meneruskan permintaan ke Search API, yang kemudian memanggil User Graph Service. User Graph Service memakai Lookup Service untuk menemukan Person Server yang menyimpan data orang tersebut.

* Berkas gambar: assets/diagrams/sdp_id_b099a33d602e32b624af.png
* SHA-256: b099a33d602e32b624afaf51e55b9e095b0ce3abb3c1e663b73aa9fc8884d869
* Ukuran: 734 x 594 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_b099a33d602e32b624af.png
* Media Anki: _sdp_id_b099a33d602e32b624af.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/social_graph/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, Web Server, Search API, User Graph Service, Lookup Service, Person Server

## Rancang timeline dan pencarian Twitter

### Desain tingkat tinggi Twitter

<a id="diagram-twitter-step2"></a>

![Desain tingkat tinggi Twitter](../../assets/diagrams/sdp_id_f658301956e39993fc16.png)

Keterangan: Desain awal Twitter: Client memanggil Web Server, yang melayani Read API, Write API, dan Search API. Layanan pendukungnya adalah Tweet Info Service, Timeline Service, Fan Out Service, User Graph Service, User Info Service, Search Service, dan Notification Service. Data disimpan di MySQL dan Object Store; Memory Cache menampung timeline dan melayani pembacaan.

* Berkas gambar: assets/diagrams/sdp_id_f658301956e39993fc16.png
* SHA-256: f658301956e39993fc16ae1df8e6e245d5329f8e2575b5ab98695c89b2c5f02e
* Ukuran: 1222 x 1032 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_f658301956e39993fc16.png
* Media Anki: _sdp_id_f658301956e39993fc16.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/twitter/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, Web Server, Read API, Write API, Search API, Tweet Info Service, Timeline Service, Fan Out Service, User Graph Service, User Info Service, Search Service, Notification Service, Memory Cache, MySQL, Object Store

## Rancang web crawler

### Desain tingkat tinggi web crawler

<a id="diagram-web-crawler-step2"></a>

![Desain tingkat tinggi web crawler](../../assets/diagrams/sdp_id_9daa3a44c81d51bff2fb.png)

Keterangan: Desain awal web crawler: Client memanggil Web Server, yang melayani Query API. Reverse Index Service dan Document Service menjawab query dari hasil crawl. Crawler Service menyimpan hasil crawl ke NoSQL, lalu menaruh tugas ke Queue untuk Reverse Index Service dan Queue untuk Document Service.

* Berkas gambar: assets/diagrams/sdp_id_9daa3a44c81d51bff2fb.png
* SHA-256: 9daa3a44c81d51bff2fb16bb17d4ab5cffb7d1173714849aea14c4a0e2a1633b
* Ukuran: 1014 x 912 piksel
* Rujukan berkas: ../../../assets/diagrams/sdp_id_9daa3a44c81d51bff2fb.png
* Media Anki: _sdp_id_9daa3a44c81d51bff2fb.png
* Muncul di: [Langkah 2: Buat desain tingkat tinggi](../../solutions/system_design/web_crawler/README-id.html#step-2-create-a-high-level-design)

**Label teknis yang dipertahankan:** Client, Web Server, Query API, Reverse Index Service, Document Service, Queue, Crawler Service, NoSQL

## Kartu Anki saja

### Reverse proxy (ilustrasi kartu Anki)

<a id="diagram-p7xhs4z"></a>

![Reverse proxy (ilustrasi kartu Anki)](../../assets/diagrams/sdp_id_d4aa6b1e6645403a2788.png)

Keterangan: Alice meminta waktu saat ini kepada Bob melalui Proxy. Proxy meneruskan pertanyaan "What is the current time", menerima jawaban "The time is 7pm", lalu menyampaikannya kepada Alice sebagai "Bob says the time is 7pm". Ilustrasi ini menegaskan bahwa Client hanya berkomunikasi dengan proxy, bukan langsung dengan server di belakangnya.

* Berkas gambar: assets/diagrams/sdp_id_d4aa6b1e6645403a2788.png
* SHA-256: d4aa6b1e6645403a27884f1085dec5fcb13ebc731e557fd7dfd5fc85f324e564
* Ukuran: 1290 x 968 piksel
* Rujukan berkas: https://camo.githubusercontent.com/a66e9f885b04db69638825c6a98f42e5570a83f3/687474703a2f2f692e696d6775722e636f6d2f7037784853345a2e706e67
* Media Anki: _sdp_id_d4aa6b1e6645403a2788.png
* Muncul di: hanya kartu Anki, tidak di dokumen Markdown

**Label teknis yang dipertahankan:** Alice, Proxy, Bob

| Teks asli | Terjemahan |
| --- | --- |
| Ask Bob what the current time is | Tanya Bob jam berapa sekarang |
| What is the current time | Jam berapa sekarang |
| Bob says the time is 7pm | Bob bilang sekarang jam 7 malam |
| The time is 7pm | Sekarang jam 7 malam |

## Sumber dan lisensi

Gambar berasal dari repository System Design Primer pada commit `ae9bbd7b02d90b9866215de185217d33f39ab733` dan dari sumber yang ditautkan pada tiap butir di atas. Materi dan terjemahan memakai CC BY 4.0; kode sumber mengikuti ketentuan pada LICENSE repository asal. Terjemahan komunitas ini tidak menyiratkan dukungan resmi penulis asli.
