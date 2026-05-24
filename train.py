from ultralytics import YOLO
import os

# Load model YOLOv8
model = YOLO('yolov8s.pt')  # otomatis download jika belum ada

# Mulai training
results = model.train(
    data='dataset.yaml',        # path ke file dataset.yaml
    epochs=100,                  # jumlah epoch (bisa dinaikkan ke 100 jika mau lebih akurat)
    imgsz=640,                  # ukuran gambar saat training
    batch=8,                    # kurangi ke 4 jika RAM tidak cukup
    patience=30,                # stop otomatis jika tidak ada peningkatan setelah 30 epoch
    save=True,                  # simpan model hasil training
    project='C:/xampp/htdocs/project-deteksi-jalan-rusak/models/runs/detect',      # folder penyimpanan hasil
    name='road-damage-v1',      # nama folder hasil training
    exist_ok=True,              # tidak error jika folder sudah ada
    pretrained=True,            # gunakan bobot pretrained
    optimizer='Adam',           # optimizer
    lr0=0.001,                  # learning rate awal
    device='cpu',               # pakai 'cpu' jika tidak ada GPU, atau '0' jika ada GPU
    workers=2,                  # jumlah worker untuk load data
    verbose=True,           # tampilkan detail training

    #augmentasi
    hsv_h=0.015,
    hsv_s=0.7,
    hsv_v=0.4,
    flipud=0.3,
    fliplr=0.5,
    mosaic=1.0,
    mixup=0.1,
    copy_paste=0.1,
)

print("\n Training selesai!")
print(f"Model terbaik tersimpan di: models/runs/road-damage-v1/weights/best.pt")

# Evaluasi model setelah training
print("\n Memulai evaluasi model...")
metrics = model.val()
print(f"mAP50     : {metrics.box.map50:.3f}")
print(f"mAP50-95  : {metrics.box.map:.3f}")
print(f"Precision : {metrics.box.p.mean():.3f}")
print(f"Recall    : {metrics.box.r.mean():.3f}")