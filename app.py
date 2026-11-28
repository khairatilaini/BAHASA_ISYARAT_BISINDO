
import os
import cv2
import mediapipe as mp
import numpy as np
import joblib

from flask import Flask, render_template, Response, jsonify


# ==========================================
# 1. MENENTUKAN LOKASI PROJECT
# ==========================================

base_dir = os.path.dirname(os.path.abspath(__file__))

template_dir = os.path.join(
    base_dir, "projec_bisindo", "templates"
)

static_dir = os.path.join(
    base_dir, "projec_bisindo", "static"
)

model_path = os.path.join(
    base_dir, "model.pkl"
)


# ==========================================
# 2. INISIALISASI FLASK
# ==========================================

app = Flask(
    __name__,
    template_folder=template_dir,
    static_folder=static_dir
)


# ==========================================
# 3. LOAD MODEL MACHINE LEARNING
# ==========================================

if not os.path.exists(model_path):
    raise FileNotFoundError(
        "File model.pkl tidak ditemukan! "
        "Jalankan train_mlp.py terlebih dahulu."
    )

model = joblib.load(model_path)

print("Model BISINDO berhasil dimuat!")


# ==========================================
# 4. INISIALISASI MEDIAPIPE
# ==========================================

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)


# ==========================================
# 5. PENGATURAN DETEKSI
# ==========================================

camera = None

latest_pred = "-"
latest_conf = 0

# Batas minimum confidence
MIN_CONFIDENCE = 55.0


# ==========================================
# 6. FUNGSI EKSTRAKSI LANDMARK
# ==========================================

def extract_features(result):

    data = []

    if not result.multi_hand_landmarks:
        return None

    hand_list = []

    # Mengurutkan tangan dari kiri ke kanan
    for hand in result.multi_hand_landmarks:

        avg_x = np.mean([
            lm.x for lm in hand.landmark
        ])

        hand_list.append((avg_x, hand))

    hand_list.sort(
        key=lambda item: item[0]
    )

    # Mengambil maksimal dua tangan
    for _, hand in hand_list[:2]:

        # Menggambar landmark pada kamera
        mp_draw.draw_landmarks(
            current_frame,
            hand,
            mp_hands.HAND_CONNECTIONS
        )

        points = []

        # Mengambil 21 titik landmark
        for lm in hand.landmark:

            points.append([
                lm.x,
                lm.y
            ])

        points = np.array(
            points,
            dtype=np.float32
        )

        # Normalisasi berdasarkan pergelangan tangan
        wrist = points[0].copy()

        points = points - wrist

        # Normalisasi ukuran tangan
        scale = np.max(np.abs(points))

        if scale > 0:
            points = points / scale

        data.extend(
            points.flatten().tolist()
        )

    # Menyamakan jumlah fitur menjadi 84
    while len(data) < 84:
        data.append(0.0)

    data = data[:84]

    return np.array(
        data,
        dtype=np.float32
    ).reshape(1, -1)


# ==========================================
# 7. PROSES DETEKSI DAN PREDIKSI
# ==========================================

def process_frame(frame):

    global latest_pred, latest_conf, current_frame

    current_frame = frame

    # Mengubah BGR menjadi RGB
    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    # Mendeteksi tangan
    result = hands.process(rgb)

    features = extract_features(result)

    if features is not None:

        # Melakukan prediksi
        probabilities = model.predict_proba(features)

        # Mengambil kelas dengan probabilitas tertinggi
        class_index = np.argmax(probabilities[0])

        pred = model.classes_[class_index]

        conf = float(
            probabilities[0][class_index] * 100
        )

        latest_conf = round(conf, 2)

        # Memeriksa tingkat keyakinan
        if conf >= MIN_CONFIDENCE:

            latest_pred = str(pred)

        else:

            latest_pred = "Belum yakin"

        # Menampilkan hasil pada kamera
        cv2.putText(
            frame,
            "Hasil: " + latest_pred,
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Confidence: " + str(latest_conf) + "%",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    else:

        latest_pred = "-"
        latest_conf = 0

    return frame


# ==========================================
# 8. GENERATOR VIDEO KAMERA
# ==========================================

def generate():

    global camera

    if camera is None or not camera.isOpened():

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():

            print("Kamera tidak dapat dibuka!")

            return

        camera.set(
            cv2.CAP_PROP_FRAME_WIDTH, 640
        )

        camera.set(
            cv2.CAP_PROP_FRAME_HEIGHT, 480
        )

    while True:

        success, frame = camera.read()

        if not success:

            print("Gagal membaca kamera!")

            break

        frame = process_frame(frame)

        ret, buffer = cv2.imencode(
            ".jpg",
            frame
        )

        if not ret:
            continue

        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame_bytes
            + b"\r\n"
        )


# ==========================================
# 9. HALAMAN UTAMA
# ==========================================

@app.route("/")
def index():

    return render_template("index.html")


# ==========================================
# 10. MENAMPILKAN VIDEO KAMERA
# ==========================================

@app.route("/video")
def video():

    return Response(
        generate(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# ==========================================
# 11. MENGIRIM HASIL PREDIKSI
# ==========================================

@app.route("/prediction")
def prediction():

    return jsonify({

        "result": latest_pred,

        "confidence": latest_conf

    })


# ==========================================
# 12. MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":

    print("================================")
    print(" APLIKASI BISINDO DIMULAI")
    print("================================")

    try:

        app.run(
            host="127.0.0.1",
            port=5000,
            debug=False,
            threaded=True
        )

    finally:

        if camera is not None:
            camera.release()

        hands.close()
