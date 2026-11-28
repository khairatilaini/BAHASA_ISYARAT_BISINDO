# Sistem Pengenalan Bahasa Isyarat BISINDO

## 📖 Tentang Project

Project ini merupakan aplikasi pengenalan gerakan tangan Bahasa Isyarat Indonesia (BISINDO) yang dikembangkan menggunakan teknologi Computer Vision dan Machine Learning. Aplikasi ini mampu mengenali gerakan tangan melalui kamera secara real-time dan menampilkan hasil pengenalan dalam bentuk angka, huruf, maupun kata.

Sistem menggunakan MediaPipe Hands untuk mendeteksi 21 titik landmark pada tangan. Data koordinat tersebut kemudian dinormalisasi dan diubah menjadi 84 fitur numerik yang digunakan sebagai masukan model Machine Learning.

Proses klasifikasi dilakukan menggunakan algoritma Multi-Layer Perceptron (MLP) Classifier. Model yang telah dilatih kemudian diintegrasikan dengan Flask agar hasil pengenalan dapat ditampilkan melalui website beserta nilai confidence.

## ✨ Fitur Aplikasi

- Deteksi gerakan tangan menggunakan webcam secara real-time.
- Mendeteksi maksimal dua tangan sekaligus.
- Menggunakan MediaPipe Hands untuk mendeteksi landmark tangan.
- Mengambil 21 titik koordinat pada setiap tangan.
- Melakukan normalisasi koordinat landmark.
- Menggunakan 84 fitur sebagai input model.
- Klasifikasi gerakan menggunakan MLP Classifier.
- Menampilkan hasil prediksi dan nilai confidence.
- Menampilkan kamera secara langsung melalui website.
- Menyediakan riwayat hasil deteksi.

## 🛠️ Teknologi yang Digunakan

**Bahasa Pemrograman**
- Python
- JavaScript

**Computer Vision**
- OpenCV
- MediaPipe Hands

**Machine Learning**
- Scikit-Learn
- MLP Classifier
- StandardScaler

**Backend**
- Flask

**Frontend**
- HTML5
- CSS3
- JavaScript

**Library Pendukung**
- NumPy
- Joblib

## 📂 Struktur Folder Project

Berikut merupakan struktur file yang terdapat pada repository GitHub ini:

```text
BAHASA_ISYARAT_BISINDO/
│
├── README.md
├── app.py
├── cek_dataset.py
├── index.html
├── model.pkl
├── realtime.py
├── script.js
├── style.css
└── train_mlp.py
```

**Keterangan File:**

- `README.md` : Dokumentasi yang menjelaskan informasi dan penggunaan project.
- `app.py` : Program utama untuk menjalankan aplikasi BISINDO menggunakan Flask.
- `cek_dataset.py` : Program untuk memeriksa dan menghitung jumlah gambar pada dataset.
- `index.html` : File yang digunakan untuk membangun struktur tampilan halaman website.
- `model.pkl` : File model Machine Learning yang telah dilatih dan digunakan untuk proses prediksi.
- `realtime.py` : Program untuk melakukan deteksi gerakan tangan secara langsung menggunakan kamera.
- `script.js` : Mengatur interaksi website, menampilkan hasil prediksi, dan mengelola riwayat deteksi.
- `style.css` : Mengatur desain dan tampilan antarmuka website.
- `train_mlp.py` : Program untuk membaca dataset, melakukan ekstraksi fitur, melatih, menguji, dan menyimpan model Machine Learning.

## 📚 Dataset BISINDO

Dataset digunakan sebagai bahan pelatihan model agar sistem dapat mengenali berbagai gerakan tangan dalam bahasa isyarat BISINDO.

Dataset pada project ini dibagi menjadi tiga kategori utama:

**1. Angka**

Berisi kumpulan gambar gerakan tangan yang mewakili angka.

**2. Huruf**

Berisi kumpulan gambar gerakan tangan yang mewakili huruf alfabet.

**3. Kata**

Berisi kumpulan gambar gerakan tangan yang mewakili kata-kata dalam bahasa isyarat BISINDO.

Setiap kategori memiliki folder kelas masing-masing untuk memudahkan proses pembacaan dan pelatihan model.

## ⚙️ Persiapan dan Instalasi

Sebelum menjalankan project, pastikan Python dan Git sudah terinstal pada perangkat.

**1. Clone Repository**

```bash
git clone https://github.com/khairatilaini/BAHASA_ISYARAT_BISINDO.git
```

**2. Masuk ke Folder Project**

```bash
cd BAHASA_ISYARAT_BISINDO
```

**3. Membuat Virtual Environment**

```bash
python -m venv venv
```

**4. Mengaktifkan Virtual Environment**

Untuk Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

**5. Menginstal Library**

```bash
pip install flask opencv-python mediapipe numpy scikit-learn joblib
```

## 🧠 Proses Training Model

Sebelum menjalankan aplikasi, model perlu dilatih menggunakan dataset BISINDO yang telah disiapkan.

Jalankan perintah berikut:

```bash
python train_mlp.py
```

Tahapan proses training meliputi:

1. Membaca gambar dari dataset Angka, Huruf, dan Kata.
2. Mendeteksi tangan menggunakan MediaPipe Hands.
3. Mengambil koordinat landmark tangan.
4. Melakukan normalisasi dan ekstraksi fitur.
5. Membagi dataset menjadi data training dan testing.
6. Melatih model menggunakan MLP Classifier.
7. Menguji model berdasarkan data testing.
8. Menyimpan hasil training ke dalam file `model.pkl`.

## 🚀 Menjalankan Aplikasi

Setelah model tersedia, jalankan aplikasi menggunakan perintah:

```bash
python app.py
```

Kemudian buka browser dan akses alamat berikut:

```text
http://127.0.0.1:5000
```

Pastikan kamera sudah terhubung dan memiliki izin akses agar proses pengenalan gerakan tangan dapat berjalan.

## 📊 Hasil Sistem

Sistem menampilkan beberapa hasil dari proses pengenalan, yaitu:

- Tampilan video kamera secara real-time.
- Titik-titik landmark tangan yang berhasil dideteksi.
- Hasil klasifikasi berupa angka, huruf, atau kata.
- Nilai confidence dari hasil prediksi.
- Riwayat hasil pengenalan pada halaman website.

## 👩‍💻 Informasi Pengembang

**Nama:** Khairatil Aini

**NIM:** 2024573010031

**Program Studi:** Teknik informatika

**Jurusan:** Teknologi Informasi dan Komputer

**Perguruan Tinggi:** Politeknik Negeri Lhokseumawe

**Mata Kuliah:** Pengolahan Citra Digital

**Judul Project:** Sistem Pengenalan Gerakan Tangan Bahasa Isyarat BISINDO Secara Real-Time Menggunakan Machine Learning

**Tahun:** 2026

## 📄 Lisensi dan Penggunaan

Project ini dikembangkan sebagai bagian dari tugas akhir mata kuliah Pengolahan Citra Digital di Politeknik Negeri Lhokseumawe.

Pengembangan sistem ini bertujuan untuk menerapkan teknologi Computer Vision dan Machine Learning dalam mengenali gerakan tangan bahasa isyarat BISINDO.

Project ini dibuat untuk keperluan pembelajaran, pengembangan, dan demonstrasi penerapan teknologi pengenalan bahasa isyarat.
