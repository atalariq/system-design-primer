---
layout: reader
lang: id
title: "Rancang key-value cache untuk menyimpan hasil query web server terbaru"
---

<a id="design-a-key-value-cache-to-save-the-results-of-the-most-recent-web-server-queries"></a>

# Rancang key-value cache untuk menyimpan hasil query web server terbaru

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

* **Pengguna** mengirim request pencarian yang menghasilkan cache hit
* **Pengguna** mengirim request pencarian yang menghasilkan cache miss
* **Layanan** punya high availability

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

* Traffic tidak tersebar merata
    * Query populer seharusnya hampir selalu ada di cache
    * Perlu ditentukan cara membuat entri kedaluwarsa/memperbaruinya
* Melayani dari cache memerlukan lookup yang cepat
* Latency antarmesin rendah
* Memori di cache terbatas
    * Perlu ditentukan apa yang dipertahankan/dihapus
    * Jutaan query perlu disimpan di cache
* 10 juta pengguna
* 10 miliar query per bulan

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

* Cache menyimpan daftar terurut berisi key: query, value: hasil
    * `query` - 50 byte
    * `title` - 20 byte
    * `snippet` - 200 byte
    * Total: 270 byte
* 2,7 TB data cache per bulan jika semua dari 10 miliar query itu unik dan semuanya disimpan
    * 270 byte per pencarian * 10 miliar pencarian per bulan
    * Asumsinya memori terbatas, jadi perlu ditentukan cara membuat isi cache kedaluwarsa
* 4.000 request per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi key-value store](../../../assets/diagrams/sdp_id_2c037135cc611650a12f.png)

<span class="diagram-caption" data-diagram="query-cache-step2">Keterangan: Desain awal key-value store: Client memanggil Web Server, yang meneruskan ke Query API. Query API memeriksa Memory Cache lebih dahulu; bila terjadi cache miss, Reverse Index Service mencari dokumen dan Document Service mengembalikan judul serta snippet-nya.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-user-sends-a-request-resulting-in-a-cache-hit"></a>

### Use case: Pengguna mengirim request yang menghasilkan cache hit

Query populer bisa dilayani dari **Memory Cache** seperti Redis atau Memcached untuk mengurangi latency baca dan mencegah **Reverse Index Service** serta **Document Service** kelebihan beban. Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>

Karena kapasitas cache terbatas, kita akan memakai pendekatan least recently used (LRU) untuk membuang entri lama.

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Query API**
* Server **Query API** melakukan hal berikut:
    * Melakukan parsing pada query
        * Menghapus markup
        * Memecah teks menjadi beberapa istilah
        * Memperbaiki typo
        * Menormalisasi kapitalisasi
        * Mengubah query supaya memakai operasi boolean
    * Mencari konten yang cocok dengan query di **Memory Cache**
        * Jika ada hit di **Memory Cache**, **Memory Cache** melakukan hal berikut:
            * Memindahkan posisi entri itu ke depan daftar LRU
            * Mengembalikan isi yang tersimpan di cache
        * Jika tidak, **Query API** melakukan hal berikut:
            * Memakai **Reverse Index Service** untuk mencari dokumen yang cocok dengan query
                * **Reverse Index Service** memeringkat hasil yang cocok dan mengembalikan yang teratas
            * Memakai **Document Service** untuk mengembalikan judul dan snippet
            * Memperbarui **Memory Cache** dengan isi itu dan menaruh entrinya di depan daftar LRU

<a id="cache-implementation"></a>

#### Implementasi cache

Cache bisa memakai doubly-linked list: item baru ditambahkan di head, sedangkan item yang akan dibuang diambil dari tail. Kita akan memakai hash table supaya lookup ke setiap node linked list cepat.

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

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

#### Kapan cache diperbarui

Cache sebaiknya diperbarui ketika:

* Isi halaman berubah
* Halaman dihapus atau halaman baru ditambahkan
* Peringkat halaman berubah

Cara paling sederhana untuk menangani kasus ini adalah menetapkan batas waktu maksimum sebuah entri boleh berada di cache sebelum diperbarui, yang biasa disebut time to live (TTL).

Baca [Kapan cache diperbarui](../../../README-id.md#when-to-update-the-cache) untuk trade-off dan alternatifnya. Pendekatan di atas adalah [cache-aside](../../../README-id.md#cache-aside).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

![Desain key-value store untuk search engine](../../../assets/diagrams/sdp_id_0add63466555e5b378d5.png)

<span class="diagram-caption" data-diagram="4j99mhe">Keterangan: Client melakukan lookup DNS, lalu request masuk lewat Load Balancer dan Web Server ke Query API. Query API memakai Memory Cache dan meneruskan pencarian ke Reverse Index Service serta Document Service. Reverse Index Service mengembalikan daftar dokumen yang cocok, lalu Document Service menyusun isi dokumen itu.</span>

**Penting: Jangan langsung melompat dari desain awal ke desain akhir!**

Jelaskan bahwa Anda akan 1) melakukan **Benchmark/Load Test**, 2) melakukan **Profiling** untuk menemukan bottleneck, 3) mengatasi bottleneck sambil mengevaluasi alternatif dan trade-off, lalu 4) mengulanginya. Lihat [Rancang sistem yang bisa menangani jutaan pengguna di AWS](../scaling_aws/README-id.md) sebagai contoh cara melakukan scaling desain awal secara iteratif.

Penting untuk membahas bottleneck yang mungkin muncul di desain awal dan cara mengatasinya satu per satu. Misalnya, masalah apa yang teratasi dengan menambahkan **Load Balancer** dan beberapa **Web Server**? **CDN**? **Master-Slave Replica**? Apa alternatif dan **Trade-Off** masing-masing?

Kita akan menambahkan beberapa komponen untuk melengkapi desain dan mengatasi masalah scalability. Load balancer internal tidak ditampilkan supaya diagram tetap sederhana.

*Supaya pembahasan tidak berulang*, baca [topik system design](../../../README-id.md#index-of-system-design-topics) berikut untuk poin pembahasan utama, trade-off, dan alternatifnya:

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

Untuk menangani beban request yang berat dan kebutuhan memori yang besar, kita akan melakukan horizontal scaling. Ada tiga pilihan utama untuk menyimpan data di cluster **Memory Cache**:

* **Setiap mesin di cluster cache punya cache sendiri** - Sederhana, tetapi cache hit rate-nya kemungkinan besar rendah.
* **Setiap mesin di cluster cache punya salinan cache** - Sederhana, tetapi pemakaian memorinya tidak efisien.
* **Cache di-[shard](../../../README-id.md#sharding) ke semua mesin di cluster cache** - Lebih kompleks, tetapi kemungkinan besar ini pilihan terbaik. Kita bisa memakai hashing untuk menentukan mesin mana yang mungkin menyimpan hasil sebuah query dengan `machine = hash(query)`. Kemungkinan besar kita perlu memakai [consistent hashing](../../../README-id.md#under-development). <a id="additional-talking-points"></a>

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
