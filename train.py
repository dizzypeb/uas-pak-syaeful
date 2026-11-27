KAGGLE_DATASET_URL = "https://www.kaggle.com/datasets/mdsultanulislamovi/student-stress-monitoring-datasets"

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.metrics import confusion_matrix
import joblib

print(f"Menggunakan dataset dari: {KAGGLE_DATASET_URL}")

# Membaca data CSV
df = pd.read_csv("https://raw.githubusercontent.com/dizzypeb/Praktikum_CSV/refs/heads/main/StressLevelDataset.csv")

# X adalah semua kolom KECUALI 'stress_level' (20 fitur)
X = df.drop(columns=["stress_level"])

# y adalah kolom target yang ingin ditebak (0, 1, 2)
y = df["stress_level"]

# 80% data untuk belajar (train), 20% untuk ujian (test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Inisialisasi model
model = RandomForestClassifier(n_estimators=100, random_state=42)

# Proses belajar/training model
model.fit(X_train, y_train)

# Evaluasi pada data uji
y_pred = model.predict(X_test)
akurasi = accuracy_score(y_test, y_pred)

print(f"Akurasi Model pada Data Uji: {akurasi * 100:.2f}%")
print("\nLaporan Klasifikasi:")
print(classification_report(y_test, y_pred))

# Tambahkan ini di bawah print classification_report:
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Simpan model ke file .pkl agar bisa dipakai di Django
joblib.dump(model, "model_stress.pkl")
print("Model berhasil disimpan sebagai 'model_stress.pkl'")