from flask import Flask, request, jsonify, render_template
from app.predict import run_inference
import os

app = Flask(__name__, 
            template_folder='../templates',
            static_folder='../static')

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return jsonify({'error': 'Tidak ada file yang diupload'}), 400
    
    file = request.files['image']
    nama_jalan = request.form.get('nama_jalan', '')
    kota = request.form.get('kota', '')
    provinsi = request.form.get('provinsi', '')
    keterangan = request.form.get('keterangan', '')
    
    if file.filename == '':
        return jsonify({'error': 'File kosong'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Format file tidak didukung'}), 400
    
    # Simpan file upload
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    
    # Jalankan deteksi
    detections, result_path, summary, severity, penanganan = run_inference(filepath)
    
    return jsonify({
        'detections': detections,
        'result_image': result_path,
        'total': len(detections),
        'summary': summary,
        'severity': severity,
        'penanganan': penanganan,
        'lokasi': {
            'nama_jalan': nama_jalan,
            'kota': kota,
            'provinsi': provinsi,
            'keterangan': keterangan
        }
    })

if __name__ == '__main__':
    app.run(debug=True)