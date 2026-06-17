#!/usr/bin/env python3
"""
add_romaji.py
-------------
Menambahkan romaji (cara baca) di bawah SETIAP kata Jepang di tabel referensi
yang belum punya romaji. Target: orang awam yang belum paham kanji tetap bisa baca.

Cara kerja: mencari pola <span class="jp-cell">KATA</span></td> (tanpa <span class="ro">
setelahnya), lalu menyisipkan <span class="ro">romaji</span>.
"""
import re

FILE = '/home/user/minnanonihongo/referensi/index.html'

# ===== KAMUS ROMAJI LENGKAP =====
ROMAJI = {
    # --- Master table: 書く (kaku) ---
    '書く':'kaku','書きます':'kakimasu','書かない':'kakanai','書いて':'kaite','書いた':'kaita',
    '書ける':'kakeru','書かれる':'kakareru','書かせる':'kakaseru','書け':'kake','書けば':'kakeba',
    '書いたら':'kaitara','書こう':'kakou',
    # --- 飲む (nomu) ---
    '飲む':'nomu','飲みます':'nomimasu','飲まない':'nomanai','飲んで':'nonde','飲んだ':'nonda',
    '飲める':'nomeru','飲まれる':'nomareru','飲ませる':'nomaseru','飲め':'nome','飲めば':'nomeba',
    '飲んだら':'nondara','飲もう':'nomou',
    # --- 話す (hanasu) ---
    '話す':'hanasu','話します':'hanashimasu','話さない':'hanasanai','話して':'hanashite',
    '話した':'hanashita','話せる':'hanaseru','話される':'hanasareru','話させる':'hanasaseru',
    '話せ':'hanase','話せば':'hanaseba','話したら':'hanashitara','話そう':'hanasou',
    # --- 食べる (taberu) ---
    '食べる':'taberu','食べます':'tabemasu','食べない':'tabenai','食べて':'tabete','食べた':'tabeta',
    '食べられる':'taberareru','食べさせる':'tabesaseru','食べろ':'tabero','食べれば':'tabereba',
    '食べたら':'tabetara','食べよう':'tabeyou',
    # --- する (suru) ---
    'する':'suru','します':'shimasu','しない':'shinai','して':'shite','した':'shita',
    'できる':'dekiru','される':'sareru','させる':'saseru','しろ':'shiro','すれば':'sureba',
    'したら':'shitara','しよう':'shiyou',
    # --- 来る (kuru) ---
    '来る':'kuru','来ます':'kimasu','来ない':'konai','来て':'kite','来た':'kita',
    '来られる':'korareru','来させる':'kosaseru','来い':'koi','来れば':'kureba',
    '来たら':'kitara','来よう':'koyou',

    # --- Sifat-i (高い takai) ---
    '高い':'takai','高いです':'takai desu','高くない':'takakunai','高くないです':'takakunai desu',
    '高かった':'takakatta','高くなかった':'takakunakatta','高くて':'takakute','高く':'takaku',
    # --- Sifat-na (静か shizuka) ---
    '静かです':'shizuka desu','静かじゃありません':'shizuka ja arimasen',
    '静かじゃありませんでした':'shizuka ja arimasen deshita','静かでした':'shizuka deshita',
    '静かで':'shizuka de','静かな部屋':'shizuka na heya','静かだ':'shizuka da',

    # --- Biasa forms ---
    '書きません':'kakimasen','書きました':'kakimashita','書きませんでした':'kakimasen deshita',
    '書かなかった':'kakanakatta','書きますか':'kakimasu ka','書く？':'kaku?',
    '学生です':'gakusei desu','学生だ':'gakusei da',

    # --- Bentuk table ---
    '書いてください':'kaite kudasai','書かない / 書くな':'kakanai / kakuna',
    '書いたことがある':'kaita koto ga aru',

    # --- Keigo ---
    '行く・来る':'iku / kuru','行きます':'ikimasu','いらっしゃる':'irassharu','参る':'mairu',
    'いる':'iru','います':'imasu','おります':'orimasu',
    'なさる':'nasaru','いたす':'itasu','言う':'iu','言います':'iimasu',
    'おっしゃる':'ossharu','申す':'mousu','見る':'miru','見ます':'mimasu',
    'ご覧になる':'goran ni naru','拝見する':'haiken suru',
    '食べる・飲む':'taberu / nomu','食べます':'tabemasu','召し上がる':'meshiagaru',
    'いただく':'itadaku','聞く':'kiku','聞きます':'kikimasu','伺う':'ukagau',
    '会う':'au','会います':'aimasu','お目にかかる':'ome ni kakaru',
    '知っている':'shitte iru','知っています':'shitte imasu','ご存じです':'gozonji desu',
    '存じております':'zonjite orimasu','もらう':'morau','もらいます':'moraimasu',
    'くれる':'kureru','くれます':'kuremasu','くださる':'kudasaru',

    # --- Partikel examples ---
    '私は学生です':'watashi wa gakusei desu','私も学生です':'watashi mo gakusei desu',
    '私の本':'watashi no hon','ご飯を食べる':'gohan o taberu',
    '7時に学校に行く':'shichiji ni gakkou ni iku','バスで行く':'basu de iku',
    '友達と行く':'tomodachi to iku','日本へ行く':'nihon e iku','車がある':'kuruma ga aru',
    '9時から':'kuji kara','5時まで':'goji made','りんごやみかん':'ringo ya mikan',
    'いい天気ですね':'ii tenki desu ne','一つしかない':'hitotsu shika nai',

    # --- Counter khusus: 人 (nin) ---
    '一人':'hitori','二人':'futari','三人':'sannin','四人':'yonin',
    '六人':'rokunin','八人':'hachinin','十人':'juunin',
    # --- Counter: 枚 (mai) ---
    '一枚':'ichimai','二枚':'nimai','三枚':'sanmai','四枚':'yomai',
    '六枚':'rokumai','八枚':'hachimai','十枚':'jumai',
    # --- Counter: 本 (hon) ---
    '一本':'ippon','二本':'nihon','三本':'sanbon','四本':'yonhon',
    '六本':'roppon','八本':'happon','十本':'juppon',
    # --- Counter: 回 (kai) ---
    '一回':'ikkai','二回':'nikai','三回':'sankai','四回':'yonkai',
    '六回':'rokkai','八回':'hakkai','十回':'jukkai',
    # --- Counter: 台 (dai) ---
    '一台':'ichidai','二台':'nidai','三台':'sandai','四台':'yondai',
    '六台':'rokudai','八台':'hachidai','十台':'judai',

    # --- Te-form patterns ---
    '〜てください':'~te kudasai','〜ています':'~te imasu','〜てもいいです':'~te mo ii desu',
    '〜てはいけません':'~te wa ikemasen','〜てから':'~te kara','〜てしまいます':'~te shimaimasu',
    '〜てあります':'~te arimasu','〜ておきます':'~te okimasu','〜てみます':'~te mimasu',
    '〜てきます':'~te kimasu',
    # --- Te-form examples ---
    '食べています':'tabete imasu','帰ってもいいです':'kaette mo ii desu',
    '吸ってはいけません':'sutte wa ikemasen','食べてから':'tabete kara',
    '食べてしまいました':'tabete shimaimashita','貼ってあります':'hatte arimasu',
    '買っておきます':'katte okimasu','食べてみます':'tabete mimasu',
    '買ってきます':'katte kimasu',

    # --- Te-form rule examples (compound with arrow) ---
    '買う→買って':'kau→katte','待つ→待って':'matsu→matte',
    '飲む→飲んで':'nomu→nonde','遊ぶ→遊んで':'asobu→asonde',
    '書く→書いて':'kaku→kaite','泳ぐ→泳いで':'oyogu→oyoide',
    '話す→話して':'hanasu→hanashite',

    # --- dash placeholder ---
    '—':'',
}

with open(FILE, 'r', encoding='utf-8') as f:
    html = f.read()

added = 0
missing_keys = []

def replace_cell(match):
    """Cari <span class="jp-cell">WORD</span></td> tanpa romaji, tambahkan romaji."""
    global added
    full = match.group(0)
    word = match.group(1)
    closing = match.group(2)  # </td> or </th>

    if word in ROMAJI:
        ro = ROMAJI[word]
        if ro:  # jangan tambahkan span kosong untuk '—'
            replacement = '<span class="jp-cell">' + word + '</span><span class="ro">' + ro + '</span>' + closing
            added += 1
            return replacement
        else:
            return full  # biarkan '—' tanpa romaji
    else:
        if word not in missing_keys:
            missing_keys.append(word)
        return full

# Pattern: jp-cell diikuti langsung </td> atau </th> (tanpa romaji di antaranya)
pattern = re.compile(r'<span class="jp-cell">([^<]+)</span>(</td>|</th>)')
html = pattern.sub(replace_cell, html)

with open(FILE, 'w', encoding='utf-8') as f:
    f.write(html)

print('Romaji ditambahkan:', added, 'sel')
if missing_keys:
    print('PERINGATAN - kata tanpa romaji (perlu ditambah manual):')
    for k in missing_keys:
        print('   ', repr(k))
else:
    print('Semua kata Jepang sudah punya romaji! ✓')
