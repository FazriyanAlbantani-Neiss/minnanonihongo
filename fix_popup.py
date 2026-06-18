#!/usr/bin/env python3
"""
fix_popup.py
------------
Membersihkan SEMUA popup duplikat dan memastikan hanya ada SATU popup
di setiap halaman. Popup diambil dari popup-snippet.html
"""

import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SNIPPET_FILE = os.path.join(ROOT, 'popup-snippet.html')

with open(SNIPPET_FILE, 'r', encoding='utf-8') as f:
    clean_snippet = f.read().strip() + '\n'

# Target files
targets = [os.path.join(ROOT, 'index.html')]
for i in range(1, 51):
    targets.append(os.path.join(ROOT, f'bab-{i}', 'index.html'))
targets.append(os.path.join(ROOT, 'referensi', 'index.html'))

fixed = 0

print("🧹 Membersihkan popup duplikat di semua halaman...\n")

for path in targets:
    rel = os.path.relpath(path, ROOT)
    
    if not os.path.isfile(path):
        print(f"  [SKIP] {rel} tidak ada")
        continue

    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    original_len = len(html)
    
    # Hapus SEMUA blok popup yang ada (berdasarkan marker)
    # Pola 1: Blok popup lengkap dari komentar sampai script penutup
    pattern1 = re.compile(
        r'<!--\s*\n\s*={5,}\s*\n\s*POPUP KOMUNITAS.*?</script>\s*\n',
        re.DOTALL | re.IGNORECASE
    )
    html = pattern1.sub('', html)
    
    # Pola 2: Blok popup tanpa komentar pembuka (jika ada sisa)
    pattern2 = re.compile(
        r'<!-- ===== STYLES \(ter-scoped di bawah #community-popup.*?</script>\s*\n',
        re.DOTALL | re.IGNORECASE
    )
    html = pattern2.sub('', html)
    
    # Pastikan tidak ada marker tersisa
    if 'id="community-popup"' in html:
        # Hapus apapun yang mengandung marker ini
        pattern3 = re.compile(
            r'<!--.*?community-popup.*?</script>',
            re.DOTALL | re.IGNORECASE
        )
        html = pattern3.sub('', html)

    # Sekarang sisipkan popup yang BERSIH tepat sebelum </body>
    if '</body>' in html.lower():
        # Cari posisi </body> (case insensitive)
        match = re.search(r'</body>', html, re.IGNORECASE)
        if match:
            insert_pos = match.start()
            html = html[:insert_pos] + clean_snippet + html[insert_pos:]
            print(f"  [FIXED] {rel}")
            fixed += 1
        else:
            print(f"  [ERROR] {rel} tidak ada </body>")
    else:
        print(f"  [ERROR] {rel} tidak ada </body>")

    # Tulis ulang file
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)

print(f"\n✅ Selesai! {fixed} file berhasil dibersihkan dan diperbarui.")
print(f"   Sekarang setiap halaman hanya punya 1 popup.")