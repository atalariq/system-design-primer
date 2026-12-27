---
layout: reader
lang: id
title: "Rancang fitur sales rank Amazon berdasarkan kategori"
---

<a id="design-amazons-sales-rank-by-category-feature"></a>

# Rancang fitur sales rank Amazon berdasarkan kategori

*Catatan: Dokumen ini langsung menautkan ke bagian terkait di [topik system design](../../../README-id.md#index-of-system-design-topics) supaya tidak ada pengulangan. Baca konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatifnya.*
<a id="step-1-outline-use-cases-and-constraints"></a>

## Langkah 1: Uraikan use case dan constraint

> Kumpulkan kebutuhan dan tentukan cakupan masalah.
> Ajukan pertanyaan untuk memperjelas use case dan constraint.
> Bahas asumsi.

Karena tidak ada pewawancara yang bisa menjawab pertanyaan klarifikasi, kita tentukan sendiri beberapa use case dan constraint.

<a id="use-cases"></a>

### Use case

<a id="well-scope-the-problem-to-handle-only-the-following-use-case"></a>

#### Batasi masalah hanya pada use case berikut

* **Layanan** menghitung produk terpopuler selama seminggu terakhir berdasarkan kategori
* **Pengguna** melihat produk terpopuler selama seminggu terakhir berdasarkan kategori
* **Layanan** punya high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* Situs e-commerce secara umum
    * Rancang komponen hanya untuk menghitung sales rank

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

* Traffic tidak tersebar merata
* Item bisa berada di beberapa kategori
* Item tidak bisa berpindah kategori
* Tidak ada subkategori, misalnya `foo/bar/baz`
* Hasil harus diperbarui setiap jam
    * Produk yang lebih populer mungkin perlu diperbarui lebih sering
* 10 juta produk
* 1000 kategori
* 1 miliar transaksi per bulan
* 100 miliar request baca per bulan
* Rasio baca banding tulis 100:1

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

* Ukuran per transaksi:
    * `created_at` - 5 byte
    * `product_id` - 8 byte
    * `category_id` - 4 byte
    * `seller_id` - 8 byte
    * `buyer_id` - 8 byte
    * `quantity` - 4 byte
    * `total_price` - 5 byte
    * Total: ~40 byte
* 40 GB konten transaksi baru per bulan
    * 40 byte per transaksi * 1 miliar transaksi per bulan
    * 1,44 TB konten transaksi baru dalam 3 tahun
    * Anggap sebagian besar adalah transaksi baru, bukan pembaruan transaksi yang sudah ada
* Rata-rata 400 transaksi per detik
* Rata-rata 40.000 request baca per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi sales rank](../../../assets/diagrams/sdp_id_e826f36a2e6f5b10a46c.png)

<span class="diagram-caption" data-diagram="sales-rank-step2">Keterangan: Desain awal fitur sales rank: Client memanggil Web Server, yang melayani Sales API dan Read API. Sales Rank Service menghitung peringkat; log penjualan mentah disimpan di Object Store, sedangkan hasil peringkat ditulis ke SQL.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-service-calculates-the-past-weeks-most-popular-products-by-category"></a>

### Use case: Layanan menghitung produk terpopuler selama seminggu terakhir berdasarkan kategori

Kita bisa menyimpan berkas log mentah server **Sales API** di **Object Store** terkelola seperti Amazon S3, daripada mengelola distributed file system sendiri.

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

Anggap contoh entri log-nya seperti berikut, dipisahkan tab:

```
timestamp   product_id  category_id    qty     total_price   seller_id    buyer_id
t1          product1    category1      2       20.00         1            1
t2          product1    category2      2       20.00         2            2
t2          product1    category2      1       10.00         2            3
t3          product2    category1      3        7.00         3            4
t4          product3    category2      7        2.00         4            5
t5          product4    category1      1        5.00         5            6
...
```

**Sales Rank Service** bisa memakai **MapReduce**, dengan berkas log server **Sales API** sebagai input, lalu menulis hasilnya ke tabel agregat `sales_rank` di **SQL Database**. Sebaiknya kita membahas [use case dan trade-off antara SQL dan NoSQL](../../../README-id.md#sql-or-nosql).

Kita akan memakai **MapReduce** multilangkah:

* **Langkah 1** - Ubah data menjadi `(category, product_id), sum(quantity)`
* **Langkah 2** - Lakukan distributed sort

```python
class SalesRanker(MRJob):

    def within_past_week(self, timestamp):
        """Return True if timestamp is within past week, False otherwise."""
        ...

    def mapper(self, _ line):
        """Parse each log line, extract and transform relevant lines.

        Emit key value pairs of the form:

        (category1, product1), 2
        (category2, product1), 2
        (category2, product1), 1
        (category1, product2), 3
        (category2, product3), 7
        (category1, product4), 1
        """
        timestamp, product_id, category_id, quantity, total_price, seller_id, \
            buyer_id = line.split('\t')
        if self.within_past_week(timestamp):
            yield (category_id, product_id), quantity

    def reducer(self, key, value):
        """Sum values for each key.

        (category1, product1), 2
        (category2, product1), 3
        (category1, product2), 3
        (category2, product3), 7
        (category1, product4), 1
        """
        yield key, sum(values)

    def mapper_sort(self, key, value):
        """Construct key to ensure proper sorting.

        Transform key and value to the form:

        (category1, 2), product1
        (category2, 3), product1
        (category1, 3), product2
        (category2, 7), product3
        (category1, 1), product4

        The shuffle/sort step of MapReduce will then do a
        distributed sort on the keys, resulting in:

        (category1, 1), product4
        (category1, 2), product1
        (category1, 3), product2
        (category2, 3), product1
        (category2, 7), product3
        """
        category_id, product_id = key
        quantity = value
        yield (category_id, quantity), product_id

    def reducer_identity(self, key, value):
        yield key, value

    def steps(self):
        """Run the map and reduce steps."""
        return [
            self.mr(mapper=self.mapper,
                    reducer=self.reducer),
            self.mr(mapper=self.mapper_sort,
                    reducer=self.reducer_identity),
        ]
```

Hasilnya adalah daftar terurut berikut, yang bisa kita sisipkan ke tabel `sales_rank`:

```
(category1, 1), product4
(category1, 2), product1
(category1, 3), product2
(category2, 3), product1
(category2, 7), product3
```

Struktur tabel `sales_rank` bisa seperti berikut:

```
id int NOT NULL AUTO_INCREMENT
category_id int NOT NULL
total_sold int NOT NULL
product_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(category_id) REFERENCES Categories(id)
FOREIGN KEY(product_id) REFERENCES Products(id)
```

Kita akan membuat [index](../../../README-id.md#use-good-indices) pada `id `, `category_id`, dan `product_id` untuk mempercepat lookup (waktu logaritmik, bukan memindai seluruh tabel) dan menjaga data tetap di memori. Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>

<a id="use-case-user-views-the-past-weeks-most-popular-products-by-category"></a>

### Use case: Pengguna melihat produk terpopuler selama seminggu terakhir berdasarkan kategori

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Read API**
* Server **Read API** membaca dari tabel `sales_rank` di **SQL Database**

Kita akan memakai [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

```
$ curl https://amazon.com/api/v1/popular?category_id=1234
```

Respons:

```
{
    "id": "100",
    "category_id": "1234",
    "total_sold": "100000",
    "product_id": "50",
},
{
    "id": "53",
    "category_id": "1234",
    "total_sold": "90000",
    "product_id": "200",
},
{
    "id": "75",
    "category_id": "1234",
    "total_sold": "80000",
    "product_id": "3",
},
```

Untuk komunikasi internal, kita bisa memakai [Remote Procedure Call](../../../README-id.md#remote-procedure-call-rpc).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

![Desain sales rank Amazon](../../../assets/diagrams/sdp_id_b8db8707b6e52e4b89ae.png)

<span class="diagram-caption" data-diagram="mzexp06">Keterangan: Desain akhir fitur sales rank: Web Server melayani Sales API dan Read API, dengan Sales Rank Service menghitung peringkat. Memory Cache mempercepat pembacaan, sedangkan data disimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store.</span>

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

**Analytics Database** bisa memakai solusi data warehouse seperti Amazon Redshift atau Google BigQuery.

Kita mungkin hanya ingin menyimpan data dari jangka waktu terbatas di database, dan menyimpan sisanya di data warehouse atau **Object Store**. **Object Store** seperti Amazon S3 bisa menangani constraint 40 GB konten baru per bulan dengan mudah.

Untuk menangani *rata-rata* 40.000 request baca per detik (lebih tinggi pada jam puncak), traffic konten populer (dan sales rank-nya) sebaiknya dilayani **Memory Cache**, bukan database. **Memory Cache** juga berguna untuk menghadapi traffic yang tidak merata dan lonjakan traffic. Dengan volume baca sebesar itu, **SQL Read Replica** mungkin tidak sanggup menangani cache miss. Kemungkinan besar kita perlu menerapkan pola SQL scaling tambahan.

*Rata-rata* 400 penulisan per detik (lebih tinggi pada jam puncak) mungkin berat untuk satu **SQL Write Master-Slave**, sehingga teknik scaling tambahan juga diperlukan.

Pola SQL scaling antara lain:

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
