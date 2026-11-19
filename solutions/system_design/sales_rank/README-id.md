---
layout: reader
lang: id
title: "Rancang fitur sales rank Amazon berdasarkan kategori"
---

<a id="design-amazons-sales-rank-by-category-feature"></a>

# Rancang fitur sales rank Amazon berdasarkan kategori

*Catatan: Dokumen ini menautkan langsung ke area relevan yang ada di [topik system design](../../../README-id.md#index-of-system-design-topics) untuk menghindari duplikasi. Rujuk konten yang ditautkan untuk poin pembahasan umum, trade-off, dan alternatif.*
<a id="step-1-outline-use-cases-and-constraints"></a>

## Langkah 1: Uraikan use case dan constraint

> Kumpulkan kebutuhan dan tentukan cakupan masalah.
> Ajukan pertanyaan untuk memperjelas use case dan constraint.
> Bahas asumsi.

Tanpa pewawancara untuk menjawab pertanyaan klarifikasi, kami akan mendefinisikan beberapa use case dan constraint.

<a id="use-cases"></a>

### Use case

<a id="well-scope-the-problem-to-handle-only-the-following-use-case"></a>

#### Kami membatasi masalah hanya untuk menangani use case berikut

* **Layanan** menghitung produk paling populer selama seminggu terakhir per kategori
* **Pengguna** melihat produk paling populer selama seminggu terakhir per kategori
* **Layanan** memiliki high availability

<a id="out-of-scope"></a>

#### Di luar cakupan

* Situs e-commerce secara umum
    * Hanya merancang komponen untuk menghitung sales rank

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

* Traffic tidak terdistribusi secara merata
* Item dapat berada di beberapa kategori
* Item tidak dapat berpindah kategori
* Tidak ada subkategori, yaitu `foo/bar/baz`
* Hasil harus diperbarui setiap jam
    * Produk yang lebih populer mungkin perlu diperbarui lebih sering
* 10 juta produk
* 1000 kategori
* 1 miliar transaksi per bulan
* 100 miliar request baca per bulan
* Rasio baca:tulis 100:1

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* Ukuran per transaksi:
    * `created_at` - 5 bytes
    * `product_id` - 8 bytes
    * `category_id` - 4 bytes
    * `seller_id` - 8 bytes
    * `buyer_id` - 8 bytes
    * `quantity` - 4 bytes
    * `total_price` - 5 bytes
    * Total: ~40 bytes
* 40 GB konten transaksi baru per bulan
    * 40 bytes per transaksi * 1 miliar transaksi per bulan
    * 1,44 TB konten transaksi baru dalam 3 tahun
    * Asumsikan sebagian besar merupakan transaksi baru, bukan pembaruan transaksi yang sudah ada
* 400 transaksi per detik secara rata-rata
* 40.000 request baca per detik secara rata-rata

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi peringkat penjualan](../../../assets/diagrams/sdp_id_e826f36a2e6f5b10a46c.png)

<span class="diagram-caption" data-diagram="sales-rank-step2">Keterangan: Desain awal fitur peringkat penjualan: Client memanggil Web Server, yang melayani Sales API dan Read API. Sales Rank Service menghitung peringkat; log penjualan mentah disimpan di Object Store, sedangkan hasil peringkat ditulis ke SQL.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-service-calculates-the-past-weeks-most-popular-products-by-category"></a>

### Use case: Layanan menghitung produk paling populer selama seminggu terakhir per kategori

Kami dapat menyimpan file log server **Sales API** mentah di **Object Store** terkelola seperti Amazon S3, alih-alih mengelola sistem berkas terdistribusi sendiri.

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Kami akan mengasumsikan ini contoh entri log, dipisahkan tab:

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

**Sales Rank Service** dapat menggunakan **MapReduce**, dengan file log server **Sales API** sebagai input dan menulis hasilnya ke tabel agregat `sales_rank` di **SQL Database**. Kita sebaiknya membahas [use case dan trade-off antara memilih SQL atau NoSQL](../../../README-id.md#sql-or-nosql).

Kami akan menggunakan **MapReduce** multi-langkah:

* **Langkah 1** - Transformasikan data menjadi `(category, product_id), sum(quantity)`
* **Langkah 2** - Lakukan pengurutan terdistribusi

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

Hasilnya adalah daftar terurut berikut, yang dapat kami masukkan ke tabel `sales_rank`:

```
(category1, 1), product4
(category1, 2), product1
(category1, 3), product2
(category2, 3), product1
(category2, 7), product3
```

Tabel `sales_rank` bisa memiliki struktur berikut:

```
id int NOT NULL AUTO_INCREMENT
category_id int NOT NULL
total_sold int NOT NULL
product_id int NOT NULL
PRIMARY KEY(id)
FOREIGN KEY(category_id) REFERENCES Categories(id)
FOREIGN KEY(product_id) REFERENCES Products(id)
```

Kami akan membuat [index](../../../README-id.md#use-good-indices) pada `id `, `category_id`, dan `product_id` untuk mempercepat lookup (waktu logaritmik alih-alih memindai seluruh tabel) dan untuk menjaga data tetap di memori. Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>

<a id="use-case-user-views-the-past-weeks-most-popular-products-by-category"></a>

### Use case: Pengguna melihat produk paling populer selama seminggu terakhir per kategori

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Read API**
* Server **Read API** membaca dari tabel `sales_rank` di **SQL Database**

Kami akan menggunakan [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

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

Untuk komunikasi internal, kami dapat menggunakan [Remote Procedure Calls](../../../README-id.md#remote-procedure-call-rpc).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

![Desain peringkat penjualan Amazon](../../../assets/diagrams/sdp_id_b8db8707b6e52e4b89ae.png)

<span class="diagram-caption" data-diagram="mzexp06">Keterangan: Desain akhir fitur peringkat penjualan: Web Server melayani Sales API dan Read API, dengan Sales Rank Service menghitung peringkat. Memory Cache mempercepat pembacaan, sedangkan data disimpan di SQL Write Master-Slave, SQL Read Replicas, dan Object Store.</span>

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

**Analytics Database** dapat menggunakan solusi data warehousing seperti Amazon Redshift atau Google BigQuery.

Kami mungkin hanya ingin menyimpan data untuk periode waktu terbatas di database, sementara sisanya disimpan di data warehouse atau di **Object Store**. **Object Store** seperti Amazon S3 dapat dengan nyaman menangani constraint 40 GB konten baru per bulan.

Untuk menangani 40.000 request baca *rata-rata* per detik (lebih tinggi pada puncak), traffic untuk konten populer (dan sales rank-nya) sebaiknya ditangani oleh **Memory Cache** alih-alih database. **Memory Cache** juga berguna untuk menangani traffic yang tidak terdistribusi merata dan lonjakan traffic. Dengan volume baca yang besar, **SQL Read Replica** mungkin tidak dapat menangani cache miss. Kami kemungkinan perlu menerapkan pola SQL scaling tambahan.

400 write *rata-rata* per detik (lebih tinggi pada puncak) mungkin sulit bagi satu **SQL Write Master-Slave**, yang juga menunjukkan perlunya teknik scaling tambahan.

Pola SQL scaling meliputi:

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
