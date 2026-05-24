from ultralytics import YOLO
import cv2
import os
from app.utils import generate_filename, get_damage_summary, get_severity_level, cleanup_old_files, get_penanganan

model = YOLO('models/runs/detect/road-damage-v1/weights/best.pt')

def run_inference(image_path):
    results = model(image_path, conf=0.4)[0]
    
    detections = []
    for box in results.boxes:
        detections.append({
            'class': results.names[int(box.cls)],
            'confidence': round(float(box.conf) * 100, 1),
            'bbox': box.xyxy[0].tolist()
        })
    
    # Simpan gambar hasil anotasi
    annotated = results.plot()
    filename = os.path.basename(image_path)
    out_path = f'static/uploads/result_{filename}'
    cv2.imwrite(out_path, annotated)
    
    # Buat ringkasan dan tingkat keparahan
    summary = get_damage_summary(detections)
    severity = get_severity_level(detections)
    penanganan = get_penanganan(detections)
    
    # Bersihkan file lama
    cleanup_old_files('static/uploads', max_files=50)
    
    return detections, out_path, summary, severity, penanganan

