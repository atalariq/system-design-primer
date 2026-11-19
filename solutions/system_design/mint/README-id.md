---
layout: reader
lang: id
title: "Rancang Mint.com"
---

<a id="design-mintcom"></a>

# Rancang Mint.com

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

* **Pengguna** menghubungkan ke akun keuangan
* **Layanan** mengekstrak transaksi dari akun
    * Memperbarui setiap hari
    * Mengategorikan transaksi
        * Memungkinkan pengguna menimpa kategori secara manual
        * Tidak ada pengategorian ulang otomatis
    * Menganalisis pengeluaran bulanan, per kategori
* **Layanan** merekomendasikan anggaran
    * Memungkinkan pengguna menetapkan anggaran secara manual
    * Mengirim notifikasi saat mendekati atau melampaui anggaran
* **Layanan** memiliki high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* **Layanan** melakukan logging dan analytics tambahan

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

* Traffic tidak terdistribusi secara merata
* Pembaruan akun otomatis setiap hari hanya berlaku untuk pengguna yang aktif dalam 30 hari terakhir
* Menambah atau menghapus akun keuangan relatif jarang terjadi
* Notifikasi anggaran tidak perlu instan
* 10 juta pengguna
    * 10 kategori anggaran per pengguna = 100 juta item anggaran
    * Contoh kategori:
        * Housing = $1,000
        * Food = $200
        * Gas = $100
    * Seller digunakan untuk menentukan kategori transaksi
        * 50.000 seller
* 30 juta akun keuangan
* 5 miliar transaksi per bulan
* 500 juta request baca per bulan
* Rasio tulis:baca 10:1
    * Write-heavy, pengguna melakukan transaksi setiap hari, tetapi sedikit yang mengunjungi situs setiap hari

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* Ukuran per transaksi:
    * `user_id` - 8 bytes
    * `created_at` - 5 bytes
    * `seller` - 32 bytes
    * `amount` - 5 bytes
    * Total: ~50 bytes
* 250 GB konten transaksi baru per bulan
    * 50 bytes per transaksi * 5 miliar transaksi per bulan
    * 9 TB konten transaksi baru dalam 3 tahun
    * Asumsikan sebagian besar merupakan transaksi baru, bukan pembaruan transaksi yang sudah ada
* 2.000 transaksi per detik secara rata-rata
* 200 request baca per detik secara rata-rata

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi Mint.com](../../../assets/diagrams/sdp_id_93123bfb16cd645cf105.png)

<span class="diagram-caption" data-diagram="mint-step2">Keterangan: Desain awal Mint.com: Client memanggil Web Server, yang meneruskan permintaan ke Accounts API. Accounts API menaruh job ekstraksi ke Queue, lalu Transaction Extraction Service mengambilnya dan memakai Category Service, Budget Service, serta Notification Service. Data disimpan di satu SQL dan satu Object Store.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-user-connects-to-a-financial-account"></a>

### Use case: Pengguna menghubungkan ke akun keuangan

Kami dapat menyimpan info tentang 10 juta pengguna di [relational database](../../../README-id.md#relational-database-management-system-rdbms). Kita sebaiknya membahas [use case dan trade-off antara memilih SQL atau NoSQL](../../../README-id.md#sql-or-nosql).

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Accounts API**
* Server **Accounts API** memperbarui tabel `accounts` di **SQL Database** dengan info akun yang baru dimasukkan

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Tabel `accounts` bisa memiliki struktur berikut:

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

Kami akan membuat [index](../../../README-id.md#use-good-indices) pada `id`, `user_id `, dan `created_at` untuk mempercepat lookup (waktu logaritmik alih-alih memindai seluruh tabel) dan untuk menjaga data tetap di memori. Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>

Kami akan menggunakan [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

```
$ curl -X POST --data '{ "user_id": "foo", "account_url": "bar", \
    "account_login": "baz", "account_password": "qux" }' \
    https://mint.com/api/v1/account
```

Untuk komunikasi internal, kami dapat menggunakan [Remote Procedure Calls](../../../README-id.md#remote-procedure-call-rpc).

Berikutnya, layanan mengekstrak transaksi dari akun.

<a id="use-case-service-extracts-transactions-from-the-account"></a>

### Use case: Layanan mengekstrak transaksi dari akun

Kami ingin mengekstrak informasi dari akun dalam kasus-kasus berikut:

* Pengguna pertama kali menautkan akun
* Pengguna menyegarkan akun secara manual
* Secara otomatis setiap hari untuk pengguna yang aktif dalam 30 hari terakhir

Alur data:

* **Client** mengirim request ke **Web Server**
* **Web Server** meneruskan request ke server **Accounts API**
* Server **Accounts API** menempatkan job di **Queue** seperti [Amazon SQS](https://aws.amazon.com/sqs/) atau [RabbitMQ](https://www.rabbitmq.com/)
    * Ekstraksi transaksi bisa memakan waktu, kami mungkin ingin melakukannya [secara asinkron dengan queue](../../../README-id.md#asynchronism), meskipun ini menambah kompleksitas
* **Transaction Extraction Service** melakukan hal berikut:
    * Menarik dari **Queue** dan mengekstrak transaksi untuk akun tertentu dari institusi keuangan, menyimpan hasilnya sebagai file log mentah di **Object Store**
    * Menggunakan **Category Service** untuk mengategorikan setiap transaksi
    * Menggunakan **Budget Service** untuk menghitung agregat pengeluaran bulanan per kategori
        * **Budget Service** menggunakan **Notification Service** untuk memberi tahu pengguna jika mereka mendekati atau telah melampaui anggaran
    * Memperbarui tabel `transactions` di **SQL Database** dengan transaksi yang telah dikategorikan
    * Memperbarui tabel `monthly_spending` di **SQL Database** dengan agregat pengeluaran bulanan per kategori
    * Memberi tahu pengguna bahwa transaksi telah selesai melalui **Notification Service**:
        * Menggunakan **Queue** (tidak digambarkan) untuk mengirim notifikasi secara asinkron

Tabel `transactions` bisa memiliki struktur berikut:

```
id int NOT NULL AUTO_INCREMENT
created_at datetime NOT NULL
seller varchar(32) NOT NULL
amount decimal NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Kami akan membuat [index](../../../README-id.md#use-good-indices) pada `id`, `user_id `, dan `created_at`.

Tabel `monthly_spending` bisa memiliki struktur berikut:

```
id int NOT NULL AUTO_INCREMENT
month_year date NOT NULL
category varchar(32)
amount decimal NOT NULL
user_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

Kami akan membuat [index](../../../README-id.md#use-good-indices) pada `id` dan `user_id `.

#### Category service

Untuk **Category Service**, kami dapat mengisi kamus seller-ke-kategori dengan seller paling populer. Jika kami memperkirakan 50.000 seller dan memperkirakan setiap entri memakan kurang dari 255 bytes, kamus tersebut hanya akan memakan sekitar 12 MB memori.

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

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

Untuk seller yang awalnya tidak diisi dalam map, kami dapat menggunakan upaya crowdsourcing dengan mengevaluasi penimpaan kategori manual yang diberikan pengguna kami. Kami dapat menggunakan heap untuk lookup cepat penimpaan manual teratas per seller dalam waktu O(1).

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

Sebagai awal, kami dapat menggunakan template anggaran generik yang mengalokasikan jumlah per kategori berdasarkan tingkat pendapatan. Dengan pendekatan ini, kami tidak perlu menyimpan 100 juta item anggaran yang diidentifikasi dalam constraint, hanya item yang ditimpa pengguna. Jika pengguna menimpa kategori anggaran, kami dapat menyimpan penimpaan tersebut di `TABLE budget_overrides`.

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

Untuk **Budget Service**, kami berpotensi menjalankan query SQL pada tabel `transactions` untuk menghasilkan tabel agregat `monthly_spending`. Tabel `monthly_spending` kemungkinan memiliki jauh lebih sedikit baris daripada total 5 miliar transaksi, karena pengguna biasanya memiliki banyak transaksi per bulan.

Sebagai alternatif, kami dapat menjalankan job **MapReduce** pada file transaksi mentah untuk:

* Mengategorikan setiap transaksi
* Menghasilkan agregat pengeluaran bulanan per kategori

Menjalankan analisis pada file transaksi dapat secara signifikan mengurangi beban pada database.

Kami dapat memanggil **Budget Service** untuk menjalankan ulang analisis jika pengguna memperbarui suatu kategori.

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Contoh format file log, dipisahkan tab:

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

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

![Desain akhir Mint.com](../../../assets/diagrams/sdp_id_a17f30f093921f143d53.png)

<span class="diagram-caption" data-diagram="v5q57vu">Keterangan: Desain akhir Mint.com: Web Server memanggil Accounts API dan Read API. Accounts API menaruh job ke Queue yang diambil Transaction Extraction Service; layanan itu memakai Category Service dan Budget Service, sedangkan Budget Service memakai Notification Service untuk memberi tahu pengguna. Data tersimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store, dengan Memory Cache di jalur baca.</span>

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
* [Asynchronism](../../../README-id.md#asynchronism)
* [Consistency patterns](../../../README-id.md#consistency-patterns)
* [Availability patterns](../../../README-id.md#availability-patterns)

Kami akan menambahkan use case tambahan: **Pengguna** mengakses ringkasan dan transaksi.

Sesi pengguna, statistik agregat per kategori, dan transaksi terbaru dapat ditempatkan di **Memory Cache** seperti Redis atau Memcached.

* **Client** mengirim request baca ke **Web Server**
* **Web Server** meneruskan request ke server **Read API**
    * Konten statis dapat disajikan dari **Object Store** seperti S3, yang di-cache di **CDN**
* Server **Read API** melakukan hal berikut:
    * Memeriksa **Memory Cache** untuk konten tersebut
        * Jika url ada di **Memory Cache**, kembalikan konten yang di-cache
        * Jika tidak
            * Jika url ada di **SQL Database**, ambil kontennya
                * Perbarui **Memory Cache** dengan konten tersebut

Rujuk [Kapan memperbarui cache](../../../README-id.md#when-to-update-the-cache) untuk trade-off dan alternatif. Pendekatan di atas menjelaskan [cache-aside](../../../README-id.md#cache-aside).

Alih-alih menyimpan tabel agregat `monthly_spending` di **SQL Database**, kami dapat membuat **Analytics Database** terpisah menggunakan solusi data warehousing seperti Amazon Redshift atau Google BigQuery.

Kami mungkin hanya ingin menyimpan data `transactions` selama satu bulan di database, sementara sisanya disimpan di data warehouse atau di **Object Store**. **Object Store** seperti Amazon S3 dapat dengan nyaman menangani constraint 250 GB konten baru per bulan.

Untuk menangani 200 request baca *rata-rata* per detik (lebih tinggi pada puncak), traffic untuk konten populer sebaiknya ditangani oleh **Memory Cache** alih-alih database. **Memory Cache** juga berguna untuk menangani traffic yang tidak terdistribusi merata dan lonjakan traffic. **SQL Read Replica** sebaiknya dapat menangani cache miss, selama replica tidak terbebani oleh replikasi write.

2.000 write transaksi *rata-rata* per detik (lebih tinggi pada puncak) mungkin sulit bagi satu **SQL Write Master-Slave**. Kami mungkin perlu menerapkan pola SQL scaling tambahan:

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
