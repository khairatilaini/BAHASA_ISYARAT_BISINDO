
import os
import cv2
import numpy as np
import mediapipe as mp
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report


# =====================================
# 1. MENENTUKAN LOKASI PROJECT
# =====================================

base_dir = os.path.dirname(os.path.abspath(__file__))

dataset_path = os.path.join(
    base_dir, "projec_bisindo", "data"
)

model_path = os.path.join(
    base_dir, "model.pkl"
)


# =====================================
# 2. PENGATURAN MEDIAPIPE
# =====================================

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=True,
    max_num_hands=2,
    min_detection_confidence=0.6
)


# =====================================
# 3. FUNGSI EKSTRAKSI LANDMARK
# =====================================

def extract_features(result):

    data = []

    if not result.multi_hand_landmarks:
        return None

    hand_list = []

    # Urutkan tangan dari kiri ke kanan
    for hand in result.multi_hand_landmarks:

        avg_x = np.mean([
            lm.x for lm in hand.landmark
        ])

        hand_list.append((avg_x, hand))

    hand_list.sort(key=lambda item: item[0])

    # Ambil maksimal dua tangan
    for _, hand in hand_list[:2]:

        points = []

        for lm in hand.landmark:
            points.append([lm.x, lm.y])

        points = np.array(points, dtype=np.float32)

        # Normalisasi berdasarkan pergelangan tangan
        wrist = points[0].copy()
        points = points - wrist

        # Normalisasi ukuran berdasarkan skala tangan
        scale = np.max(np.abs(points))

        if scale > 0:
            points = points / scale

        data.extend(points.flatten().tolist())

    # Jika hanya satu tangan, tambahkan fitur nol
    while len(data) < 84:
        data.append(0.0)

    return np.array(data[:84], dtype=np.float32)


# =====================================
# 4. MEMBACA DATASET
# =====================================

X = []
y = []

kategori = ["Angka", "Huruf", "Kata"]

print("========================================")
print("       TRAINING MODEL BISINDO")
print("========================================")

print("\nLokasi dataset:", dataset_path)

if not os.path.exists(dataset_path):
    hands.close()
    raise FileNotFoundError("Folder dataset tidak ditemukan!")

try:

    for category in kategori:

        category_path = os.path.join(
            dataset_path, category
        )

        if not os.path.exists(category_path):
            print("\nFolder tidak ditemukan:", category)
            continue

        print("\n================================")
        print("KATEGORI:", category)
        print("================================")

        for label in sorted(os.listdir(category_path)):

            folder = os.path.join(
                category_path, label
            )

            if not os.path.isdir(folder):
                continue

            print("\nMemproses kelas:", label)

            jumlah_berhasil = 0
            jumlah_gagal = 0

            for file in os.listdir(folder):

                if not file.lower().endswith(
                    (".jpg", ".jpeg", ".png")
                ):
                    continue

                img_path = os.path.join(folder, file)

                img = cv2.imread(img_path)

                if img is None:
                    jumlah_gagal += 1
                    continue

                rgb = cv2.cvtColor(
                    img, cv2.COLOR_BGR2RGB
                )

                result = hands.process(rgb)

                # Ambil fitur landmark
                features = extract_features(result)

                if features is None:
                    jumlah_gagal += 1
                    continue

                X.append(features)
                y.append(label)

                jumlah_berhasil += 1

            print("Gambar berhasil dibaca:", jumlah_berhasil)
            print("Gambar dilewati:", jumlah_gagal)


    # =====================================
    # 5. MEMERIKSA DATASET
    # =====================================

    print("\n========================================")
    print("       HASIL PEMBACAAN DATASET")
    print("========================================")

    print("Jumlah seluruh gambar:", len(X))

    if len(X) == 0:
        raise ValueError(
            "Dataset kosong atau landmark tangan tidak terdeteksi!"
        )

    X = np.array(X, dtype=np.float32)
    y = np.array(y)

    labels, counts = np.unique(
        y, return_counts=True
    )

    print("Jumlah kelas:", len(labels))
    print("Daftar kelas:", labels)

    print("\nJumlah gambar setiap kelas:")

    for label, jumlah in zip(labels, counts):
        print(f"{label}: {jumlah} gambar")

    kelas_kurang = labels[counts < 2]

    if len(kelas_kurang) > 0:
        raise ValueError(
            "Setiap kelas membutuhkan minimal 2 gambar. "
            "Periksa kelas: " + str(kelas_kurang)
        )


    # =====================================
    # 6. MEMBAGI DATA TRAINING DAN TESTING
    # =====================================

    print("\nMembagi data training dan testing...")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    print("Jumlah data training:", len(X_train))
    print("Jumlah data testing:", len(X_test))


    # =====================================
    # 7. MEMBUAT MODEL MACHINE LEARNING
    # =====================================

    model = make_pipeline(

        StandardScaler(),

        MLPClassifier(
            hidden_layer_sizes=(128, 64),
            max_iter=1500,
            random_state=42,
            early_stopping=True,
            validation_fraction=0.1,
            n_iter_no_change=30
        )

    )


    # =====================================
    # 8. PROSES TRAINING
    # =====================================

    print("\n========================================")
    print("       PROSES TRAINING")
    print("========================================")

    print("Training model dimulai...")
    print("Mohon tunggu...")

    model.fit(X_train, y_train)

    print("\nTraining berhasil diselesaikan!")


    # =====================================
    # 9. PENGUJIAN MODEL
    # =====================================

    print("\n========================================")
    print("       HASIL PENGUJIAN MODEL")
    print("========================================")

    pred = model.predict(X_test)

    acc = accuracy_score(y_test, pred)

    print(f"\nAkurasi model: {acc * 100:.2f}%")

    print("\nLaporan klasifikasi:")

    print(
        classification_report(
            y_test,
            pred,
            zero_division=0
        )
    )


    # =====================================
    # 10. MENYIMPAN MODEL
    # =====================================

    joblib.dump(model, model_path)

    print("\n========================================")
    print("       PENYIMPANAN MODEL")
    print("========================================")

    print("Model berhasil disimpan!")
    print("Lokasi model:", model_path)

    print("\n========================================")
    print("       TRAINING BISINDO SELESAI")
    print("========================================")

finally:

    hands.close()
