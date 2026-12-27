---
layout: reader
lang: id
title: "Rancang Mint.com"
---

<a id="design-mintcom"></a>

# Rancang Mint.com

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

* **Pengguna** menghubungkan akun keuangan
* **Layanan** mengekstrak transaksi dari akun
    * Memperbarui setiap hari
    * Mengategorikan transaksi
        * Memungkinkan pengguna mengganti kategori secara manual
        * Tidak ada kategorisasi ulang otomatis
    * Menganalisis pengeluaran bulanan, per kategori
* **Layanan** merekomendasikan anggaran
    * Memungkinkan pengguna menetapkan anggaran secara manual
    * Mengirim notifikasi saat pengeluaran mendekati atau melampaui anggaran
* **Layanan** punya high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* **Layanan** melakukan logging dan analytics tambahan

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

* Traffic tidak tersebar merata
* Pembaruan akun otomatis setiap hari hanya berlaku untuk pengguna yang aktif selama 30 hari terakhir
* Penambahan atau penghapusan akun keuangan relatif jarang
* Notifikasi anggaran tidak perlu instan
* 10 juta pengguna
    * 10 kategori anggaran per pengguna = 100 juta item anggaran
    * Contoh kategori:
        * Housing = $1,000
        * Food = $200
        * Gas = $100
    * Penjual dipakai untuk menentukan kategori transaksi
        * 50.000 penjual
* 30 juta akun keuangan
* 5 miliar transaksi per bulan
* 500 juta request baca per bulan
* Rasio tulis banding baca 10:1
    * Didominasi penulisan: pengguna bertransaksi setiap hari, tetapi hanya sedikit yang membuka situs setiap hari

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

* Ukuran per transaksi:
    * `user_id` - 8 byte
    * `created_at` - 5 byte
    * `seller` - 32 byte
    * `amount` - 5 byte
    * Total: ~50 byte
* 250 GB konten transaksi baru per bulan
    * 50 byte per transaksi * 5 miliar transaksi per bulan
    * 9 TB konten transaksi baru dalam 3 tahun
    * Anggap sebagian besar adalah transaksi baru, bukan pembaruan transaksi yang sudah ada
* Rata-rata 2.000 transaksi per detik
* Rata-rata 200 request baca per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi Mint.com](../../../assets/diagrams/sdp_id_93123bfb16cd645cf105.png)

<span class="diagram-caption" data-diagram="mint-step2">Keterangan: Desain awal Mint.com: Client memanggil Web Server, yang meneruskan request ke Accounts API. Accounts API menaruh job ekstraksi ke Queue, lalu Transaction Extraction Service mengambilnya dan memakai Category Service, Budget Service, serta Notification Service. Data disimpan di satu SQL dan satu Object Store.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-user-connects-to-a-financial-account"></a>

### Use case: Pengguna menghubungkan akun keuangan

Kita bisa menyimpan info 10 juta pengguna di [relational database](../../../README-id.md#relational-database-management-system-rdbms). Sebaiknya kita membahas [use case dan trade-off antara SQL dan NoSQL](../../../README-id.md#sql-or-nosql).

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Accounts API**
* Server **Accounts API** memperbarui tabel `accounts` di **SQL Database** dengan info akun yang baru dimasukkan

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

Struktur tabel `accounts` bisa seperti berikut:

```
id int NOT NULL AUTO_INCREMENT
created_at datetime NOT NULL
last_update datetime NOT NULL
account_url varchar(255) NOT NULL
account_login varchar(32) NOT NULL
account_password_hash char(64) NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Kita akan membuat [index](../../../README-id.md#use-good-indices) pada `id`, `user_id `, dan `created_at` untuk mempercepat lookup (waktu logaritmik, bukan memindai seluruh tabel) dan menjaga data tetap di memori. Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>

Kita akan memakai [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

```
$ curl -X POST --data '{ "user_id": "foo", "account_url": "bar", \
    "account_login": "baz", "account_password": "qux" }' \
    https://mint.com/api/v1/account
```

Untuk komunikasi internal, kita bisa memakai [Remote Procedure Call](../../../README-id.md#remote-procedure-call-rpc).

Selanjutnya, layanan mengekstrak transaksi dari akun itu.

<a id="use-case-service-extracts-transactions-from-the-account"></a>

### Use case: Layanan mengekstrak transaksi dari akun

Kita perlu mengekstrak informasi dari akun dalam kasus berikut:

* Pengguna pertama kali menautkan akun
* Pengguna memperbarui akun secara manual
* Secara otomatis setiap hari untuk pengguna yang aktif selama 30 hari terakhir

Aliran data:

* **Client** mengirim request ke **Web Server**
* **Web Server** meneruskan request ke server **Accounts API**
* Server **Accounts API** menaruh job di **Queue** seperti [Amazon SQS](https://aws.amazon.com/sqs/) atau [RabbitMQ](https://www.rabbitmq.com/)
    * Ekstraksi transaksi bisa memakan waktu, jadi kemungkinan besar kita ingin melakukannya [secara asinkron dengan queue](../../../README-id.md#asynchronism), meskipun ini menambah kompleksitas
* **Transaction Extraction Service** melakukan hal berikut:
    * Mengambil job dari **Queue** dan mengekstrak transaksi akun itu dari lembaga keuangan, lalu menyimpan hasilnya sebagai berkas log mentah di **Object Store**
    * Memakai **Category Service** untuk mengategorikan setiap transaksi
    * Memakai **Budget Service** untuk menghitung total pengeluaran bulanan per kategori
        * **Budget Service** memakai **Notification Service** untuk memberi tahu pengguna jika pengeluaran mereka mendekati atau sudah melampaui anggaran
    * Memperbarui tabel `transactions` di **SQL Database** dengan transaksi yang sudah dikategorikan
    * Memperbarui tabel `monthly_spending` di **SQL Database** dengan total pengeluaran bulanan per kategori
    * Memberi tahu pengguna lewat **Notification Service** bahwa pemrosesan transaksi sudah selesai:
        * Memakai **Queue** (tidak digambarkan) untuk mengirim notifikasi secara asinkron

Struktur tabel `transactions` bisa seperti berikut:

```
id int NOT NULL AUTO_INCREMENT
created_at datetime NOT NULL
seller varchar(32) NOT NULL
amount decimal NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Kita akan membuat [index](../../../README-id.md#use-good-indices) pada `id`, `user_id `, dan `created_at`.

Struktur tabel `monthly_spending` bisa seperti berikut:

```
id int NOT NULL AUTO_INCREMENT
month_year date NOT NULL
category varchar(32)
amount decimal NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Kita akan membuat [index](../../../README-id.md#use-good-indices) pada `id` dan `user_id `.

#### Category service

Untuk **Category Service**, kita bisa mengisi dictionary penjual-ke-kategori dengan penjual yang paling populer. Jika diperkirakan ada 50.000 penjual dan setiap entri memerlukan kurang dari 255 byte, dictionary itu hanya memerlukan sekitar 12 MB memori.

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

```python
class DefaultCategories(Enum):

    HOUSING = 0
    FOOD = 1
    GAS = 2
    SHOPPING = 3
    ...

seller_category_map = {}
seller_category_map['Exxon'] = DefaultCategories.GAS
seller_category_map['Target'] = DefaultCategories.SHOPPING
...
```

Untuk penjual yang awalnya tidak ada di map, kita bisa memakai crowdsourcing dengan mengevaluasi penggantian kategori manual dari pengguna. Kita bisa memakai heap untuk mencari penggantian manual teratas per penjual dengan cepat dalam waktu O(1).

```python
class Categorizer(object):

    def __init__(self, seller_category_map, seller_category_crowd_overrides_map):
        self.seller_category_map = seller_category_map
        self.seller_category_crowd_overrides_map = \
            seller_category_crowd_overrides_map

    def categorize(self, transaction):
        if transaction.seller in self.seller_category_map:
            return self.seller_category_map[transaction.seller]
        elif transaction.seller in self.seller_category_crowd_overrides_map:
            self.seller_category_map[transaction.seller] = \
                self.seller_category_crowd_overrides_map[transaction.seller].peek_min()
            return self.seller_category_map[transaction.seller]
        return None
```

Implementasi transaction:

```python
class Transaction(object):

    def __init__(self, created_at, seller, amount):
        self.created_at = created_at
        self.seller = seller
        self.amount = amount
```

<a id="use-case-service-recommends-a-budget"></a>

### Use case: Layanan merekomendasikan anggaran

Sebagai awal, kita bisa memakai templat anggaran umum yang mengalokasikan jumlah per kategori berdasarkan tingkat pendapatan. Dengan pendekatan ini, kita tidak perlu menyimpan 100 juta item anggaran yang disebutkan di constraint, tetapi hanya yang diganti pengguna. Jika pengguna mengganti kategori anggaran, penggantian itu bisa kita simpan di `TABLE budget_overrides`.

```python
class Budget(object):

    def __init__(self, income):
        self.income = income
        self.categories_to_budget_map = self.create_budget_template()

    def create_budget_template(self):
        return {
            DefaultCategories.HOUSING: self.income * .4,
            DefaultCategories.FOOD: self.income * .2,
            DefaultCategories.GAS: self.income * .1,
            DefaultCategories.SHOPPING: self.income * .2,
            ...
        }

    def override_category_budget(self, category, amount):
        self.categories_to_budget_map[category] = amount
```

Untuk **Budget Service**, kita bisa menjalankan query SQL pada tabel `transactions` untuk membuat tabel agregat `monthly_spending`. Tabel `monthly_spending` kemungkinan punya jauh lebih sedikit baris daripada total 5 miliar transaksi, karena pengguna biasanya punya banyak transaksi per bulan.

Sebagai alternatif, kita bisa menjalankan job **MapReduce** pada berkas transaksi mentah untuk:

* Mengategorikan setiap transaksi
* Menghitung total pengeluaran bulanan per kategori

Menjalankan analisis pada berkas transaksi bisa mengurangi beban database secara signifikan.

Kita bisa memanggil **Budget Service** untuk menjalankan ulang analisis jika pengguna memperbarui kategori.

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

Contoh format berkas log, dipisahkan tab:

```
user_id   timestamp   seller  amount
```

Implementasi **MapReduce**:

```python
class SpendingByCategory(MRJob):

    def __init__(self, categorizer):
        self.categorizer = categorizer
        self.current_year_month = calc_current_year_month()
        ...

    def calc_current_year_month(self):
        """Return the current year and month."""
        ...

    def extract_year_month(self, timestamp):
        """Return the year and month portions of the timestamp."""
        ...

    def handle_budget_notifications(self, key, total):
        """Call notification API if nearing or exceeded budget."""
        ...

    def mapper(self, _, line):
        """Parse each log line, extract and transform relevant lines.

        Argument line will be of the form:

        user_id   timestamp   seller  amount

        Using the categorizer to convert seller to category,
        emit key value pairs of the form:

        (user_id, 2016-01, shopping), 25
        (user_id, 2016-01, shopping), 100
        (user_id, 2016-01, gas), 50
        """
        user_id, timestamp, seller, amount = line.split('\t')
        category = self.categorizer.categorize(seller)
        period = self.extract_year_month(timestamp)
        if period == self.current_year_month:
            yield (user_id, period, category), amount

    def reducer(self, key, value):
        """Sum values for each key.

        (user_id, 2016-01, shopping), 125
        (user_id, 2016-01, gas), 50
        """
        total = sum(values)
        yield key, sum(values)
```
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

![Desain akhir Mint.com](../../../assets/diagrams/sdp_id_a17f30f093921f143d53.png)

<span class="diagram-caption" data-diagram="v5q57vu">Keterangan: Desain akhir Mint.com: Web Server memanggil Accounts API dan Read API. Accounts API menaruh job ke Queue yang diambil Transaction Extraction Service; layanan itu memakai Category Service dan Budget Service, sedangkan Budget Service memakai Notification Service untuk memberi tahu pengguna. Data tersimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store, dengan Memory Cache di jalur baca.</span>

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
* [Asynchronism](../../../README-id.md#asynchronism)
* [Consistency patterns](../../../README-id.md#consistency-patterns)
* [Availability patterns](../../../README-id.md#availability-patterns)

Kita tambahkan satu use case lagi: **Pengguna** mengakses ringkasan dan transaksi.

Sesi pengguna, statistik agregat per kategori, dan transaksi terbaru bisa ditaruh di **Memory Cache** seperti Redis atau Memcached.

* **Client** mengirim request baca ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
    * Konten statis bisa disajikan dari **Object Store** seperti S3, yang di-cache di **CDN**
* Server **Read API** melakukan hal berikut:
    * Mencari konten di **Memory Cache**
        * Jika url ada di **Memory Cache**, mengembalikan isi yang tersimpan di cache
        * Jika tidak
            * Jika url ada di **SQL Database**, mengambil isinya
                * Memperbarui **Memory Cache** dengan isi itu

Baca [Kapan cache diperbarui](../../../README-id.md#when-to-update-the-cache) untuk trade-off dan alternatifnya. Pendekatan di atas adalah [cache-aside](../../../README-id.md#cache-aside).

Daripada menyimpan tabel agregat `monthly_spending` di **SQL Database**, kita bisa membuat **Analytics Database** terpisah dengan solusi data warehouse seperti Amazon Redshift atau Google BigQuery.

Kita mungkin hanya ingin menyimpan data `transactions` satu bulan di database, dan menyimpan sisanya di data warehouse atau **Object Store**. **Object Store** seperti Amazon S3 bisa menangani constraint 250 GB konten baru per bulan dengan mudah.

Untuk menangani *rata-rata* 200 request baca per detik (lebih tinggi pada jam puncak), traffic konten populer sebaiknya dilayani **Memory Cache**, bukan database. **Memory Cache** juga berguna untuk menghadapi traffic yang tidak merata dan lonjakan traffic. **SQL Read Replica** seharusnya bisa menangani cache miss, selama replica tidak kewalahan mereplikasi penulisan.

*Rata-rata* 2.000 penulisan transaksi per detik (lebih tinggi pada jam puncak) mungkin berat untuk satu **SQL Write Master-Slave**. Kita mungkin perlu menerapkan pola SQL scaling tambahan:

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
