# Sistem Pakar Diagnosis Kerusakan Komputer (Forward Chaining + CF)
## Menjalankan
    pip install -r requirements.txt
    python app.py     # buka http://127.0.0.1:5000
## File
- app.py: route Flask | inference_engine.py: Forward Chaining + CF
- knowledge_base.py: baca/simpan/validasi | knowledge.json: seluruh pengetahuan (bisa diedit di menu "Edit Pengetahuan")
- templates/: tampilan
Bobot CF = asumsi awal, perlu validasi teknisi. Penggunaan AI generatif perlu diungkapkan di laporan.
