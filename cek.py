# verifikasi_final_v2.py
import os

label_folder = 'data/labeled/labels'

bbox_sisa = 0
polygon_4titik = 0    # bisa kotak atau presisi 4 titik
polygon_presisi = 0   # polygon > 4 titik, pasti dari Label Studio

for fname in os.listdir(label_folder):
    if not fname.endswith('.txt'):
        continue
    filepath = os.path.join(label_folder, fname)
    if not os.path.isfile(filepath):
        continue
    with open(filepath) as f:
        lines = [l.strip() for l in f if l.strip()]
    for line in lines:
        parts = line.split()
        if len(parts) == 5:
            bbox_sisa += 1
        elif len(parts) == 9:
            polygon_4titik += 1   # 4 titik — bisa presisi atau kotak
        elif len(parts) > 9:
            polygon_presisi += 1  # > 4 titik — pasti presisi

print(f"🔴 Bbox belum terkonversi     : {bbox_sisa}")
print(f"🟡 Polygon 4 titik            : {polygon_4titik}")
print(f"✅ Polygon presisi (>4 titik) : {polygon_presisi}")

if bbox_sisa == 0:
    print("\n✅ Tidak ada bbox tersisa!")
if polygon_4titik > 0:
    print(f"\n⚠️  {polygon_4titik} label polygon 4 titik")
