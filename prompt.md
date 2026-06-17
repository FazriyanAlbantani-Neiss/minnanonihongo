# Prompt Template — Buat Folder `bab-X` (Minna no Nihongo)

File ini berisi **prompt yang siap copy-paste** untuk meminta AI (atau developer) membuat bab baru Minna no Nihongo dengan format dan design **persis sama** dengan `bab-5/`.

---

## Cara Pakai

1. **Copy** bagian `## PROMPT` di bawah ini (dari `Buatkan folder baru...` sampai habis).
2. **Ganti** semua placeholder dengan isi bab baru:
   - `[NOMOR_BAB]` → nomor bab (mis. `6`, `7`, dst)
   - `[JUDUL_BAB_SINGKAT]` → judul pendek (mis. `Bencana Alam`)
   - `[JUDUL_BAB_LENGKAP]` → judul lengkap (mis. `Bencana Alam & Kata Sifat -i/-na`)
   - `[ESTIMASI_MENIT]` → perkiraan durasi belajar (mis. `40`)
   - `[YOUTUBE_URL_TRANSCRIPT]` → link video transcript bab ini
   - **[ISI_TRANSCRIPT]** → tempel transcript YouTube / catatan materi bab ini
3. **Paste** prompt lengkap ke AI assistant.
4. AI akan membuat folder `bab-X/index.html` single-file mengikuti spec ini.

> Output yang diharapkan: satu folder `bab-X/` berisi satu file `index.html` (HTML+CSS+JS dalam 1 file), mobile-first Android, alur linear 7 langkah dengan tombol LANJUT.

---

## PROMPT

```
Buatkan folder baru bernama `bab-[NOMOR_BAB]` dan di dalamnya buatkan file website HTML lengkap single file (HTML + CSS + JS dalam 1 file) untuk materi pembelajaran Minna no Nihongo interaktif. Gunakan design system, warna, tipografi, komponen, dan gaya visual yang PERSIS SAMA dengan yang ada di `design.md` di workspace. Tampilan mobile Android. Alur belajar SANGAT SIMPEL — user hanya perlu tap NEXT terus sampai selesai, tidak perlu bingung memilih apapun.

JUDUL BAB: [JUDUL_BAB_LENGKAP]
NOMOR BAB: [NOMOR_BAB]
ESTIMASI WAKTU BELAJAR: [ESTIMASI_MENIT] menit

FILOSOFI DESAIN UTAMA:
- User adalah orang awam yang tidak familiar dengan teknologi
- Satu layar = satu hal = satu tombol
- Tidak ada pilihan yang membingungkan
- Semua dipandu otomatis, user hanya perlu baca lalu tap LANJUT
- Tidak ada menu kompleks, tidak ada sidebar, tidak ada banyak icon
- Instruksi selalu ada di setiap layar dalam bahasa yang sangat mudah dipahami
- Tombol aksi hanya SATU yang dominan di setiap layar

HEADER (fixed top, semua halaman):
- Kiri: tulisan "IKUZE JAPAN" (logo teks, bold)
- Tengah: nama bab aktif ("Bab [NOMOR_BAB]")
- Kanan: progress sederhana "Langkah X dari 7"
- Tidak ada icon lain di header
- Di bawah header: progress bar penuh yang memanjang sesuai progress

NAVIGASI:
- TIDAK ADA bottom navigation bar
- TIDAK ADA sidebar
- TIDAK ADA tab bar
- Navigasi HANYA menggunakan tombol LANJUT di bawah setiap layar
- Tombol LANJUT: full width, besar (tinggi 56px), warna mencolok, teks "LANJUT →"
- Tombol LANJUT TIDAK sticky/fixed — posisinya di akhir konten halaman, user scroll ke bawah untuk melihatnya (ini penting supaya tidak menghalangi konten)
- Tombol KEMBALI: text button kecil di atas tombol LANJUT jika perlu kembali
- Alur linear wajib diikuti: Langkah 1 → 2 → 3 → 4 → 5 → 6 → 7

ALUR BELAJAR LINEAR (7 LANGKAH):

LANGKAH 1 — HALAMAN SELAMAT DATANG
Konten:
- Hero dengan background brand navy, berisi teks judul bab + subtitle + estimasi waktu
- Teks besar: "Selamat Datang!"
- Card berisi daftar 7 langkah (nomor + nama langkah), nomor yang sudah selesai berwarna hijau
- Tombol: [LANJUT →] — besar, full width

LANGKAH 2 — KOSAKATA (satu kartu per layar)
Instruksi di atas: "Baca kata ini. Tap kartu untuk lihat artinya."
Tampilan per kartu:
- Satu flashcard besar full width, tinggi 250px
- DEPAN: Kanji besar (52px bold) + Hiragana (24px) + teks kecil "(Tap untuk lihat arti)"
- BELAKANG (setelah flip 3D): Arti Indonesia (18px bold) + Romaji + contoh kalimat (JP + terjemahan). Contoh kalimat JP di belakang kartu WAJIB hiragana.
- Di bawah kartu: teks "Kartu X dari [total]"
- Dot indicator posisi kartu
Tombol:
- Sebelum di-tap: tombol disabled bertuliskan "TAP KARTU UNTUK LANJUT" + tombol kembali kecil di atasnya (jika bukan kartu pertama)
- Setelah di-tap (flip): tombol aktif "[KARTU BERIKUTNYA →]"
- Setelah kartu terakhir: tombol berubah jadi "[LANJUT KE POLA KALIMAT →]"
- Tidak ada tombol shuffle, tidak ada tombol hafal, tidak ada filter

LANGKAH 3 — POLA KALIMAT (satu pola per layar)
Instruksi di atas: "Baca pola kalimat ini. Tidak perlu dihafal, cukup dipahami."
Tampilan per pola:
- Pill kecil di atas: "POLA [N]" (background primary)
- Judul pola: "Pola [N]: [nama]"
- Kotak formula dengan highlight warna: subjek=biru, partikel=merah, predikat=hijau, keyword=ungu
- Penjelasan dalam Bahasa Indonesia (maks 3 kalimat pendek, 15 kata per kalimat)
- 2 contoh kalimat (vertikal): Baris 1 teks Jepang, Baris 2 "Artinya: [terjemahan]"
- Kotak peringatan kesalahan umum (background merah muda, border kiri merah): "Jangan: [salah]" / "Yang benar: [benar]"
- Teks kecil di bawah: "Pola X dari [total]"
Tombol: [POLA BERIKUTNYA →] sampai pola terakhir, lalu [LANJUT KE PERCAKAPAN →]

LANGKAH 4 — PERCAKAPAN
Instruksi di atas: "Baca percakapan berikut pelan-pelan."
Tampilan:
- Baris info situasi: "Situasi: [deskripsi singkat]"
- Chat bubble sederhana (tanpa toggle, tanpa play simulasi):
  Bubble kiri karakter A: nama + teks Jepang + romaji + terjemahan Indonesia (label "Artinya")
  Bubble kanan karakter B: sama formatnya, background primary purple
- Terjemahan selalu tampil, romaji selalu tampil
Tombol: [LANJUT KE CATATAN BUDAYA →]

LANGKAH 5 — CATATAN BUDAYA
Instruksi di atas: "Ini fakta menarik tentang budaya Jepang yang berhubungan dengan materi hari ini."
Tampilan:
- Satu card besar per topik budaya
- Judul topik (TANPA icon)
- Teks penjelasan (maks 4 paragraf pendek)
- Jika ada perbandingan: tampilkan 2 card sejajar berlabel "Resmi" dan "Santai"
- Tampilkan semua topik dalam satu halaman scroll (tidak satu per satu)
Tombol: [LANJUT KE RANGKUMAN →]

LANGKAH 6 — RANGKUMAN
Instruksi di atas: "Ini ringkasan semua yang sudah kamu pelajari hari ini. Bacalah sekali lagi."
Tampilan:
- Section "Kamu sudah belajar kosakata ini:" — daftar (JP — Arti) tanpa tabel
- Section "Dan pola kalimat ini:" — daftar (nama pola + formula singkat)
- Section "Yang harus diingat:" — 3 poin penting (card dengan border kiri primary + nomor)
- Teks motivasi: "Bagus! Kamu sudah sampai langkah terakhir. Sekarang saatnya kuis!"
Tombol: [MULAI QUIZ →]

LANGKAH 7 — QUIZ (satu soal per layar)
Instruksi di atas: "Jawab pertanyaan berikut. Tidak apa-apa kalau salah, yang penting dicoba!"
Alur quiz:
- 1 soal per layar, hanya pilihan ganda (4 pilihan full width)
- Teks "Soal X dari Y" di bawah instruksi
- Setelah user tap pilihan:
  - Jika benar: pilihan jadi hijau (background hijau muda, border hijau tua, text hijau tua), teks "Benar! [penjelasan singkat 1 kalimat]" di bawah
  - Jika salah: pilihan jadi merah, jawaban benar ditandai hijau, teks "Belum tepat. Jawaban benar: [jawaban]. [penjelasan singkat]"
- Tombol [SOAL BERIKUTNYA →] muncul setelah menjawab
- Pada soal terakhir: tombol jadi [SELESAIKAN QUIZ →]
- TIDAK ADA timer, TIDAK ADA penalti

Layar Hasil Quiz:
- Teks besar: "Selesai!"
- Skor dalam lingkaran besar dengan animasi count-up
- Pesan motivasi berdasarkan skor: 90%+ "Luar biasa!", 70-89% "Bagus sekali!", 50-69% "Lumayan!", <50% "Jangan menyerah!"
- Konfeti animasi CSS/JS murni jika skor 90%+
- Dua tombol: [ULANGI QUIZ] (secondary full width) + [Ulangi dari awal] (text button kecil)

ATURAN DESAIN KETAT:
- TIDAK ADA icon sama sekali kecuali tanda panah → pada tombol LANJUT
- TIDAK ADA emoji sebagai icon visual (boleh dipakai dalam teks materi saja)
- TIDAK ADA dropdown, TIDAK ADA filter, TIDAK ADA toggle
- TIDAK ADA fitur yang tidak disebutkan di atas
- Instruksi di setiap layar WAJIB ada, singkat, menggunakan kata sangat mudah dipahami
- Tombol LANJUT selalu di akhir halaman (bukan sticky/fixed), warna mencolok primary, teks besar
- Maksimal 1 aksi utama per layar
- Whitespace yang lega (minimal 16px antar elemen utama)

ATURAN HURUF JEPANG (WAJIB):
- Semua teks Jepang dalam materi DITULIS DENGAN HIRAGANA, kecuali bagian kosakata flashcard.
- Flashcard kosakata (sisi depan) tetap menampilkan kanji BESAR dengan hiragana/furigana di bawahnya, karena sudah ada furigananya.
- Di luar flashcard kosakata: pola kalimat, contoh kalimat, percakapan, catatan budaya, rangkuman, dan soal quiz semua pakai hiragana.
- Katakana untuk nama orang dan kata pinjaman tetap diperbolehkan (karena sudah fonetik).
- Romaji tetap ada di flashcard belakang, percakapan, dan penjelasan sesuai kebutuhan.

FITUR TEKNIS:
- Single file HTML+CSS+JS (tidak ada file terpisah)
- Semua data materi dalam JavaScript object di dalam file
- Local storage `ikuzebab[X]-v1` untuk simpan progress (langkah & sub-step terakhir)
- Saat buka ulang website: tanya "Lanjutkan dari langkah X?" dengan 2 tombol [Ya, Lanjutkan] (primary) dan [Mulai dari Awal] (text button)
- Konfeti CSS/JS murni (canvas particle) saat skor quiz 90%+
- Semua animasi maksimal 300ms (flip flashcard boleh 350ms)
- Tidak ada library eksternal kecuali Google Fonts (Inter)

TIPOGRAFI:
- Judul layar: 24px, bold
- Instruksi: 14px, abu, regular
- Body text: 16px, regular
- Kanji flashcard: 52px, bold
- Hiragana flashcard: 24px
- Terjemahan: 18px, bold
- Teks tombol LANJUT: 18px, bold
- Teks soal quiz: 18px
- Teks pilihan jawaban: 16px
- Input: 16px (wajib, cegah auto-zoom Android)

DESIGN SYSTEM (dari design.md di workspace):
Gunakan design tokens dari design.md:
- Primary: #5645d4 (purple untuk tombol LANJUT dan elemen aktif)
- Primary-pressed: #4534b3 (saat tombol ditekan)
- Brand navy: #0a1530 (background hero Selamat Datang)
- Canvas: #ffffff, Surface: #f6f5f4
- Hairline: #e5e3df (border)
- Ink: #1a1a1a, Steel: #787671 (text muted), On-dark: #ffffff
- Success: #1aae39 (jawaban benar, state selesai)
- Error: #e03131 (jawaban salah, warning box)
- Font: Inter (Notion Sans), fallback system
- Rounded-md: 8px (tombol), Rounded-lg: 12px (card), Rounded-xl: 16px (hero)
- Shadow level 2 untuk flashcard: rgba(15,15,15,0.08) 0px 4px 12px 0px

DATA TEMPLATE (yang harus diisi dengan konten bab ini):

```javascript
const DATA = {
  meta: {
    chapter: [NOMOR_BAB],
    title: '[JUDUL_BAB_LENGKAP]',
    estimateMin: [ESTIMASI_MENIT],
    stepNames: ['Selamat Datang','Kosakata','Pola Kalimat','Percakapan','Catatan Budaya','Rangkuman','Quiz']
  },
  vocab: [
    // 10-12 item: { kanji, hiragana, romaji, indo, example: { jp, id } }
    // HANYA di sini kanji diperbolehkan (sisi depan flashcard). Contoh jp di example tetap hiragana.
  ],
  patterns: [
    // 5-6 item: { name, formula, formulaParts: [{text, cls}], explanation (HTML), examples: [{jp, id}], warning: { wrong, right } }
    // Semua field jp, explanation, warning, dll WAJIB hiragana (kecuali istilah/romaji di penjelasan).
  ],
  conversation: {
    situation: '[1 kalimat situasi]',
    lines: [
      // 5-8 item: { by, jp, romaji, id, side: 'left'|'right' }
      // Field jp WAJIB hiragana. Nama orang boleh pakai katakana.
    ]
  },
  culture: [
    // 2-3 item: { title, text (HTML dengan tag <p>) }
    // Teks Jepang di dalam culture.text WAJIB hiragana.
  ],
  summary: {
    vocabList: [{ jp, id }],  // 8-10 item; jp WAJIB hiragana (misal 'たかい (takai)')
    patternList: [{ name, formula }],  // sesuai jumlah patterns; bagian Jepang WAJIB hiragana
    points: [str]  // tepat 3 poin; contoh Jepang di dalamnya WAJIB hiragana
  },
  quiz: [
    // 8-10 item: { q, options: [a,b,c,d], correct (0-3), explainCorrect, explainWrong }
    // Kata/kalimat Jepang dalam q, options, dan penjelasan WAJIB hiragana.
  ]
};
```

VERIFIKASI WAJIB setelah dibuat:
- HTML tags seimbang (cek jumlah <div> dan </div>)
- JS syntax valid (parse via new Function())
- HTTP serve 200 OK
- Semua data array terisi dan field-field penting (kanji, romaji, jp, id) tidak ada yang kosong
- Tombol LANJUT di akhir halaman (bukan sticky)
- Tap flashcard → flip + muncul tombol LANJUT
- Cek huruf Jepang: di luar flashcard kosakata, TIDAK ADA kanji; semua jp/pola/percakapan/budaya/rangkuman/quiz pakai hiragana. Katakana untuk nama/pinjaman diperbolehkan.

TRANSKRIP / MATERI BABI [NOMOR_BAB]:
[YOUTUBE_URL_TRANSCRIPT]

[ISI_TRANSCRIPT]
```

---

## Catatan Penting

- **Selalu paste transcript** di bagian paling bawah prompt. AI butuh materi asli untuk mengekstrak vocab, pola kalimat, dan contoh kalimat.
- **Jumlah vocab ideal 10-12** kartu. Terlalu sedikit bikin terlalu cepat selesai, terlalu banyak melelahkan.
- **Jumlah pola kalimat ideal 5-6**. Setiap pola mengikuti pola grammar yang diajarkan di bab itu.
- **Jumlah soal quiz ideal 8-10**. Campur vocab (pengetahuan kata) dan grammar (penggunaan partikel/pola).
- **Pastikan ada 3 topik budaya** di Langkah 5 — atau sesuaikan dengan materi bab.
- **Setiap penjelasan max 3 kalimat pendek, 15 kata per kalimat**. User awam butuh bahasa sederhana.
- **Setelah file dibuat, test manual**: tap-tap dari Langkah 1 sampai Quiz. Pastikan setiap tombol LANJUT berfungsi dan konten tidak tertutup.
- **Perhatikan aturan huruf**: semua materi Jepang di luar flashcard kosakata ditulis hiragana. Hanya sisi depan flashcard yang boleh tampilkan kanji (dengan furigana). Katakana untuk nama dan kata pinjaman diperbolehkan.
