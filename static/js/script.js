const fileInput = document.getElementById('fileInput');
const imgPreview = document.getElementById('imgPreview');
const btnDetect = document.getElementById('btnDetect');
const uploadZone = document.getElementById('uploadZone');

fileInput.addEventListener('change', function (e) {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = function (e) {
        document.getElementById('imgPreview').src = e.target.result;
        document.getElementById('previewWrapper').style.display = 'block'; // ← tampilkan wrapper
        uploadZone.style.display = 'none';
        btnDetect.disabled = false;
    };
    reader.readAsDataURL(file);
    resetResult();
});

uploadZone.addEventListener('dragover', function (e) {
    e.preventDefault();
    uploadZone.classList.add('dragover');
});
uploadZone.addEventListener('dragleave', function () {
    uploadZone.classList.remove('dragover');
});
uploadZone.addEventListener('drop', function (e) {
    e.preventDefault();
    uploadZone.classList.remove('dragover');
    const file = e.dataTransfer.files[0];
    if (file && file.type.startsWith('image/')) {
        const dt = new DataTransfer();
        dt.items.add(file);
        fileInput.files = dt.files;
        fileInput.dispatchEvent(new Event('change'));
    }
});

function resetResult() {
    document.getElementById('resultPlaceholder').style.display = 'flex';
    document.getElementById('resultContent').style.display = 'none';
}

function resetUpload() {
    fileInput.value = '';
    document.getElementById('imgPreview').src = '';
    document.getElementById('previewWrapper').style.display = 'none'; // ← sembunyikan wrapper
    uploadZone.style.display = 'block';
    btnDetect.disabled = true;
    resetResult();
}

function showToast(msg) {
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 2500);
}

function getDotClass(cls) {
    if (cls === 'pothole') return 'dot-pothole';
    if (cls === 'crack') return 'dot-crack';
    return 'dot-default';
}

function getPrioClass(prioritas) {
    if (prioritas === 'Tinggi') return 'prio-tinggi';
    if (prioritas === 'Sedang') return 'prio-sedang';
    return 'prio-rendah';
}

async function detectImage() {
    const file = fileInput.files[0];
    if (!file) return;
    const namaJalan = document.getElementById('namaJalan').value.trim();
    const kota = document.getElementById('kota').value.trim();
    const provinsi = document.getElementById('provinsi').value.trim();
    const keterangan = document.getElementById('keterangan').value.trim();

    btnDetect.disabled = true;
    document.getElementById('loadingSpin').style.display = 'block';
    document.getElementById('btnIcon').style.display = 'none';
    document.getElementById('btnText').textContent = 'Memproses...';

    const formData = new FormData();
    formData.append('image', file);
    formData.append('nama_jalan', namaJalan);
    formData.append('kota', kota);
    formData.append('provinsi', provinsi);
    formData.append('keterangan', keterangan);

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();
        if (data.error) {
            showToast('Error: ' + data.error);
            return;
        }

        document.getElementById('resultPlaceholder').style.display = 'none';
        document.getElementById('resultContent').style.display = 'block';
        document.getElementById('resultImg').src = '/' + data.result_image + '?t=' + Date.now();
        document.getElementById('statTotal').textContent = data.total;

        const jenis = new Set(data.detections.map(d => d.class)).size;
        document.getElementById('statJenis').textContent = jenis;

        const sev = data.severity;
        const badge = document.getElementById('severityBadge');
        badge.className = 'severity-badge';
        const sevClass = {
            'Baik': 'sev-baik',
            'Ringan': 'sev-ringan',
            'Sedang': 'sev-sedang',
            'Parah': 'sev-parah'
        };
        badge.classList.add(sevClass[sev.level] || 'sev-ringan');
        document.getElementById('severityText').textContent = 'Tingkat: ' + sev.level + ' — ' + sev
            .description;

        // Detail deteksi
        const list = document.getElementById('detectionList');
        list.innerHTML = '';
        if (data.total === 0) {
            list.innerHTML =
                '<div style="text-align:center;color:var(--text3);font-size:13px;padding:14px 0">Tidak ada kerusakan terdeteksi</div>';
        } else {
            data.detections.forEach((d, i) => {
                list.innerHTML += `
            <div class="detection-item">
              <div class="det-left">
                <div class="det-dot ${getDotClass(d.class)}"></div>
                <span class="det-class">${i+1}. ${d.class}</span>
              </div>
              <span class="det-conf">${d.confidence}%</span>
            </div>`;
            });
        }

        // Penanganan
        const pList = document.getElementById('penangananList');
        pList.innerHTML = '';
        if (!data.penanganan || data.penanganan.length === 0) {
            pList.innerHTML =
                '<div style="text-align:center;color:var(--text3);font-size:13px;padding:14px 0">Tidak ada rekomendasi penanganan</div>';
        } else {
            data.penanganan.forEach(p => {
                const prioClass = getPrioClass(p.prioritas);
                pList.innerHTML += `
            <div class="penanganan-item">
              <div class="penanganan-header">
                <div class="penanganan-kelas">
                  <div class="det-dot ${getDotClass(p.kelas)}"></div>
                  ${p.kelas}
                </div>
                <span class="prioritas-badge ${prioClass}">Prioritas ${p.prioritas}</span>
              </div>
              <div class="penanganan-body">
                <div class="penanganan-metode">${p.metode}</div>
                <div class="penanganan-desc">${p.deskripsi}</div>
              </div>
            </div>`;
            });
        }

        // Info lokasi
        const now = new Date();
        const tgl = now.toLocaleDateString('id-ID', {
            day: '2-digit',
            month: 'long',
            year: 'numeric'
        });
        const jam = now.toLocaleTimeString('id-ID', {
            hour: '2-digit',
            minute: '2-digit'
        });

        document.getElementById('infoLokasi').innerHTML =
            `
        <div class="info-row"><span class="info-key">Nama Jalan</span><span class="info-val">${namaJalan || '-'}</span></div>
        <div class="info-row"><span class="info-key">Kota</span><span class="info-val">${kota || '-'}</span></div>
        <div class="info-row"><span class="info-key">Provinsi</span><span class="info-val">${provinsi || '-'}</span></div>`;

        document.getElementById('infoWaktu').innerHTML = `
        <div class="info-row"><span class="info-key">Tanggal</span><span class="info-val">${tgl}</span></div>
        <div class="info-row"><span class="info-key">Jam</span><span class="info-val">${jam}</span></div>`;

        document.getElementById('infoKeterangan').innerHTML = keterangan ?
            `<div style="font-size:12px;color:var(--text);line-height:1.6">${keterangan}</div>` :
            `<div class="empty-info">Tidak ada keterangan</div>`;

        showToast('Deteksi selesai — ' + data.total + ' kerusakan ditemukan');

    } catch (err) {
        showToast('Terjadi kesalahan: ' + err.message);
    } finally {
        btnDetect.disabled = false;
        document.getElementById('loadingSpin').style.display = 'none';
        document.getElementById('btnIcon').style.display = 'block';
        document.getElementById('btnText').textContent = 'Deteksi Kerusakan';
    }
}