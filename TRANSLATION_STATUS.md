# Status terjemahan Indonesia

Diperiksa pada 2026-11-19. Acuan sumber: `ae9bbd7b02d90b9866215de185217d33f39ab733` (System Design Primer, Donne Martin dan kontributor). Berkas sumber Inggris dan berkas latihan asli tetap byte-identik; `TRANSLATION_QA.json` menyimpan hash tiap sumber.

## Cakupan

Sebelas dokumen Markdown memiliki padanan lengkap: `README-id.md`, `CONTRIBUTING-id.md`, `TRANSLATIONS-id.md`, serta delapan `README-id.md` di `solutions/system_design/`. Sebanyak 89 potongan sumber diterjemahkan, digabung kembali, dan ditinjau oleh dua reviewer AI terpisah. Enam notebook object-oriented design menerjemahkan 24 sel prosa; sel kode, output, dan metadata notebook asli tidak berubah.

Terjemahan memakai ragam Indonesia semi-formal dengan sapaan "Anda" dan mempertahankan istilah teknis Inggris. Kode, komentar kode, literal, anchor sumber, atribusi, dan lisensi dipertahankan. Tautan pemilih bahasa Inggris pada README Indonesia diarahkan ke README sumber resmi pada commit yang dipatok.

## Keterangan diagram

Gambar sumber tidak diubah, tidak diganti, dan tidak diringkas. Sebanyak 59 referensi gambar (57 URL unik, 50 gambar berbeda) memperoleh keterangan Indonesia; 45 di antaranya juga tertanam sebagai media di paket Anki dan menerima keterangan yang sama di dalam kartu. Pemetaan lengkap, hash, label Inggris yang dipertahankan, dan terjemahan teks penjelas ada di:

- `resources/flash_cards/id/diagram-captions.json` sebagai sumber tunggal, dan
- `id/diagram-labels.md` sebagai halaman indeks yang dihasilkan dari JSON tersebut.

Keterangan muncul tepat di bawah gambar pada dokumen, dan halaman indeks ditautkan dari navigasi semua halaman Indonesia. Sebanyak lima gambar dokumen tidak memiliki salinan di `assets/diagrams/`; kelimanya memakai berkas asli di `images/` dan dicatat apa adanya. Satu gambar hanya muncul di kartu Anki (`p7xhs4z`). URL camo untuk diagram latency mengembalikan HTTP 403; byte diambil dari cache dengan hash yang sama dan provenance-nya dicatat di JSON.

Tiga subagent AI independen memeriksa seluruh 50 gambar terhadap keterangan, label, dan bagian dokumennya. Review pertama menemukan 5 temuan blocker dan 27 minor; seluruhnya diterapkan, lalu dokumen, halaman indeks, dan paket Anki dibangun ulang. Bukti review ada di `TRANSLATION-WORK/evidence/system-diagram-captions-review.json` pada workspace handoff. Ini review AI, bukan review manusia.

## Kartu Anki

Tiga deck Indonesia dibangun ulang dari paket asli. GUID, ID deck/model/note, templat, CSS, kode, dan media asli dipertahankan; prosa yang terlihat diterjemahkan dan keterangan diagram ditambahkan sebagai elemen terdokumentasi. QA native memakai Anki 26.09.3 dengan collection bersih: 56 catatan Inggris dan 56 catatan Indonesia hidup berdampingan, impor ulang tidak mengubah apa pun, 112 render pertanyaan/jawaban tanpa error templat, dan 45 dari 45 gambar media decode di browser. Struktur HTML dan blok kode identik dengan sumber kecuali caption dan `img src` yang dilokalkan.

SHA-256 paket:

- `System Design-id.apkg` — `86ebca6386cd3b19631d41855805bb9c0af0cb5cf159f26da694cb62abd5b9d2`
- `System Design Exercises-id.apkg` — `586ca471c7f804aed3eca357e0237c51bafb6a479b74ae031410bb977254b4d1`
- `OO Design-id.apkg` — `aeae38ac4cc53f03950056bc26c688e987ee0a351b77ca743e5cb19a247abd6b`

Tautan unduhan Indonesia tersedia di bagian Anki pada README Indonesia, di samping tautan paket upstream. Ringkasan QA native ada di `resources/flash_cards/id/native-qa/SUMMARY.json`.

## Validasi

- Build Jekyll memakai Ruby dan plugin dari Nix; hasil build lokal lulus `python3 scripts/check-translation.py`: 17 pasangan sumber/render, 189 node kode, 427 anchor sumber, 939 URL lokal, 6 identitas notebook, dan 3 unduhan Anki.
- `python3 scripts/check-diagram-captions.py` memeriksa konsistensi JSON, 59 caption di 9 dokumen, halaman indeks, dan 45 caption di dalam paket Anki.
- Pemeriksaan browser: navigasi "Keterangan diagram" muncul di halaman Indonesia, caption terbaca di bawah gambar, halaman indeks memuat 50 entri dan 14 tabel terjemahan, dan tautan unduhan mengembalikan berkas dengan hash yang sama.
- Yang tidak diklaim: tidak ada review manusia, tidak semua tautan eksternal diuji, dan gambar tetap berbahasa Inggris karena gambar tidak disunting.

Perintah build lokal:

```sh
JEKYLL_NO_BUNDLER_REQUIRE=true nix shell --impure --expr 'let pkgs=(builtins.getFlake "nixpkgs").legacyPackages.${builtins.currentSystem}; in pkgs.ruby.withPackages(p:[p.jekyll p.jekyll-theme-primer p.jekyll-readme-index p.jekyll-relative-links p.jekyll-optional-front-matter p.kramdown-parser-gfm])' --command jekyll build --destination /tmp/system-design-primer-id-build --baseurl /system-design-primer
python3 scripts/check-translation.py /tmp/system-design-primer-id-build
python3 scripts/check-diagram-captions.py
```

## Lisensi dan atribusi

Materi asli dan terjemahannya memakai CC BY 4.0. Kode sumber mengikuti `LICENSE.txt` repository asal; berkas sumber tidak diubah. Penulis asli: Donne Martin dan kontributor System Design Primer. Terjemahan dan keterangan diagram dibuat komunitas dengan bantuan AI dan tidak menyiratkan dukungan resmi penulis asli. Keterangan diagram adalah tambahan untuk pembaca Indonesia, bukan bagian dari teks upstream.

## Publikasi terverifikasi

Commit `4184554` diterbitkan oleh [workflow GitHub Pages run 44505769141](https://github.com/atalariq/system-design-primer/actions/runs/44505769141) yang berhasil pada build dan deploy. [Situs Indonesia](https://www.atalariq.dev/system-design-primer/) serta 18 halaman lain yang diperiksa mengembalikan HTTP 200 dengan atribut `lang="id"` dan tautan navigasi "Keterangan diagram": beranda, README, CONTRIBUTING, TRANSLATIONS, halaman keterangan diagram (50 anchor), delapan halaman solusi system design, dan enam halaman notebook. README publik memuat 39 caption; seluruh halaman solusi memuat caption sesuai jumlah gambarnya.

Tiga unduhan Anki mengembalikan HTTP 200 dan hash-nya identik dengan artefak repo: `System Design-id.apkg` `86ebca63…`, `System Design Exercises-id.apkg` `586ca471…`, dan `OO Design-id.apkg` `aeae38ac…`. Contoh gambar dari `images/` dan `assets/diagrams/` juga mengembalikan HTTP 200. Bukti lengkap ada di `TRANSLATION-WORK/evidence/system-public-http.json`. Pemeriksaan ini tidak menguji seluruh tautan eksternal. HTTPS diaktifkan dan domain diwarisi dari pengaturan Pages akun; tidak ada perubahan DNS atau repository situs pribadi.
