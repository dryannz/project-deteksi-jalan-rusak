from ultralytics import YOLO
import cv2
import os
from app.utils import generate_filename, get_damage_summary, get_severity_level, cleanup_old_files, get_penanganan

model = YOLO('models/runs/segment/road-damage-v1/weights/best.pt')

def run_inference(image_path):
    results = model(image_path, conf=0.4)[0]
    
    detections = []
    for i, box in enumerate(results.boxes):
        det = {
            'class': results.names[int(box.cls)],
            'confidence': round(float(box.conf) * 100, 1),
            'bbox': box.xyxy[0].tolist(),
            'has_mask': False,
            'polygon': None
        }

        # Ambil polygon jika model segmentasi dan mask tersedia
        if results.masks is not None and i < len(results.masks.xy):
            det['has_mask'] = True
            det['polygon'] = results.masks.xy[i].tolist()  # list of [x, y] points

        detections.append(det)
    
    # Simpan gambar hasil anotasi (otomatis render mask jika ada)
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