---
layout: reader
lang: id
title: "CONTRIBUTING.md"
---

<a id="contributing"></a>

Berkontribusi
============

Kontribusi sangat diterima!

**Silakan baca halaman ini dengan cermat supaya proses code review berjalan selancar mungkin dan peluang kontribusi Anda digabungkan makin besar.**
<a id="bug-reports"></a>

## Laporan Bug

Untuk laporan bug atau permintaan, [kirim issue](https://github.com/donnemartin/system-design-primer/issues).
<a id="pull-requests"></a>

## Pull Request

Cara berkontribusi yang disarankan adalah melakukan fork
[repo utama](https://github.com/donnemartin/system-design-primer) di GitHub.

1. Fork [repo utama](https://github.com/donnemartin/system-design-primer). Klik tombol 'Fork' di dekat bagian atas halaman. Ini membuat salinan kode di akun Anda pada server GitHub.

2. Clone salinan ini ke disk lokal Anda:

        $ git clone git@github.com:YourLogin/system-design-primer.git
        $ cd system-design-primer

3. Buat branch untuk menyimpan perubahan Anda dan mulai membuat perubahan. Jangan bekerja di branch `master`!

        $ git checkout -b my-feature

4. Kerjakan salinan ini di komputer Anda memakai Git untuk kontrol versi. Setelah selesai mengedit, jalankan perintah berikut untuk mencatat perubahan Anda di Git:

        $ git add modified_files
        $ git commit

5. Push perubahan Anda ke GitHub dengan:

        $ git push -u origin my-feature

6. Terakhir, buka halaman web fork repo `system-design-primer` Anda dan klik 'Pull Request' supaya perubahan Anda ditinjau.

<a id="github-pull-requests-docs"></a>

### Dokumentasi Pull Request GitHub

Jika Anda belum familiar dengan pull request, baca [dokumentasi pull request](https://help.github.com/articles/using-pull-requests/). <a id="translations"></a>

## Terjemahan

Kami ingin panduan ini tersedia dalam banyak bahasa. Berikut proses untuk memelihara terjemahan:

* Versi asli dan konten panduan ini dipelihara dalam bahasa Inggris.
* Terjemahan mengikuti konten aslinya. Kontributor harus bisa berbahasa Inggris setidaknya sedikit, supaya terjemahan tidak menyimpang.
* Setiap terjemahan punya maintainer untuk memperbarui terjemahan seiring perkembangan aslinya dan meninjau perubahan orang lain. Ini tidak memerlukan banyak waktu, tetapi tinjauan oleh maintainer penting untuk menjaga kualitas.

Lihat [Terjemahan](TRANSLATIONS-id.md).

<a id="changes-to-translations"></a>

### Perubahan pada terjemahan

* Perubahan konten sebaiknya dilakukan pada versi bahasa Inggris terlebih dahulu, lalu diterjemahkan ke setiap bahasa lain.
* Perubahan yang meningkatkan terjemahan sebaiknya dilakukan langsung pada berkas untuk bahasa tersebut. Pull request sebaiknya hanya mengubah satu bahasa pada satu waktu.
* Kirim pull request dengan perubahan pada berkas dalam bahasa tersebut. Setiap bahasa punya maintainer, yang meninjau perubahan dalam bahasa itu. Kemudian maintainer utama [@donnemartin](https://github.com/donnemartin) menggabungkannya.
* Awali pull request dan issue dengan kode bahasa jika khusus untuk terjemahan tersebut, misalnya "es: Improve grammar", supaya maintainer bisa menemukannya dengan mudah.
* Tandai maintainer terjemahan untuk code review, lihat daftar [maintainer terjemahan](TRANSLATIONS-id.md).
    * Anda perlu memperoleh tinjauan dari penutur asli (sebaiknya maintainer bahasa) sebelum pull request Anda digabungkan.

<a id="adding-translations-to-new-languages"></a>

### Menambahkan terjemahan ke bahasa baru

Terjemahan ke bahasa baru selalu diterima! Ingat bahwa terjemahan harus dipelihara.

* Apakah Anda punya waktu untuk menjadi maintainer bahasa baru? Silakan lihat daftar [terjemahan](TRANSLATIONS-id.md) dan beri tahu kami supaya kami tahu kami bisa mengandalkan Anda di masa depan.
* Periksa [terjemahan](TRANSLATIONS-id.md), issue, dan pull request untuk melihat apakah terjemahan sedang berlangsung atau terhenti. Jika sedang berlangsung, tawarkan bantuan. Jika terhenti, pertimbangkan menjadi maintainer jika Anda bisa berkomitmen.
* Jika terjemahan belum dimulai, buat issue untuk bahasa Anda supaya orang tahu Anda sedang mengerjakannya dan kami akan berkoordinasi. Konfirmasikan bahwa Anda menguasai bahasa tersebut setara penutur asli dan bersedia memelihara terjemahan, supaya tidak terbengkalai.
* Untuk memulai, fork repo, lalu kirim pull request ke repo utama dengan satu berkas README-xx.md ditambahkan, dengan xx adalah kode bahasa. Pakai [tag bahasa IETF](https://www.w3.org/International/articles/language-tags/) standar, yaitu sama dengan yang dipakai Wikipedia, *bukan* kode untuk satu negara. Biasanya ini hanya kode dua huruf kecil, misalnya `fr` untuk Prancis dan `uk` untuk Ukraina (bukan `ua`, yang adalah kode negara). Untuk bahasa yang punya variasi, pakai tag terpendek, seperti `zh-Hant`.
* Jangan ragu mengundang teman untuk membantu terjemahan awal Anda dengan meminta mereka mem-fork repo Anda, lalu menggabungkan pull request mereka ke repo fork Anda. Terjemahan itu sulit dan biasanya punya kesalahan yang perlu ditemukan orang lain.
* Tambahkan tautan ke terjemahan Anda di bagian atas setiap berkas README-XX.md. Untuk konsistensi, tautan sebaiknya ditambahkan dalam urutan alfabet berdasarkan kode ISO, dan teks anchor sebaiknya ditulis dalam bahasa terjemahan itu sendiri.
* Setelah Anda menerjemahkan README.md bahasa Inggris sepenuhnya, komentari pull request di repo utama bahwa terjemahan siap digabungkan.
    * Terjemahan README.md bahasa Inggris Anda harus sudah lengkap dan ditinjau sebelum terjemahan Anda digabungkan ke branch `master`.
    * Setelah diterima, pull request Anda akan di-squash menjadi satu commit ke branch `master`.

<a id="translation-template-credits"></a>

### Kredit template terjemahan

Terima kasih kepada [The Art of Command Line](https://github.com/jlevy/the-art-of-command-line) untuk template terjemahan.
