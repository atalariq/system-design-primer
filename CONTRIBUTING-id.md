---
layout: reader
lang: id
title: "CONTRIBUTING.md"
---

<a id="contributing"></a>

Berkontribusi
============

Kontribusi sangat diterima!

**Silakan baca halaman ini dengan cermat agar proses code review berjalan sehalus mungkin dan memaksimalkan kemungkinan kontribusi Anda digabungkan.**
<a id="bug-reports"></a>

## Laporan Bug

Untuk laporan bug atau permintaan, [kirim issue](https://github.com/donnemartin/system-design-primer/issues).
<a id="pull-requests"></a>

## Pull Request

Cara yang disukai untuk berkontribusi adalah melakukan fork pada
[repo utama](https://github.com/donnemartin/system-design-primer) di GitHub.

1. Fork [repo utama](https://github.com/donnemartin/system-design-primer). Klik tombol 'Fork' di dekat bagian atas halaman. Ini membuat salinan kode di akun Anda pada server GitHub.

2. Clone salinan ini ke disk lokal Anda:

        $ git clone git@github.com:YourLogin/system-design-primer.git
        $ cd system-design-primer

3. Buat branch untuk menyimpan perubahan Anda dan mulai membuat perubahan. Jangan bekerja di branch `master`!

        $ git checkout -b my-feature

4. Kerjakan salinan ini di komputer Anda menggunakan Git untuk kontrol versi. Setelah selesai mengedit, jalankan berikut untuk mencatat perubahan Anda di Git:

        $ git add modified_files
        $ git commit

5. Push perubahan Anda ke GitHub dengan:

        $ git push -u origin my-feature

6. Terakhir, buka halaman web fork repo `system-design-primer` Anda dan klik 'Pull Request' untuk mengirim perubahan Anda untuk ditinjau.

<a id="github-pull-requests-docs"></a>

### Dokumentasi Pull Request GitHub

Jika Anda belum familiar dengan pull request, tinjau [dokumentasi pull request](https://help.github.com/articles/using-pull-requests/).
<a id="translations"></a>

## Terjemahan

Kami ingin panduan ini tersedia dalam banyak bahasa. Berikut proses untuk memelihara terjemahan:

* Versi asli dan konten panduan ini dipelihara dalam bahasa Inggris.
* Terjemahan mengikuti konten aslinya. Kontributor harus bisa setidaknya sedikit bahasa Inggris, agar terjemahan tidak menyimpang.
* Setiap terjemahan memiliki maintainer untuk memperbarui terjemahan seiring perkembangan aslinya dan meninjau perubahan orang lain. Ini tidak memerlukan banyak waktu, tetapi tinjauan oleh maintainer penting untuk menjaga kualitas.

Lihat [Terjemahan](TRANSLATIONS-id.md).

<a id="changes-to-translations"></a>

### Perubahan pada terjemahan

* Perubahan konten sebaiknya dilakukan pada versi bahasa Inggris terlebih dahulu, lalu diterjemahkan ke setiap bahasa lain.
* Perubahan yang meningkatkan terjemahan sebaiknya dilakukan langsung pada file untuk bahasa tersebut. Pull request sebaiknya hanya mengubah satu bahasa pada satu waktu.
* Kirim pull request dengan perubahan pada file dalam bahasa tersebut. Setiap bahasa memiliki maintainer, yang meninjau perubahan dalam bahasa itu. Kemudian maintainer utama [@donnemartin](https://github.com/donnemartin) menggabungkannya.
* Awali pull request dan issue dengan kode bahasa jika khusus untuk terjemahan tersebut, misalnya "es: Improve grammar", agar maintainer dapat menemukannya dengan mudah.
* Tandai maintainer terjemahan untuk code review, lihat daftar [maintainer terjemahan](TRANSLATIONS-id.md).
    * Anda perlu mendapatkan tinjauan dari penutur asli (sebaiknya maintainer bahasa) sebelum pull request Anda digabungkan.

<a id="adding-translations-to-new-languages"></a>

### Menambahkan terjemahan ke bahasa baru

Terjemahan ke bahasa baru selalu diterima! Ingat bahwa terjemahan harus dipelihara.

* Apakah Anda punya waktu untuk menjadi maintainer bahasa baru? Silakan lihat daftar [terjemahan](TRANSLATIONS-id.md) dan beri tahu kami agar kami tahu kami dapat mengandalkan Anda di masa depan.
* Periksa [terjemahan](TRANSLATIONS-id.md), issue, dan pull request untuk melihat apakah terjemahan sedang berlangsung atau terhenti. Jika sedang berlangsung, tawarkan bantuan. Jika terhenti, pertimbangkan menjadi maintainer jika Anda dapat berkomitmen.
* Jika terjemahan belum dimulai, buat issue untuk bahasa Anda agar orang tahu Anda sedang mengerjakannya dan kami akan berkoordinasi. Konfirmasikan bahwa Anda memiliki kemampuan level native dalam bahasa tersebut dan bersedia memelihara terjemahan, agar tidak terbengkalai.
* Untuk memulai, fork repo, lalu kirim pull request ke repo utama dengan satu file README-xx.md ditambahkan, dengan xx adalah kode bahasa. Gunakan [tag bahasa IETF](https://www.w3.org/International/articles/language-tags/) standar, yaitu sama dengan yang digunakan Wikipedia, *bukan* kode untuk satu negara. Biasanya ini hanya kode dua huruf kecil, misalnya `fr` untuk Prancis dan `uk` untuk Ukraina (bukan `ua`, yang merupakan kode negara). Untuk bahasa yang memiliki variasi, gunakan tag terpendek, seperti `zh-Hant`.
* Jangan ragu mengundang teman untuk membantu terjemahan asli Anda dengan meminta mereka fork repo Anda, lalu menggabungkan pull request mereka ke repo fork Anda. Terjemahan itu sulit dan biasanya memiliki error yang perlu ditemukan orang lain.
* Tambahkan tautan ke terjemahan Anda di bagian atas setiap file README-XX.md. Untuk konsistensi, tautan sebaiknya ditambahkan dalam urutan alfabet berdasarkan kode ISO, dan teks anchor sebaiknya dalam bahasa aslinya.
* Setelah Anda menerjemahkan README.md bahasa Inggris sepenuhnya, komentari pull request di repo utama bahwa terjemahan siap digabungkan.
    * Anda perlu memiliki terjemahan lengkap dan telah ditinjau dari README.md bahasa Inggris sebelum terjemahan Anda digabungkan ke branch `master`.
    * Setelah diterima, pull request Anda akan di-squash menjadi satu commit ke branch `master`.

<a id="translation-template-credits"></a>

### Kredit template terjemahan

Terima kasih kepada [The Art of Command Line](https://github.com/jlevy/the-art-of-command-line) untuk template terjemahan.
