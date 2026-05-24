import cv2
import os
import numpy as np
from datetime import datetime

CLASS_COLORS = {
    'pothole': (0, 0, 255),
    'crack': (0, 165, 255),
}

def generate_filename(original_filename):
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    ext = original_filename.rsplit('.', 1)[1].lower()
    return f"{timestamp}.{ext}"

def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def draw_boxes(image_path, detections):
    img = cv2.imread(image_path)
    for det in detections:
        cls = det['class']
        conf = det['confidence']
        x1, y1, x2, y2 = [int(v) for v in det['bbox']]
        color = CLASS_COLORS.get(cls, (255, 255, 255))
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
        label = f"{cls} {conf}%"
        (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 1)
        cv2.rectangle(img, (x1, y1 - h - 10), (x1 + w + 8, y1), color, -1)
        cv2.putText(img, label, (x1 + 4, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    return img

def get_damage_summary(detections):
    summary = {}
    for det in detections:
        cls = det['class']
        if cls not in summary:
            summary[cls] = {
                'count': 0,
                'avg_confidence': 0,
                'confidences': []
            }
        summary[cls]['count'] += 1
        summary[cls]['confidences'].append(det['confidence'])
    for cls in summary:
        confs = summary[cls]['confidences']
        summary[cls]['avg_confidence'] = round(sum(confs) / len(confs), 1)
        del summary[cls]['confidences']
    return summary

def get_severity_level(detections):
    total = len(detections)
    if total == 0:
        return {
            'level': 'Baik',
            'color': '#4caf50',
            'description': 'Tidak ada kerusakan terdeteksi'
        }
    elif total <= 2:
        return {
            'level': 'Ringan',
            'color': '#ff9800',
            'description': f'Terdeteksi {total} kerusakan ringan'
        }
    elif total <= 5:
        return {
            'level': 'Sedang',
            'color': '#ff5722',
            'description': f'Terdeteksi {total} kerusakan, perlu perhatian'
        }
    else:
        return {
            'level': 'Parah',
            'color': '#f44336',
            'description': f'Terdeteksi {total} kerusakan, perlu perbaikan segera'
        }

def cleanup_old_files(folder, max_files=50):
    files = [
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f))
    ]
    if len(files) > max_files:
        files.sort(key=os.path.getmtime)
        for f in files[:len(files) - max_files]:
            os.remove(f)

# ↓ TAMBAHKAN DI SINI ↓
def get_penanganan(detections):
    kelas_terdeteksi = set(d['class'] for d in detections)

    penanganan_map = {
        'pothole': {
            'metode': 'Patching (Penambalan)',
            'deskripsi': 'Pengisian lubang dengan campuran aspal panas atau dingin, dipadatkan hingga rata dengan permukaan jalan',
            'prioritas': 'Tinggi',
        },
        'crack': {
            'metode': 'Crack Sealing (Penutupan Retak)',
            'deskripsi': 'Pengisian retakan menggunakan material sealant bitumen untuk mencegah air masuk dan kerusakan lebih lanjut',
            'prioritas': 'Sedang',
        },
    }

    hasil = []
    for kelas in kelas_terdeteksi:
        if kelas in penanganan_map:
            hasil.append({
                'kelas': kelas,
                **penanganan_map[kelas]
            })

    urutan = {'Tinggi': 0, 'Sedang': 1, 'Rendah': 2}
    hasil.sort(key=lambda x: urutan.get(x['prioritas'], 9))

    return hasil