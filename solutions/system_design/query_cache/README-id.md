---
layout: reader
lang: id
title: "Rancang key-value cache untuk menyimpan hasil query web server terbaru"
---

<a id="design-a-key-value-cache-to-save-the-results-of-the-most-recent-web-server-queries"></a>

# Rancang key-value cache untuk menyimpan hasil query web server terbaru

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

* **Pengguna** mengirim request pencarian yang menghasilkan cache hit
* **Pengguna** mengirim request pencarian yang menghasilkan cache miss
* **Layanan** memiliki high availability

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

* Traffic tidak terdistribusi secara merata
    * Query populer seharusnya hampir selalu ada di cache
    * Perlu menentukan cara kedaluwarsa/refresh
* Penyajian dari cache memerlukan lookup cepat
* Latency rendah antarmesin
* Memori terbatas di cache
    * Perlu menentukan apa yang disimpan/dihapus
    * Perlu meng-cache jutaan query
* 10 juta pengguna
* 10 miliar query per bulan

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* Cache menyimpan daftar terurut key: query, value: results
    * `query` - 50 bytes
    * `title` - 20 bytes
    * `snippet` - 200 bytes
    * Total: 270 bytes
* 2,7 TB data cache per bulan jika semua 10 miliar query unik dan semuanya disimpan
    * 270 bytes per pencarian * 10 miliar pencarian per bulan
    * Asumsi menyatakan memori terbatas, perlu menentukan cara membuat konten kedaluwarsa
* 4.000 request per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi key-value store](../../../assets/diagrams/sdp_id_2c037135cc611650a12f.png)

<span class="diagram-caption" data-diagram="query-cache-step2">Keterangan: Desain awal key-value store: Client memanggil Web Server, yang meneruskan ke Query API. Query API memeriksa Memory Cache lebih dahulu; bila terjadi cache miss, Reverse Index Service mencari dokumen dan Document Service mengembalikan judul serta snippet-nya.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-user-sends-a-request-resulting-in-a-cache-hit"></a>

### Use case: Pengguna mengirim request yang menghasilkan cache hit

Query populer dapat disajikan dari **Memory Cache** seperti Redis atau Memcached untuk mengurangi latency baca dan menghindari overload pada **Reverse Index Service** dan **Document Service**. Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>

Karena cache memiliki kapasitas terbatas, kami akan menggunakan pendekatan least recently used (LRU) untuk membuat entri lama kedaluwarsa.

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Query API**
* Server **Query API** melakukan hal berikut:
    * Mengurai query
        * Menghapus markup
        * Memecah teks menjadi term
        * Memperbaiki typo
        * Menormalisasi kapitalisasi
        * Mengonversi query agar menggunakan operasi boolean
    * Memeriksa **Memory Cache** untuk konten yang cocok dengan query
        * Jika ada hit di **Memory Cache**, **Memory Cache** melakukan hal berikut:
            * Memperbarui posisi entri yang di-cache ke depan daftar LRU
            * Mengembalikan konten yang di-cache
        * Jika tidak, **Query API** melakukan hal berikut:
            * Menggunakan **Reverse Index Service** untuk mencari dokumen yang cocok dengan query
                * **Reverse Index Service** memberi peringkat hasil yang cocok dan mengembalikan yang teratas
            * Menggunakan **Document Service** untuk mengembalikan title dan snippet
            * Memperbarui **Memory Cache** dengan konten tersebut, menempatkan entri di depan daftar LRU

<a id="cache-implementation"></a>

#### Implementasi cache

Cache dapat menggunakan doubly-linked list: item baru akan ditambahkan ke head sementara item yang akan kedaluwarsa dihapus dari tail. Kami akan menggunakan hash table untuk lookup cepat ke setiap node linked list.

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Implementasi **Query API Server**:

```python
class QueryApi(object):

    def __init__(self, memory_cache, reverse_index_service):
        self.memory_cache = memory_cache
        self.reverse_index_service = reverse_index_service

    def parse_query(self, query):
        """Remove markup, break text into terms, deal with typos,
        normalize capitalization, convert to use boolean operations.
        """
        ...

    def process_query(self, query):
        query = self.parse_query(query)
        results = self.memory_cache.get(query)
        if results is None:
            results = self.reverse_index_service.process_search(query)
            self.memory_cache.set(query, results)
        return results
```

Implementasi **Node**:

```python
class Node(object):

    def __init__(self, query, results):
        self.query = query
        self.results = results
```

Implementasi **LinkedList**:

```python
class LinkedList(object):

    def __init__(self):
        self.head = None
        self.tail = None

    def move_to_front(self, node):
        ...

    def append_to_front(self, node):
        ...

    def remove_from_tail(self):
        ...
```

Implementasi **Cache**:

```python
class Cache(object):

    def __init__(self, MAX_SIZE):
        self.MAX_SIZE = MAX_SIZE
        self.size = 0
        self.lookup = {}  # key: query, value: node
        self.linked_list = LinkedList()

    def get(self, query)
        """Get the stored query result from the cache.

        Accessing a node updates its position to the front of the LRU list.
        """
        node = self.lookup[query]
        if node is None:
            return None
        self.linked_list.move_to_front(node)
        return node.results

    def set(self, results, query):
        """Set the result for the given query key in the cache.

        When updating an entry, updates its position to the front of the LRU list.
        If the entry is new and the cache is at capacity, removes the oldest entry
        before the new entry is added.
        """
        node = self.lookup[query]
        if node is not None:
            # Key exists in cache, update the value
            node.results = results
            self.linked_list.move_to_front(node)
        else:
            # Key does not exist in cache
            if self.size == self.MAX_SIZE:
                # Remove the oldest entry from the linked list and lookup
                self.lookup.pop(self.linked_list.tail.query, None)
                self.linked_list.remove_from_tail()
            else:
                self.size += 1
            # Add the new key and value
            new_node = Node(query, results)
            self.linked_list.append_to_front(new_node)
            self.lookup[query] = new_node
```

<a id="when-to-update-the-cache"></a>

#### Kapan memperbarui cache

Cache sebaiknya diperbarui ketika:

* Konten halaman berubah
* Halaman dihapus atau halaman baru ditambahkan
* Peringkat halaman berubah

Cara paling langsung untuk menangani kasus-kasus ini adalah dengan menetapkan waktu maksimum suatu entri yang di-cache dapat berada di cache sebelum diperbarui, biasanya disebut time to live (TTL).

Rujuk [Kapan memperbarui cache](../../../README-id.md#when-to-update-the-cache) untuk trade-off dan alternatif. Pendekatan di atas menjelaskan [cache-aside](../../../README-id.md#cache-aside).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

![Desain key-value store untuk search engine](../../../assets/diagrams/sdp_id_0add63466555e5b378d5.png)

<span class="diagram-caption" data-diagram="4j99mhe">Keterangan: Client melakukan lookup DNS, lalu permintaan masuk lewat Load Balancer dan Web Server ke Query API. Query API memakai Memory Cache dan meneruskan pencarian ke Reverse Index Service serta Document Service. Reverse Index Service mengembalikan daftar dokumen yang cocok, lalu Document Service menyusun isi dokumen itu.</span>

**Penting: Jangan langsung melompat ke desain final dari desain awal!**

Nyatakan bahwa Anda akan 1) **Benchmark/Load Test**, 2) **Profile** untuk mencari bottleneck, 3) menangani bottleneck sambil mengevaluasi alternatif dan trade-off, dan 4) mengulanginya. Lihat [Merancang sistem yang melakukan scaling ke jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

Penting untuk membahas bottleneck apa yang mungkin Anda temui dengan desain awal dan bagaimana Anda mungkin menangani masing-masingnya. Misalnya, masalah apa yang ditangani dengan menambahkan **Load Balancer** dengan beberapa **Web Server**? **CDN**? **Master-Slave Replica**? Apa alternatif dan **Trade-Off** untuk masing-masing?

Kami akan memperkenalkan beberapa komponen untuk melengkapi desain dan menangani masalah scalability. Load balancer internal tidak ditampilkan untuk mengurangi kerumitan.

*Untuk menghindari pengulangan pembahasan*, rujuk [topik system design](../../../README-id.md#index-of-system-design-topics) berikut untuk poin pembahasan utama, trade-off, dan alternatif:

* [DNS](../../../README-id.md#domain-name-system)
* [Load balancer](../../../README-id.md#load-balancer)
* [Horizontal scaling](../../../README-id.md#horizontal-scaling)
* [Web server (reverse proxy)](../../../README-id.md#reverse-proxy-web-server)
* [API server (application layer)](../../../README-id.md#application-layer)
* [Cache](../../../README-id.md#cache)
* [Consistency patterns](../../../README-id.md#consistency-patterns)
* [Availability patterns](../../../README-id.md#availability-patterns)

<a id="expanding-the-memory-cache-to-many-machines"></a>

### Memperluas Memory Cache ke banyak mesin

Untuk menangani beban request yang berat dan jumlah memori besar yang dibutuhkan, kami akan melakukan horizontal scaling. Kami memiliki tiga opsi utama untuk menyimpan data pada cluster **Memory Cache** kami:

* **Setiap mesin di cache cluster memiliki cache sendiri** - Sederhana, meskipun kemungkinan menghasilkan cache hit rate yang rendah.
* **Setiap mesin di cache cluster memiliki salinan cache** - Sederhana, meskipun penggunaan memorinya tidak efisien.
* **Cache di-[shard](../../../README-id.md#sharding) ke semua mesin di cache cluster** - Lebih kompleks, meskipun kemungkinan merupakan opsi terbaik. Kami dapat menggunakan hashing untuk menentukan mesin mana yang mungkin memiliki hasil cache suatu query dengan `machine = hash(query)`. Kami kemungkinan ingin menggunakan [consistent hashing](../../../README-id.md#under-development).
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
