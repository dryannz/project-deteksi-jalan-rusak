from ultralytics import YOLO

PROJECT_PATH = 'C:/xampp/htdocs/project-deteksi-jalan-rusak/models/runs/segment'

# Load model YOLOv8
model = YOLO('yolo11m-seg.pt')  # otomatis download jika belum ada


# Mulai training
results = model.train(
    data='dataset.yaml',        # path ke file dataset.yaml
    epochs=120,                 # jumlah epoch (bisa dinaikkan ke 100 jika mau lebih akurat)
    imgsz=640,                  # ukuran gambar saat training
    batch=8,                    # kurangi ke 4 jika RAM tidak cukup
    patience=40,                # stop otomatis jika tidak ada peningkatan setelah 30 epoch
    save=True,                  # simpan model hasil training
    project=PROJECT_PATH,       # folder penyimpanan hasil
    name='road-damage-v2',      # nama folder hasil training
    exist_ok=True,              # tidak error jika folder sudah ada
    pretrained=True,            # gunakan bobot pretrained
    optimizer='SGD',            # optimizer
    lr0=0.005,                  # learning rate awal
    lrf=0.01,                   # learning rate akhir
    momentum=0.937,
    weight_decay=0.0005,
    warmup_epochs=3.0,
    warmup_momentum=0.8,
    device='cpu',               # pakai 'cpu' jika tidak ada GPU, atau '0' jika ada GPU
    workers=2,                  # jumlah worker untuk load data
    verbose=True,               # tampilkan detail training
    task='segment',

    #augmentasi
    hsv_h=0.015,
    hsv_s=0.7,
    hsv_v=0.4,
    flipud=0.5,
    fliplr=0.5,
    mosaic=1.0,
    mixup=0.2,
    copy_paste=0.3,
    degrees=15.0,
    translate=0.1,
    scale=0.5,  
)

print("\n Training selesai!")
print(f"Model terbaik tersimpan di: {PROJECT_PATH}/road-damage-v2/weights/best.pt")

# Evaluasi model setelah training
print("\n Memulai evaluasi model...")
metrics = model.val(
    project=PROJECT_PATH,        # sama dengan training
    name='road-damage-v2/val',   # masuk ke dalam folder model
    exist_ok=True,
)

print(f"\n--- Mask (Segmentasi) ---")
print(f"mAP50     : {metrics.seg.map50:.3f}")
print(f"mAP50-95  : {metrics.seg.map:.3f}")
print(f"Precision : {metrics.seg.p.mean():.3f}")
print(f"Recall    : {metrics.seg.r.mean():.3f}")