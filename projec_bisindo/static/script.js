
// =====================================
// 1. MENGAMBIL ELEMEN HTML
// =====================================

const resultElement = document.getElementById("result");
const confidenceElement = document.getElementById("confidence");
const barElement = document.getElementById("bar");

const cameraFeed = document.getElementById("cameraFeed");
const statusText = document.getElementById("statusText");
const statusDot = document.getElementById("statusDot");

const historyText = document.getElementById("historyText");

const clearBtn = document.getElementById("clearBtn");
const deleteBtn = document.getElementById("deleteBtn");
const spaceBtn = document.getElementById("spaceBtn");


// =====================================
// 2. MENYIMPAN RIWAYAT DETEKSI
// =====================================

let historyItems = [];

try {
    const savedHistory = localStorage.getItem("bisindoHistory");

    if (savedHistory) {
        historyItems = JSON.parse(savedHistory);

        if (!Array.isArray(historyItems)) {
            historyItems = [];
        }
    }
} catch (error) {
    historyItems = [];
}


// Menampilkan riwayat
function displayHistory() {

    if (historyItems.length === 0) {
        historyText.innerText = "Belum ada hasil deteksi";
    } else {
        historyText.innerText = historyItems.join("");
    }

    localStorage.setItem(
        "bisindoHistory",
        JSON.stringify(historyItems)
    );
}


// Menambahkan hasil deteksi
function addHistory(value) {

    historyItems.push(value);

    displayHistory();
}


// Menampilkan riwayat saat halaman dibuka
displayHistory();


// =====================================
// 3. TOMBOL RIWAYAT
// =====================================

// Menghapus semua riwayat
clearBtn.addEventListener("click", function () {

    historyItems = [];

    displayHistory();

});


// Menghapus karakter terakhir
deleteBtn.addEventListener("click", function () {

    historyItems.pop();

    displayHistory();

});


// Menambahkan spasi
spaceBtn.addEventListener("click", function () {

    if (historyItems.length > 0 &&
        historyItems[historyItems.length - 1] !== " ") {

        addHistory(" ");
    }

});


// =====================================
// 4. STATUS KAMERA
// =====================================

cameraFeed.onload = function () {

    statusText.innerText = "Kamera Aktif";
    statusDot.style.backgroundColor = "#22c55e";

};

cameraFeed.onerror = function () {

    statusText.innerText = "Kamera Tidak Tersedia";
    statusDot.style.backgroundColor = "#ef4444";

};


// =====================================
// 5. PENGATURAN DETEKSI STABIL
// =====================================

let previousPrediction = "";
let stableCount = 0;
let alreadyAdded = false;

const MIN_CONFIDENCE = 60;
const REQUIRED_COUNT = 3;


// =====================================
// 6. MENGAMBIL HASIL PREDIKSI
// =====================================

async function updatePrediction() {

    try {

        const response = await fetch("/prediction");

        if (!response.ok) {
            throw new Error("Gagal mengambil prediksi");
        }

        const data = await response.json();

        const prediction = String(data.result || "-");

        let confidence = Number(data.confidence);

        if (!Number.isFinite(confidence)) {
            confidence = 0;
        }

        confidence = Math.max(0, Math.min(100, confidence));


        // Menampilkan hasil deteksi
        resultElement.innerText = prediction;

        // Menampilkan confidence
        confidenceElement.innerText =
            confidence.toFixed(2) + "%";

        // Memperbarui progress bar
        barElement.style.width = confidence + "%";


        // =====================================
        // 7. MENAMBAHKAN HASIL KE RIWAYAT
        // =====================================

        if (prediction === "-" || confidence < MIN_CONFIDENCE) {

            previousPrediction = "";
            stableCount = 0;
            alreadyAdded = false;

            return;
        }


        if (prediction === previousPrediction) {

            stableCount++;

        } else {

            previousPrediction = prediction;
            stableCount = 1;
            alreadyAdded = false;

        }


        // Hanya menambahkan satu kali
        // setelah prediksi stabil
        if (stableCount >= REQUIRED_COUNT && !alreadyAdded) {

            addHistory(prediction);

            alreadyAdded = true;

        }

    }

    catch (error) {

        console.error("Error prediksi:", error);

        statusText.innerText = "Koneksi Bermasalah";
        statusDot.style.backgroundColor = "#ef4444";

    }

}


// =====================================
// 8. MEMPERBARUI PREDIKSI OTOMATIS
// =====================================

updatePrediction();

setInterval(updatePrediction, 500);
