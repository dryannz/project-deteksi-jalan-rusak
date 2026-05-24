# clean_labels.py
import os

# Mapping kelas lama ke baru
# 0=crack → 0, 1=patching → hapus, 2=pothole → 1, 3=rutting → hapus
KEEP_MAP = {
    0: 0,  # crack tetap index 0
    2: 1,  # pothole jadi index 1
}

folders = [
    'data/labeled/labels/train',
    'data/labeled/labels/val',
    'data/labeled/labels/test',
]

for folder in folders:
    if not os.path.exists(folder):
        continue
    for fname in os.listdir(folder):
        if not fname.endswith('.txt'):
            continue
        
        filepath = os.path.join(folder, fname)
        with open(filepath, 'r') as f:
            lines = f.readlines()
        
        new_lines = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            old_idx = int(parts[0])
            
            # Hanya simpan kelas yang di-keep
            if old_idx in KEEP_MAP:
                parts[0] = str(KEEP_MAP[old_idx])
                new_lines.append(' '.join(parts))
        
        # Tulis ulang file
        with open(filepath, 'w') as f:
            f.write('\n'.join(new_lines))
        
        # Kalau file jadi kosong (tidak ada label yang di-keep)
        # biarkan saja, YOLO bisa handle file kosong

print("Selesai! Label sudah dibersihkan.")

# Cek distribusi baru
print("\nDistribusi label baru:")
count = {0: 0, 1: 0}
for folder in folders:
    if not os.path.exists(folder):
        continue
    for fname in os.listdir(folder):
        if not fname.endswith('.txt'):
            continue
        with open(os.path.join(folder, fname)) as f:
            for line in f:
                line = line.strip()
                if line:
                    idx = int(line.split()[0])
                    count[idx] = count.get(idx, 0) + 1

print(f"  index 0 (crack)   : {count.get(0, 0)} label")
print(f"  index 1 (pothole) : {count.get(1, 0)} label")