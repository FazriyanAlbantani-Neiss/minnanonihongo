#!/usr/bin/env python3
"""
build_index.py
--------------
Mengganti array CHAPTERS di index.html agar berisi SEMUA bab 1-50.
- url        : 'bab-N/index.html'   (diperbaiki, tanpa '../' karena index di root)
- storageKey : 'ikuzebabN-v1'       (sama persis dgn STORAGE_KEY di tiap bab)
- meta       : seragam '12 kosakata / 6 pola / 7 langkah'
"""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(ROOT, 'index.html')

# (num, judul, deskripsi)
DATA = [
 (1,  'Perkenalan Diri dan Kalimat Dasar Desu',
       'Belajar perkenalan diri, menyebut identitas dengan desu, bertanya dengan ka, serta memakai wa, mo, dan no.'),
 (2,  'Kore, Sore, Are dan Menunjuk Benda',
       'Belajar menunjuk benda dengan kore, sore, are, bertanya ini apa, dan menyatakan kepemilikan dengan no.'),
 (3,  'Tempat, Arah, Asal Barang, dan Harga',
       'Belajar menunjukkan tempat dengan koko, soko, asoko, bertanya lokasi dengan doko, lantai dengan nangai, dan harga dengan ikura.'),
 (4,  'Waktu, Hari, dan Kata Kerja Masu',
       'Belajar kata kerja bentuk masu, waktu dengan ni, serta rentang waktu dengan kara dan made.'),
 (5,  'Kalender dan Partikel Baru',
       'Hari ini kamu akan belajar cara menyebut tanggal, bulan, tahun, plus 4 partikel baru: へ, で, と, も.'),
 (6,  'Kata Kerja Transitif & Mengajak',
       'Belajar kata kerja yang butuh objek (を), tempat kegiatan (で), dan cara mengajak orang lain.'),
 (7,  'Memberi, Menerima, dan Sudah',
       'Cara memberi dan menerima sesuatu, mengatakan sudah, dan menghilangkan partikel dalam percakapan.'),
 (8,  'Kata Sifat i & na',
       'Dua jenis kata sifat dalam bahasa Jepang: kata sifat i dan na. Plus cara bertanya seperti apa dengan donna.'),
 (9,  'Partikel ga, Keterangan, dan Kara',
       'Partikel ga untuk kata sifat khusus (suka, pandai, ada), kata keterangan tingkatan, dan kara untuk karena.'),
 (10, 'Arimas, Imas, dan Posisi',
       'Perbedaan arimasu dan imasu, partikel posisi (atas, bawah, depan, belakang), dan bertanya ada siapa atau ada apa.'),
 (11, 'Kata Bantu Bilangan dan Lama Waktu',
       'Belajar cara menghitung benda, orang, kali, minggu, bulan, jam, dan tahun. Plus bertanya berapa lama dengan どのくらい.'),
 (12, 'Kata Sifat Lampau dan Perbandingan',
       'Belajar kata sifat lampau, perbandingan dengan より, memilih antara dua dengan どちらが, dan paling dengan いちばん.'),
 (13, 'Keinginan dan Tujuan Pergi',
       'Belajar mengatakan ingin sesuatu, ingin melakukan sesuatu, pergi untuk tujuan tertentu, serta dokoka dan nanika.'),
 (14, 'Bentuk Te, Permintaan, dan Kegiatan Sedang Berlangsung',
       'Belajar bentuk te, cara meminta tolong, menawarkan bantuan, dan mengatakan kegiatan yang sedang berlangsung.'),
 (15, 'Izin, Larangan, dan Keadaan dengan Bentuk Te',
       'Belajar meminta izin, memberi izin, melarang, dan memakai te imasu untuk keadaan sekarang.'),
 (16, 'Menghubungkan Kegiatan dan Menjelaskan Ciri',
       'Belajar menyambung kegiatan, memakai te kara, menghubungkan kata sifat, dan bertanya cara.'),
 (17, 'Bentuk Nai, Larangan, dan Kewajiban',
       'Belajar bentuk nai, cara bilang jangan, harus, tidak perlu, dan memakai wa untuk penekanan.'),
 (18, 'Bentuk Kamus, Bisa, dan Hobi',
       'Belajar bentuk kamus, cara mengatakan bisa, menyebut hobi, dan memakai pola sebelum melakukan.'),
 (19, 'Bentuk Ta, Pengalaman, dan Menjadi',
       'Belajar bentuk ta, pengalaman pernah melakukan sesuatu, menyebut beberapa kegiatan, dan perubahan keadaan.'),
 (20, 'Bentuk Biasa dan Percakapan Santai',
       'Belajar bentuk biasa untuk percakapan santai, pertanyaan pendek, dan jawaban un atau uun.'),
 (21, 'Menurut Saya, Katanya, dan Konfirmasi',
       'Belajar menyampaikan pendapat, mengutip ucapan orang, bertanya pendapat, dan konfirmasi ringan.'),
 (22, 'Menjelaskan Kata Benda dengan Kalimat Pendek',
       'Belajar menjelaskan kata benda dengan kalimat pendek, seperti orang yang memakai kacamata atau apartemen yang sewanya murah.'),
 (23, 'Ketika Melakukan Sesuatu dan Jika Terjadi',
       'Belajar memakai toki untuk ketika, dan to untuk hasil otomatis, mesin, serta petunjuk arah.'),
 (24, 'Memberi, Menerima, dan Membantu Orang Lain',
       'Belajar mengatakan memberi, menerima, dan mendapat bantuan dari orang lain dengan rasa terima kasih.'),
 (25, 'Jika, Walaupun, dan Kondisi dengan Tara',
       'Belajar memakai tara untuk jika atau kalau, dan temo untuk walaupun dalam rencana sehari-hari.'),
 (26, 'Penjelasan dengan N desu dan Meminta Saran',
       'Belajar memakai n desu untuk penjelasan, bertanya saran dengan tara ii desu ka, dan meminta bantuan dengan sopan.'),
 (27, 'Bentuk Potensial, Terlihat, Terdengar, dan Shika',
       'Belajar bentuk potensial untuk mengatakan bisa, serta miemasu, kikoemasu, dekimasu, dan shika.'),
 (28, 'Sambil Melakukan, Kebiasaan, dan Alasan Berurutan',
       'Belajar dua kegiatan bersamaan dengan nagara, kebiasaan dengan te imasu, dan beberapa alasan dengan shi.'),
 (29, 'Keadaan Benda dan Telanjur Melakukan',
       'Belajar menjelaskan keadaan benda dengan te imasu dan memakai te shimaimashita untuk hal yang terlanjur terjadi.'),
 (30, 'Keadaan yang Disiapkan dan Persiapan dengan Te Oku',
       'Belajar memakai te arimasu untuk keadaan yang sudah disiapkan dan te okimasu untuk persiapan sebelum kegiatan.'),
 (31, 'Bentuk Ajakan, Niat, dan Rencana',
       'Belajar bentuk ajakan, niat dengan you to omotte imasu, maksud dengan tsumori, dan rencana dengan yotei.'),
 (32, 'Saran, Perkiraan, dan Kemungkinan',
       'Belajar memberi saran dengan hou ga ii desu, perkiraan dengan deshou, dan kemungkinan dengan kamoshiremasen.'),
 (33, 'Bentuk Perintah, Larangan, dan Arti Tanda',
       'Belajar bentuk perintah dan larangan keras, membaca tulisan pada tanda, serta menjelaskan arti tanda.'),
 (34, 'Sesuai Instruksi, Setelah, dan Tanpa Melakukan',
       'Belajar mengikuti instruksi dengan toori ni, mengatakan setelah dengan ato de, dan tanpa hal lain dengan nai de.'),
 (35, 'Bentuk Ba, Jika Bisa, dan Saran dengan Nara',
       'Belajar bentuk ba untuk kalau, takereba untuk kalau ingin, dan nara untuk memberi rekomendasi.'),
 (36, 'Agar Bisa, Menjadi Bisa, dan Membiasakan Diri',
       'Belajar memakai you ni untuk tujuan, perubahan kemampuan dengan you ni narimasu, dan kebiasaan dengan you ni shite imasu.'),
 (37, 'Bentuk Pasif dan Kejadian yang Dilakukan Orang Lain',
       'Belajar bentuk pasif untuk dipuji, dimarahi, dirugikan, serta informasi seperti ditemukan atau diadakan.'),
 (38, 'Menjadikan Kata Kerja sebagai Kata Benda dengan No',
       'Belajar memakai no untuk mengubah kegiatan menjadi hal, agar bisa mengatakan suka, pandai, lupa, tahu, melihat, mendengar aksi.'),
 (39, 'Sebab Akibat, Alasan dengan Node, dan Saat di Tengah Kegiatan',
       'Belajar sebab akibat dengan bentuk te dan de, alasan sopan dengan node, serta kejadian di tengah kegiatan dengan tochuu de.'),
 (40, 'Bertanya Tidak Langsung dan Mencoba Melakukan',
       'Belajar pertanyaan tidak langsung dengan ka, memastikan ya/tidak dengan ka dou ka, dan mencoba dengan te mimasu.'),
 (41, 'Memberi dan Menerima dengan Bahasa Sopan',
       'Belajar memberi dan menerima dengan bahasa sopan: kudasaimasu, itadakimasu, yarimasu, dan bentuk bantuannya.'),
 (42, 'Tujuan, Kegunaan, dan Waktu yang Diperlukan',
       'Belajar memakai tame ni untuk tujuan, no ni untuk kegunaan/kebutuhan, serta kakarimasu untuk waktu dan biaya.'),
 (43, 'Kelihatannya, Hampir Terjadi, dan Pergi Sebentar',
       'Belajar mengatakan kelihatannya dengan sou desu, hampir terjadi dengan kata kerja sou, dan pergi sebentar dengan te kimasu.'),
 (44, 'Terlalu, Mudah/Sulit Dilakukan, dan Membuat Menjadi',
       'Belajar terlalu dengan sugimasu, mudah/sulit dengan yasui dan nikui, serta membuat sesuatu menjadi keadaan tertentu.'),
 (45, 'Jika dalam Keadaan Tertentu dan Walaupun dengan Noni',
       'Belajar memakai baai wa untuk keadaan tertentu dan noni untuk mengatakan padahal hasilnya tidak sesuai harapan.'),
 (46, 'Baru Saja, Sedang Akan, dan Seharusnya',
       'Belajar memakai tokoro desu untuk tahap kegiatan, bakari desu untuk baru saja, dan hazu desu untuk seharusnya.'),
 (47, 'Katanya, Sepertinya, dan Terasa atau Terdengar',
       'Belajar menyampaikan kabar dengan sou desu, dugaan dengan you desu, dan suara/bau/rasa dengan ga shimasu.'),
 (48, 'Bentuk Causative, Menyuruh, dan Meminta Izin Sopan',
       'Belajar bentuk causative untuk menyuruh/membiarkan orang melakukan sesuatu, serta meminta izin dengan sangat sopan.'),
 (49, 'Bahasa Hormat untuk Orang Lain',
       'Belajar bahasa hormat untuk meninggikan tindakan orang lain, seperti irasshaimasu, meshiagarimasu, dan o-yomi ni narimasu.'),
 (50, 'Bahasa Rendah Hati untuk Diri Sendiri',
       'Belajar bahasa rendah hati untuk tindakan diri sendiri, seperti mairimasu, moushimasu, haiken shimasu, dan goannai shimasu.'),
]

def js_str(s):
    """Escape untuk string JS dengan kutip tunggal."""
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"

# Bangun array CHAPTERS baru
lines = []
lines.append('const CHAPTERS = [')
for num, title, desc in DATA:
    lines.append('  {')
    lines.append('    num: %d,' % num)
    lines.append('    title: %s,' % js_str(title))
    lines.append('    description: %s,' % js_str(desc))
    lines.append("    meta: ['12 kosakata', '6 pola', '7 langkah'],")
    lines.append("    url: 'bab-%d/index.html'," % num)
    lines.append("    storageKey: 'ikuzebab%d-v1'" % num)
    lines.append('  },')
lines.append('];')
new_block = '\n'.join(lines)

# Baca index.html
with open(INDEX, 'r', encoding='utf-8') as f:
    html = f.read()

# Ganti blok CHAPTERS lama (dari 'const CHAPTERS = [' sampai '];' pertama sesudahnya)
pattern = re.compile(r'const CHAPTERS = \[.*?\];', re.DOTALL)
if not pattern.search(html):
    raise SystemExit('ERROR: blok "const CHAPTERS = [...]" tidak ditemukan di index.html')

html = pattern.sub(lambda m: new_block, html, count=1)

with open(INDEX, 'w', encoding='utf-8') as f:
    f.write(html)

print('OK -> index.html kini berisi %d bab.' % len(DATA))
