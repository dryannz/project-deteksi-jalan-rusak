# val_only.py
from ultralytics import YOLO

PROJECT_PATH = 'models/runs/segment/road-damage-v1'

# Load model terbaik yang sudah tersimpan
model = YOLO(f'{PROJECT_PATH}/weights/best.pt')

# Jalankan validasi
metrics = model.val(
    data='dataset.yaml',
    project=PROJECT_PATH,
    name='val_check',
    exist_ok=True,
)

print(f"\n--- Box (Deteksi) ---")
print(f"mAP50     : {metrics.box.map50:.3f}")
print(f"mAP50-95  : {metrics.box.map:.3f}")
print(f"Precision : {metrics.box.p.mean():.3f}")
print(f"Recall    : {metrics.box.r.mean():.3f}")

print(f"\n--- Mask (Segmentasi) ---")
print(f"mAP50     : {metrics.seg.map50:.3f}")
print(f"mAP50-95  : {metrics.seg.map:.3f}")
print(f"Precision : {metrics.seg.p.mean():.3f}")
print(f"Recall    : {metrics.seg.r.mean():.3f}")