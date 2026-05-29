import os
from collections import defaultdict

CLASS_NAMES = {0: 'crack', 1: 'pothole'}

folders = {
    'train': 'data/labeled/labels/train',
    'val':   'data/labeled/labels/val',
    'test':  'data/labeled/labels/test',
}

total = defaultdict(int)

for split, folder in folders.items():
    count = defaultdict(int)
    n_files = 0

    if not os.path.exists(folder):
        print(f"[!] Folder tidak ditemukan: {folder}")
        continue

    for fname in os.listdir(folder):
        if not fname.endswith('.txt'):
            continue
        n_files += 1
        with open(os.path.join(folder, fname)) as f:
            for line in f:
                line = line.strip()
                if line:
                    cls = int(line.split()[0])
                    count[cls] += 1
                    total[cls] += 1

    print(f"\n📁 {split.upper()} ({n_files} gambar)")
    for cls_id, cls_name in CLASS_NAMES.items():
        print(f"   {cls_name:10s} : {count[cls_id]} label")

print(f"\n📊 TOTAL KESELURUHAN")
for cls_id, cls_name in CLASS_NAMES.items():
    print(f"   {cls_name:10s} : {total[cls_id]} label")

# Cek rasio balance
t = sum(total.values())
if t > 0:
    print(f"\n⚖️  RASIO")
    for cls_id, cls_name in CLASS_NAMES.items():
        pct = total[cls_id] / t * 100
        print(f"   {cls_name:10s} : {pct:.1f}%")