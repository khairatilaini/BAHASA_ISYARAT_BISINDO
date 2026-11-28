# Sistem Pengenalan Bahasa Isyarat BISINDO

## 📖 Tentang Project

Project ini merupakan aplikasi pengenalan gerakan tangan Bahasa Isyarat Indonesia (BISINDO) yang dikembangkan menggunakan teknologi Computer Vision dan Machine Learning. Aplikasi ini dirancang untuk mengenali gerakan tangan melalui kamera secara real-time dan menampilkan hasil pengenalan dalam bentuk angka, huruf, maupun kata.

Sistem menggunakan MediaPipe Hands untuk mendeteksi 21 titik landmark pada setiap tangan. Koordinat landmark tersebut kemudian diproses melalui normalisasi dan diubah menjadi 84 fitur numerik sebagai masukan untuk model Machine Learning.

Proses klasifikasi dilakukan menggunakan algoritma Multi-Layer Perceptron (MLP) Classifier yang dilatih menggunakan dataset gerakan BISINDO. Model tersebut kemudian diintegrasikan dengan Flask sehingga hasil pengenalan dapat ditampilkan melalui halaman website beserta nilai confidence.

## ✨ Fitur Aplikasi

Beberapa fitur yang tersedia dalam aplikasi ini antara lain:

- Pengenalan gerakan tangan melalui webcam secara real-time.
- Mendeteksi maksimal dua tangan sekaligus.
- Menggunakan MediaPipe Hands untuk mendeteksi landmark tangan.
- Mengambil 21 titik koordinat pada setiap tangan.
- Melakukan normalisasi koordinat landmark.
- Menggunakan 84 fitur sebagai input model Machine Learning.
- Klasifikasi gerakan menggunakan MLP Classifier.
- Menampilkan hasil prediksi berupa angka, huruf, dan kata.
- Menampilkan nilai confidence dari hasil prediksi.
- Menampilkan video kamera secara langsung melalui website.
- Menyediakan riwayat hasil deteksi pada halaman website.

## 🛠️ Teknologi dan Library

Project ini dikembangkan menggunakan beberapa teknologi berikut:

**1. Bahasa Pemrograman**
- Python
- JavaScript

**2. Computer Vision**
- OpenCV
- MediaPipe Hands

**3. Machine Learning**
- Scikit-Learn
- Multi-Layer Perceptron (MLP) Classifier
- StandardScaler

**4. Backend**
- Flask

**5. Frontend**
- HTML5
- CSS3
- JavaScript

**6. Library Pendukung**
- NumPy
- Joblib

## 📂 Struktur Folder Project

Struktur direktori project yang digunakan adalah sebagai berikut:

```text
BAHASA_ISYARAT_BISINDO/
│
├── README.md
├── app.py
├── cek_dataset.py
├── realtime.py
├── train_mlp.py
├── model.pkl
│
└── projec_bisindo/
    │
    ├── data/
    │   ├── Angka/
    │   ├── Huruf/
    │   └── Kata/
    │
    ├── templates/
    │   └── index.html
    │
    └── static/
        ├── style.css
        └── script.js
```

**Keterangan File dan Folder:**

- `README.md` : Dokumentasi yang berisi informasi mengenai project.
- `app.py` : Program utama untuk menjalankan aplikasi web BISINDO menggunakan Flask.
- `cek_dataset.py` : Program untuk memeriksa dan menghitung jumlah gambar pada dataset.
- `realtime.py` : Program untuk melakukan pengenalan gerakan tangan secara langsung menggunakan kamera.
- `train_mlp.py` : Program untuk membaca dataset, melakukan ekstraksi fitur, melatih, dan menguji model Machine Learning.
- `model.pkl` : File model Machine Learning yang telah melalui proses training dan digunakan untuk melakukan prediksi.
- `data/` : Folder yang menyimpan kumpulan gambar gerakan tangan BISINDO.
- `Angka/` : Berisi dataset gambar gerakan tangan yang mewakili angka.
- `Huruf/` : Berisi dataset gambar gerakan tangan yang mewakili huruf alfabet.
- `Kata/` : Berisi dataset gambar gerakan tangan yang mewakili kata dalam BISINDO.
- `templates/` : Folder yang menyimpan halaman HTML aplikasi.
- `static/` : Folder yang menyimpan file CSS dan JavaScript.

## 📚 Dataset BISINDO

Dataset merupakan kumpulan gambar gerakan tangan yang digunakan sebagai bahan pelatihan dan pengujian model Machine Learning.

Pada project ini, dataset dibagi menjadi tiga kategori utama:

**1. Angka**

Berisi kumpulan gambar gerakan tangan yang mewakili angka dalam bahasa isyarat BISINDO.

**2. Huruf**

Berisi kumpulan gambar gerakan tangan yang mewakili huruf alfabet.

**3. Kata**

Berisi kumpulan gambar gerakan tangan yang mewakili beberapa kata dalam bahasa isyarat BISINDO.

Setiap kategori memiliki folder kelas masing-masing agar proses pembacaan dan pengelompokan gambar dapat dilakukan dengan lebih mudah.

**Link Download Dataset:**

[https://drive.google.com/drive/u/0/folders/1yDGxXOemr87Vm-jOhpJVqYZuDikrm22x]

Setelah dataset berhasil diunduh, ekstrak file dan letakkan ke dalam folder `projec_bisindo/data/` sesuai kategorinya.

Contoh susunan dataset:

```text
data/
│
├── Angka/
│   ├── 1/
│   ├── 2/
│   └── 3/
│
├── Huruf/
│   ├── A/
│   ├── B/
│   └── C/
│
└── Kata/
    ├── Mama/
    ├── Papa/
    └── Ayah/
```

## ⚙️ Persiapan dan Instalasi

Sebelum menjalankan aplikasi, pastikan Python dan Git sudah terinstal pada perangkat.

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

Sebelum aplikasi dijalankan, model Machine Learning perlu dilatih menggunakan dataset BISINDO yang telah disiapkan.

Jalankan perintah berikut:

```bash
python train_mlp.py
```

Dalam proses training, program akan melakukan beberapa tahapan, yaitu:

1. Membaca gambar dari setiap kategori dataset.
2. Mendeteksi tangan menggunakan MediaPipe Hands.
3. Mengambil 21 titik landmark pada tangan.
4. Melakukan normalisasi koordinat dan ekstraksi fitur.
5. Membagi dataset menjadi data training dan testing.
6. Melatih model menggunakan algoritma MLP Classifier.
7. Menguji model dan menampilkan hasil evaluasi.
8. Menyimpan model hasil training ke dalam file `model.pkl`.

## 🚀 Menjalankan Aplikasi

Setelah proses training berhasil dan file `model.pkl` tersedia, aplikasi web dapat dijalankan menggunakan perintah:

```bash
python app.py
```

Kemudian buka browser dan akses alamat berikut:

```text
http://127.0.0.1:5000
```

Setelah halaman website terbuka, pengguna dapat menggunakan kamera untuk mencoba berbagai gerakan tangan BISINDO dan melihat hasil pengenalannya secara langsung.

## 📊 Hasil Sistem

Sistem menghasilkan beberapa keluaran dari proses pengenalan gerakan tangan, antara lain:

- Tampilan video kamera secara real-time.
- Visualisasi titik landmark tangan yang terdeteksi.
- Hasil klasifikasi berupa angka, huruf, atau kata.
- Nilai confidence sebagai tingkat keyakinan model terhadap hasil prediksi.
- Riwayat hasil pengenalan yang ditampilkan pada halaman website.

## 👩‍💻 Informasi Pengembang

**Nama:** Khairatil Aini

**NIM:** 2024573010031

**Program Studi:** Teknik Informatika

**Jurusan:** Teknologi Informasi dan Komputer

**Perguruan Tinggi:** Politeknik Negeri Lhokseumawe

**Mata Kuliah:** Pengolahan Citra Digital

**Judul Project:** Sistem Pengenalan Gerakan Tangan Bahasa Isyarat BISINDO Secara Real-Time Menggunakan Machine Learning

**Tahun Akademik:** 2026

## 📄 Lisensi dan Penggunaan

Project ini dikembangkan sebagai bagian dari tugas akhir mata kuliah Pengolahan Citra Digital di Politeknik Negeri Lhokseumawe.

Pengembangan aplikasi ini bertujuan untuk menerapkan pengetahuan mengenai Computer Vision, pengolahan citra, dan Machine Learning dalam membangun sistem pengenalan gerakan tangan bahasa isyarat BISINDO.

Project ini ditujukan untuk keperluan pembelajaran, pengembangan, dan demonstrasi penerapan teknologi pengenalan bahasa isyarat.
