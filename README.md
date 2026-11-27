# Nama Alplikasi : Sistem Cerdas Klasifikasi Tingkat Stres Mahasiswa

## Masalah yang Diselesaikan
Tekanan pada beban studi, gangguan pola tidur, masalah adaptasi sosial, serta kekhawatiran karir masa depan sering kali memicu stres berkepanjangan pada kalangan mahasiswa. Jika tidak dideteksi sejak dini, stres dapat menurunkan performa akademik dan mengganggu kesehatan mental. Sistem cerdas ini dibangun untuk mendeteksi tingkat stres mahasiswa (Rendah, Sedang, atau Tinggi) berdasarkan 20 indikator multi-faktor sehingga dapat diberikan rekomendasi tindakan preventif yang tepat.

## Dataset
Sumber: Kaggle (Student Stress Monitoring Datasets)
Tautan Sumber: `https://www.kaggle.com/datasets/mdsultanulislamovi/student-stress-monitoring-datasets`
Lisensi: Apache 2.0
Jumlah Data: 1.100 baris data dengan 20 fitur input dan 1 kolom target klasifikasi (`stress_level`: 0 = Rendah, 1 = Sedang, 2 = Tinggi).

## Metode
Pendekatan: Supervised Learning (Multi-class Classification)
Algoritma: Random Forest Classifier (`n_estimators=100`, `random_state=42`)
Validasi Data: Stratified Train/Test Split (80% Data Latih : 20% Data Uji)
Framework Aplikasi: Django Web Framework (Python, HTML, Custom CSS)

## Hasil & Evaluasi
Model diuji menggunakan 20% data uji independen (220 baris data):
Akurasi Pengujian (Accuracy Score): 89.09%

Laporan Klasifikasi:
Kelas 0 (Stres Rendah): Precision 93%, Recall 84%, F1-Score 0.88
Kelas 1 (Stres Sedang): Precision 89%, Recall 93%, F1-Score 0.91
Kelas 2 (Stres Tinggi): Precision 86%, Recall 91%, F1-Score 0.88

Confusion Matrix (220 Sampel Uji):

Prediksi Benar Kelas Rendah: 62 sampel
Prediksi Benar Kelas Sedang: 67 sampel
Prediksi Benar Kelas Tinggi: 67 sampel

## Cara Menjalankan

1. Instalasi Pustaka Dependensi:
pip install django pandas scikit-learn joblib

2. Melatih Model Machine Learning:
python train.py

3. Menjalankan Server Web Django:

python manage.py runserver

Buka peramban di alamat `http://127.0.0.1:8000/`

## Refleksi Singkat
Apa yang Berhasil: Model Random Forest berhasil dilatih dengan akurasi tinggi (89%) dan terintegrasi dengan baik ke antarmuka web Django tanpa kendala teknis.

Keterbatasan: Masukan data masih bergantung pada subjektivitas pengisian kuesioner mahasiswa mandiri (self-assessment).

Rencana Perbaikan: Menerapkan reduksi fitur (Feature Selection) untuk menyederhanakan 20 indikator menjadi 5–7 faktor paling dominan saja agar pengisian lebih cepat.
