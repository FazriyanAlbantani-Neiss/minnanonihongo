#!/usr/bin/env python3
"""
inject_popup.py
---------------
Menginjeksi popup komunitas (popup-snippet.html) ke dalam SEMUA halaman:
  - index.html
  - bab-1/index.html ... bab-50/index.html

Popup disisipkan tepat sebelum </body>. Aman dijalankan berulang (idempotent):
bila popup sudah ada di sebuah file, file itu dilewati.
"""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SNIPPET_FILE = os.path.join(ROOT, 'popup-snippet.html')

# Penanda unik di awal snippet supaya kita bisa deteksi keberadaannya
MARKER = 'id="community-popup"'

with open(SNIPPET_FILE, 'r', encoding='utf-8') as f:
    snippet = f.read().strip() + '\n'

# Kumpulkan target: index.html + 50 bab + referensi
targets = [os.path.join(ROOT, 'index.html')]
for i in range(1, 51):
    targets.append(os.path.join(ROOT, 'bab-{}'.format(i), 'index.html'))
targets.append(os.path.join(ROOT, 'referensi', 'index.html'))

injected = 0
skipped = 0
missing = 0

for path in targets:
    rel = os.path.relpath(path, ROOT)
    if not os.path.isfile(path):
        print('  [MISSING] {}'.format(rel))
        missing += 1
        continue

    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    if MARKER in html:
        print('  [skip]    {} (popup sudah ada)'.format(rel))
        skipped += 1
        continue

    # Sisipkan tepat sebelum </body> (case-insensitive, ambil kecocokan pertama)
    pattern = re.compile(r'</body>', re.IGNORECASE)
    match = pattern.search(html)
    if not match:
        print('  [ERROR]   {} tidak ada </body> -> dilewati'.format(rel))
        missing += 1
        continue

    insert_at = match.start()
    new_html = html[:insert_at] + snippet + '\n' + html[insert_at:]

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)

    print('  [inject]  {}'.format(rel))
    injected += 1

print('\nSelesai. diinjeksi: {} | dilewati: {} | bermasalah: {}'.format(injected, skipped, missing))
