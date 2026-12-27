---
layout: reader
lang: id
title: "Rancang struktur data untuk jejaring sosial"
---

<a id="design-the-data-structures-for-a-social-network"></a>

# Rancang struktur data untuk jejaring sosial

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

* **Pengguna** mencari seseorang dan melihat jalur terpendek ke orang yang dicari
* **Layanan** punya high availability

<a id="constraints-and-assumptions"></a>

### Constraint dan asumsi

<a id="state-assumptions"></a>

#### Tetapkan asumsi

* Traffic tidak tersebar merata
    * Beberapa pencarian lebih populer daripada yang lain, sedangkan sebagian hanya dijalankan sekali
* Data graph tidak akan muat di satu mesin
* Edge pada graph tidak berbobot
* 100 juta pengguna
* Rata-rata 50 teman per pengguna
* 1 miliar pencarian teman per bulan

Berlatihlah dengan sistem yang lebih tradisional - jangan memakai solusi khusus graph seperti [GraphQL](http://graphql.org/) atau graph database seperti [Neo4j](https://neo4j.com/)

<a id="calculate-usage"></a>

#### Hitung pemakaian

**Tanyakan kepada pewawancara apakah Anda perlu membuat perkiraan kasar (back-of-the-envelope) untuk pemakaian.**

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

> Buat garis besar desain tingkat tinggi dengan semua komponen penting.

![Desain tingkat tinggi struktur data jejaring sosial](../../../assets/diagrams/sdp_id_b099a33d602e32b624af.png)

<span class="diagram-caption" data-diagram="social-graph-step2">Keterangan: Desain awal jejaring sosial: Web Server meneruskan request ke Search API, yang kemudian memanggil User Graph Service. User Graph Service memakai Lookup Service untuk menemukan Person Server yang menyimpan data orang tersebut.</span>
<a id="step-3-design-core-components"></a>

## Langkah 3: Rancang komponen inti

> Bahas detail setiap komponen inti.

<a id="use-case-user-searches-for-someone-and-sees-the-shortest-path-to-the-searched-person"></a>

### Use case: Pengguna mencari seseorang dan melihat jalur terpendek ke orang yang dicari

**Tanyakan kepada pewawancara berapa banyak kode yang perlu Anda tulis**.

Tanpa constraint berupa jutaan pengguna (vertex) dan miliaran hubungan pertemanan (edge), kita bisa menyelesaikan masalah jalur terpendek tanpa bobot ini dengan pendekatan BFS umum:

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

Semua pengguna tidak akan muat di mesin yang sama, jadi kita perlu men-[shard](../../../README-id.md#sharding) pengguna ke beberapa **Person Server** dan mengaksesnya lewat **Lookup Service**.

* **Client** mengirim request ke **Web Server**, yang berjalan sebagai [reverse proxy](../../../README-id.md#reverse-proxy-web-server)
* **Web Server** meneruskan request ke server **Search API**
* Server **Search API** meneruskan request ke **User Graph Service**
* **User Graph Service** melakukan hal berikut:
    * Memakai **Lookup Service** untuk mencari **Person Server** tempat info pengguna saat ini disimpan
    * Menghubungi **Person Server** yang sesuai untuk mengambil daftar `friend_ids` pengguna saat ini
    * Menjalankan pencarian BFS dengan pengguna saat ini sebagai `source` dan `friend_ids` miliknya sebagai id untuk setiap `adjacent_node`
    * Untuk memperoleh `adjacent_node` dari id tertentu:
        * **User Graph Service** perlu *kembali* berkomunikasi dengan **Lookup Service** untuk menentukan **Person Server** mana yang menyimpan `adjacent_node` dengan id itu (ini berpotensi dioptimalkan)

**Tanyakan kepada pewawancara berapa banyak kode yang sebaiknya Anda tulis**.

**Catatan**: Penanganan error tidak disertakan di bawah ini demi kesederhanaan. Tanyakan apakah Anda perlu menulis penanganan error yang layak.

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

Kita akan memakai [**REST API**](../../../README-id.md#representational-state-transfer-rest) publik:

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

Untuk komunikasi internal, kita bisa memakai [Remote Procedure Call](../../../README-id.md#remote-procedure-call-rpc).
<a id="step-4-scale-the-design"></a>

## Langkah 4: Lakukan scaling pada desain

> Temukan dan atasi bottleneck berdasarkan constraint yang ada.

![Desain struktur data jejaring sosial](../../../assets/diagrams/sdp_id_3ddaad49d0e6f990a850.png)

<span class="diagram-caption" data-diagram="cdcv5g7">Keterangan: Query API menerima request dari Web Server dan memanggil User Graph Service. Layanan graph itu memakai Lookup Service untuk menemukan orang, Person Server untuk mengambil data orang, dan Memory Cache untuk mempercepat pembacaan hubungan.</span>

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

Untuk memenuhi constraint *rata-rata* 400 request baca per detik (lebih tinggi pada jam puncak), data orang bisa dilayani dari **Memory Cache** seperti Redis atau Memcached untuk mengurangi waktu respons dan traffic ke layanan downstream. Ini terutama berguna untuk orang yang melakukan beberapa pencarian berturut-turut dan orang yang punya banyak koneksi. Membaca 1 MB secara berurutan dari memori perlu sekitar 250 mikrodetik, sedangkan dari SSD 4x lebih lama dan dari disk 80x lebih lama.<sup><a href="https://github.com/donnemartin/system-design-primer#latency-numbers-every-programmer-should-know">1</a></sup>

Berikut optimasi lebih lanjut:

* Simpan traversal BFS lengkap atau sebagian di **Memory Cache** untuk mempercepat lookup berikutnya
* Lakukan komputasi batch secara offline, lalu simpan traversal BFS lengkap atau sebagian di **NoSQL Database** untuk mempercepat lookup berikutnya
* Kurangi perpindahan antarmesin dengan menggabungkan lookup teman yang berada di **Person Server** yang sama
    * Lakukan [shard](../../../README-id.md#sharding) pada **Person Server** berdasarkan lokasi untuk peningkatan lebih lanjut, karena teman umumnya tinggal berdekatan
* Lakukan dua pencarian BFS sekaligus, satu dari sumber dan satu dari tujuan, lalu gabungkan kedua jalurnya
* Mulai pencarian BFS dari orang yang punya banyak teman, karena lebih mungkin mengurangi jumlah [degrees of separation](https://en.wikipedia.org/wiki/Six_degrees_of_separation) antara pengguna saat ini dan orang yang dicari
* Tetapkan batas berdasarkan waktu atau jumlah hop sebelum menanyakan apakah pengguna ingin melanjutkan pencarian, karena dalam beberapa kasus pencarian bisa memakan waktu cukup lama
* Pakai **Graph Database** seperti [Neo4j](https://neo4j.com/) atau bahasa query khusus graph seperti [GraphQL](http://graphql.org/) (jika tidak ada constraint yang melarang pemakaian **Graph Database**)
<a id="additional-talking-points"></a>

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
