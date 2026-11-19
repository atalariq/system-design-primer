---
layout: reader
lang: id
title: "Rancang struktur data untuk jejaring sosial"
---

<a id="design-the-data-structures-for-a-social-network"></a>

# Rancang struktur data untuk jejaring sosial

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

* **Pengguna** mencari seseorang dan melihat jalur terpendek ke orang yang dicari
* **Layanan** memiliki high availability

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Nyatakan asumsi

* Traffic tidak terdistribusi secara merata
    * Beberapa pencarian lebih populer daripada yang lain, sementara yang lain hanya dijalankan sekali
* Data graph tidak akan muat di satu mesin
* Edge graph tidak berbobot
* 100 juta pengguna
* Rata-rata 50 teman per pengguna
* 1 miliar pencarian teman per bulan

Latih penggunaan sistem yang lebih tradisional - jangan gunakan solusi khusus graph seperti [GraphQL](http://graphql.org/) atau graph database seperti [Neo4j](https://neo4j.com/)

<a id="calculate-usage"></a>

#### Hitung penggunaan

**Klarifikasi dengan pewawancara Anda apakah Anda sebaiknya menjalankan perhitungan penggunaan back-of-the-envelope.**

* 5 miliar relasi pertemanan
    * 100 juta pengguna * rata-rata 50 teman per pengguna
* 400 request pencarian per detik

Panduan konversi praktis:

* 2,5 juta detik per bulan
* 1 request per detik = 2,5 juta request per bulan
* 40 request per detik = 100 juta request per bulan
* 400 request per detik = 1 miliar request per bulan
<a id="step-2-create-a-high-level-design"></a>

## Langkah 2: Buat desain tingkat tinggi

> Uraikan desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi struktur data jejaring sosial](../../../assets/diagrams/sdp_id_b099a33d602e32b624af.png)

<span class="diagram-caption" data-diagram="social-graph-step2">Keterangan: Desain awal jejaring sosial: Web Server meneruskan permintaan ke Search API, yang kemudian memanggil User Graph Service. User Graph Service memakai Lookup Service untuk menemukan Person Server yang menyimpan data orang tersebut.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Telusuri detail setiap komponen inti.

<a id="use-case-user-searches-for-someone-and-sees-the-shortest-path-to-the-searched-person"></a>

### Use case: Pengguna mencari seseorang dan melihat jalur terpendek ke orang yang dicari

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang diharapkan Anda tulis**.

Tanpa constraint jutaan pengguna (vertex) dan miliaran relasi pertemanan (edge), kami dapat menyelesaikan tugas jalur terpendek tanpa bobot ini dengan pendekatan BFS umum:

```python
class Graph(Graph):

    def shortest_path(self, source, dest):
        if source is None or dest is None:
            return None
        if source is dest:
            return [source.key]
        prev_node_keys = self._shortest_path(source, dest)
        if prev_node_keys is None:
            return None
        else:
            path_ids = [dest.key]
            prev_node_key = prev_node_keys[dest.key]
            while prev_node_key is not None:
                path_ids.append(prev_node_key)
                prev_node_key = prev_node_keys[prev_node_key]
            return path_ids[::-1]

    def _shortest_path(self, source, dest):
        queue = deque()
        queue.append(source)
        prev_node_keys = {source.key: None}
        source.visit_state = State.visited
        while queue:
            node = queue.popleft()
            if node is dest:
                return prev_node_keys
            prev_node = node
            for adj_node in node.adj_nodes.values():
                if adj_node.visit_state == State.unvisited:
                    queue.append(adj_node)
                    prev_node_keys[adj_node.key] = prev_node.key
                    adj_node.visit_state = State.visited
        return None
```

Kami tidak akan dapat memuat semua pengguna di mesin yang sama, kami perlu melakukan [shard](../../../README-id.md#sharding) pengguna ke beberapa **Person Server** dan mengaksesnya dengan **Lookup Service**.

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Search API**
* Server **Search API** meneruskan request ke **User Graph Service**
* **User Graph Service** melakukan hal berikut:
    * Menggunakan **Lookup Service** untuk menemukan **Person Server** tempat info pengguna saat ini disimpan
    * Menemukan **Person Server** yang sesuai untuk mengambil daftar `friend_ids` pengguna saat ini
    * Menjalankan pencarian BFS menggunakan pengguna saat ini sebagai `source` dan `friend_ids` pengguna saat ini sebagai id untuk setiap `adjacent_node`
    * Untuk mendapatkan `adjacent_node` dari id tertentu:
        * **User Graph Service** akan *kembali* perlu berkomunikasi dengan **Lookup Service** untuk menentukan **Person Server** mana yang menyimpan `adjacent_node` yang cocok dengan id tersebut (potensi optimasi)

**Klarifikasi dengan pewawancara Anda berapa banyak kode yang sebaiknya Anda tulis**.

**Catatan**: Penanganan error dikecualikan di bawah ini demi kesederhanaan. Tanyakan apakah Anda sebaiknya menulis penanganan error yang tepat.

Implementasi **Lookup Service**:

```python
class LookupService(object):

    def __init__(self):
        self.lookup = self._init_lookup()  # key: person_id, value: person_server

    def _init_lookup(self):
        ...

    def lookup_person_server(self, person_id):
        return self.lookup[person_id]
```

Implementasi **Person Server**:

```python
class PersonServer(object):

    def __init__(self):
        self.people = {}  # key: person_id, value: person

    def add_person(self, person):
        ...

    def people(self, ids):
        results = []
        for id in ids:
            if id in self.people:
                results.append(self.people[id])
        return results
```

Implementasi **Person**:

```python
class Person(object):

    def __init__(self, id, name, friend_ids):
        self.id = id
        self.name = name
        self.friend_ids = friend_ids
```

Implementasi **User Graph Service**:

```python
class UserGraphService(object):

    def __init__(self, lookup_service):
        self.lookup_service = lookup_service

    def person(self, person_id):
        person_server = self.lookup_service.lookup_person_server(person_id)
        return person_server.people([person_id])

    def shortest_path(self, source_key, dest_key):
        if source_key is None or dest_key is None:
            return None
        if source_key is dest_key:
            return [source_key]
        prev_node_keys = self._shortest_path(source_key, dest_key)
        if prev_node_keys is None:
            return None
        else:
            # Iterate through the path_ids backwards, starting at dest_key
            path_ids = [dest_key]
            prev_node_key = prev_node_keys[dest_key]
            while prev_node_key is not None:
                path_ids.append(prev_node_key)
                prev_node_key = prev_node_keys[prev_node_key]
            # Reverse the list since we iterated backwards
            return path_ids[::-1]

    def _shortest_path(self, source_key, dest_key, path):
        # Use the id to get the Person
        source = self.person(source_key)
        # Update our bfs queue
        queue = deque()
        queue.append(source)
        # prev_node_keys keeps track of each hop from
        # the source_key to the dest_key
        prev_node_keys = {source_key: None}
        # We'll use visited_ids to keep track of which nodes we've
        # visited, which can be different from a typical bfs where
        # this can be stored in the node itself
        visited_ids = set()
        visited_ids.add(source.id)
        while queue:
            node = queue.popleft()
            if node.key is dest_key:
                return prev_node_keys
            prev_node = node
            for friend_id in node.friend_ids:
                if friend_id not in visited_ids:
                    friend_node = self.person(friend_id)
                    queue.append(friend_node)
                    prev_node_keys[friend_id] = prev_node.key
                    visited_ids.add(friend_id)
        return None
```

Kami akan menggunakan [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

```
$ curl https://social.com/api/v1/friend_search?person_id=1234
```

Respons:

```
{
    "person_id": "100",
    "name": "foo",
    "link": "https://social.com/foo",
},
{
    "person_id": "53",
    "name": "bar",
    "link": "https://social.com/bar",
},
{
    "person_id": "1234",
    "name": "baz",
    "link": "https://social.com/baz",
},
```

Untuk komunikasi internal, kami dapat menggunakan [Remote Procedure Calls](../../../README-id.md#remote-procedure-call-rpc).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Identifikasi dan tangani bottleneck, dengan mempertimbangkan constraint.

![Desain struktur data jejaring sosial](../../../assets/diagrams/sdp_id_3ddaad49d0e6f990a850.png)

<span class="diagram-caption" data-diagram="cdcv5g7">Keterangan: Query API menerima permintaan dari Web Server dan memanggil User Graph Service. Layanan graf itu memakai Lookup Service untuk menemukan orang, Person Server untuk mengambil data orang, dan Memory Cache untuk mempercepat pembacaan hubungan.</span>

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

Untuk menangani constraint 400 request baca *rata-rata* per detik (lebih tinggi pada puncak), data orang dapat disajikan dari **Memory Cache** seperti Redis atau Memcached untuk mengurangi waktu respons dan mengurangi traffic ke layanan hilir. Ini bisa sangat berguna bagi orang yang melakukan beberapa pencarian berturut-turut dan bagi orang yang memiliki banyak koneksi. Membaca 1 MB secara berurutan dari memori membutuhkan sekitar 250 mikrodetik, sedangkan membaca dari SSD membutuhkan 4x lebih lama dan dari disk 80x lebih lama.<sup><a href=https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know>1</a></sup>

Berikut beberapa optimasi lebih lanjut:

* Simpan traversal BFS lengkap atau sebagian untuk mempercepat lookup berikutnya di **Memory Cache**
* Hitung secara batch saat offline lalu simpan traversal BFS lengkap atau sebagian untuk mempercepat lookup berikutnya di **NoSQL Database**
* Kurangi perpindahan antarmesin dengan menggabungkan lookup teman yang di-host pada **Person Server** yang sama
    * [Shard](../../../README-id.md#sharding) **Person Server** berdasarkan lokasi untuk lebih meningkatkan hal ini, karena teman umumnya tinggal lebih dekat satu sama lain
* Lakukan dua pencarian BFS pada saat yang sama, satu mulai dari sumber, dan satu dari tujuan, lalu gabungkan kedua jalur
* Mulai pencarian BFS dari orang dengan banyak teman, karena mereka lebih mungkin mengurangi jumlah [derajat pemisahan](https://en.wikipedia.org/wiki/Six_degrees_of_separation) antara pengguna saat ini dan target pencarian
* Tetapkan batas berdasarkan waktu atau jumlah hop sebelum menanyakan pengguna apakah mereka ingin melanjutkan pencarian, karena pencarian bisa memakan waktu cukup lama dalam beberapa kasus
* Gunakan **Graph Database** seperti [Neo4j](https://neo4j.com/) atau bahasa query khusus graph seperti [GraphQL](http://graphql.org/) (jika tidak ada constraint yang mencegah penggunaan **Graph Database**)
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
