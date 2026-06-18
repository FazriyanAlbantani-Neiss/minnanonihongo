#!/usr/bin/env python3
"""
update_popup.py
---------------
Script untuk memperbarui popup komunitas di SEMUA halaman
dengan cara yang terpusat.

Cara kerja:
1. Baca master popup dari popup-snippet.html
2. Hapus popup lama yang sudah ada di setiap file (jika ada)
3. Sisipkan versi terbaru tepat sebelum </body>

Jadi: cukup edit popup-snippet.html, lalu jalankan script ini.
Semua halaman akan otomatis pakai versi terbaru.
"""

import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SNIPPET_FILE = os.path.join(ROOT, 'popup-snippet.html')

# Marker untuk mendeteksi popup lama
MARKER = 'id="community-popup"'

with open(SNIPPET_FILE, 'r', encoding='utf-8') as f:
    new_snippet = f.read().strip() + '\n'

# Target files
targets = [os.path.join(ROOT, 'index.html')]
for i in range(1, 51):
    targets.append(os.path.join(ROOT, f'bab-{i}', 'index.html'))
targets.append(os.path.join(ROOT, 'referensi', 'index.html'))

updated = 0
skipped = 0
missing = 0

print("🔄 Memperbarui popup di semua halaman...\n")

for path in targets:
    rel = os.path.relpath(path, ROOT)
    
    if not os.path.isfile(path):
        print(f"  [MISSING] {rel}")
        missing += 1
        continue

    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # Hapus popup lama jika ada (dari marker sampai akhir script popup)
    if MARKER in html:
        # Hapus seluruh blok popup lama (dari komentar sampai script penutup)
        # Pola: mulai dari komentar popup sampai script penutup
        pattern = re.compile(
            r'<!--\s*=\s*POPUP KOMUNITAS.*?script>\s*\n',
            re.DOTALL | re.IGNORECASE
        )
        html = pattern.sub('', html)
        print(f"  [replace] {rel}")
    else:
        print(f"  [new]     {rel}")

    # Sisipkan popup baru tepat sebelum </body>
    pattern_body = re.compile(r'</body>', re.IGNORECASE)
    match = pattern_body.search(html)
    
    if not match:
        print(f"  [ERROR]   {rel} tidak ada </body>")
        missing += 1
        continue

    insert_pos = match.start()
    new_html = html[:insert_pos] + new_snippet + html[insert_pos:]

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)

    updated += 1

print(f"\n✅ Selesai!")
print(f"   Diperbarui: {updated}")
print(f"   Bermasalah: {missing}")
print(f"\n💡 Sekarang popup sudah terpusat. Edit hanya di popup-snippet.html")