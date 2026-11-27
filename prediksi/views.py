from django.shortcuts import render
import joblib
import pandas as pd
import os

# 1. Jalur menuju file model_stress.pkl yang ada di folder utama proyek
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'model_stress.pkl')

# 2. Muat model machine learning yang telah dilatih
model = joblib.load(MODEL_PATH)

def index(request):
    konteks = {}

    # Jika tombol "Analisis & Prediksi Tingkat Stres" ditekan oleh pengguna (Metode POST)
    if request.method == 'POST':
        # Ambil 20 nilai indikator yang dikirimkan dari formulir HTML
        data_input = {
            'anxiety_level': [float(request.POST.get('anxiety_level', 0))],
            'self_esteem': [float(request.POST.get('self_esteem', 0))],
            'mental_health_history': [float(request.POST.get('mental_health_history', 0))],
            'depression': [float(request.POST.get('depression', 0))],
            'headache': [float(request.POST.get('headache', 0))],
            'blood_pressure': [float(request.POST.get('blood_pressure', 1))],
            'sleep_quality': [float(request.POST.get('sleep_quality', 0))],
            'breathing_problem': [float(request.POST.get('breathing_problem', 0))],
            'noise_level': [float(request.POST.get('noise_level', 0))],
            'living_conditions': [float(request.POST.get('living_conditions', 0))],
            'safety': [float(request.POST.get('safety', 0))],
            'basic_needs': [float(request.POST.get('basic_needs', 0))],
            'academic_performance': [float(request.POST.get('academic_performance', 0))],
            'study_load': [float(request.POST.get('study_load', 0))],
            'teacher_student_relationship': [float(request.POST.get('teacher_student_relationship', 0))],
            'future_career_concerns': [float(request.POST.get('future_career_concerns', 0))],
            'social_support': [float(request.POST.get('social_support', 0))],
            'peer_pressure': [float(request.POST.get('peer_pressure', 0))],
            'extracurricular_activities': [float(request.POST.get('extracurricular_activities', 0))],
            'bullying': [float(request.POST.get('bullying', 0))]
        }

        # Ubah data ke bentuk DataFrame agar sama persis seperti format saat training
        df_input = pd.DataFrame(data_input)

        # Lakukan prediksi tingkat stres menggunakan model
        prediksi = model.predict(df_input)[0]

        # Tentukan label hasil, warna alert kartu, dan rekomendasi solusi
        if prediksi == 0:
            konteks['hasil'] = 'Rendah (Low Stress)'
            konteks['alert_color'] = 'success'
            konteks['saran'] = 'Kondisi fisik dan emosional dalam batas prima. Pertahankan gaya hidup sehat dan manajemen waktu yang konsisten!'
        elif prediksi == 1:
            konteks['hasil'] = 'Sedang (Moderate Stress)'
            konteks['alert_color'] = 'warning'
            konteks['saran'] = 'Mahasiswa mengalami tekanan akademik dalam batas wajar. Disarankan meluangkan waktu relaksasi, kurangi begadang, dan berdiskusi dengan teman.'
        else:
            konteks['hasil'] = 'Tinggi (High Stress)'
            konteks['alert_color'] = 'danger'
            konteks['saran'] = 'Peringatan! Mahasiswa terindikasi mengalami stres berat. Sangat disarankan berkonsultasi dengan Dosen Pembimbing Akademik atau Konselor Kampus.'

    return render(request, 'index.html', konteks)
