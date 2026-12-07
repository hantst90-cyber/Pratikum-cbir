
from flask import Flask, request, jsonify
import cv2
import numpy as np

app = Flask(__name__)


# Fungsi untuk mengekstrak fitur gambar
def ekstrak_fitur(data_gambar):
    """Mengubah data gambar menjadi 512 angka fitur."""

    # Memeriksa apakah file kosong
    if not data_gambar:
        return None

    # Mengubah bytes menjadi gambar OpenCV
    array = np.frombuffer(data_gambar, dtype=np.uint8)

    try:
        gambar = cv2.imdecode(array, cv2.IMREAD_COLOR)
    except cv2.error:
        return None

    # Memeriksa apakah file merupakan gambar valid
    if gambar is None:
        return None

    # Mengubah ukuran gambar
    gambar = cv2.resize(gambar, (256, 256))

    # Mengubah warna BGR menjadi HSV
    hsv = cv2.cvtColor(gambar, cv2.COLOR_BGR2HSV)

    # Membuat histogram warna 8x8x8
    hist = cv2.calcHist(
        [hsv],
        [0, 1, 2],
        None,
        [8, 8, 8],
        [0, 180, 0, 256, 0, 256]
    )

    # Mengubah histogram menjadi 512 fitur
    fitur = hist.flatten()

    # Normalisasi fitur
    fitur = fitur / fitur.sum()

    # Mengembalikan fitur dalam bentuk list
    return [round(float(nilai), 6) for nilai in fitur]


# Endpoint halaman utama
@app.route("/", methods=["GET"])
def beranda():
    return jsonify({
        "success": True,
        "message": "Server CBIR Python berjalan"
    })


# Endpoint untuk ekstraksi fitur gambar
@app.route("/extract", methods=["POST"])
def extract():

    # Memeriksa apakah file gambar dikirim
    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "File dengan nama 'image' tidak ditemukan"
        }), 400

    file = request.files["image"]

    # Membaca dan mengekstrak fitur gambar
    fitur = ekstrak_fitur(file.read())

    # Memeriksa apakah gambar valid
    if fitur is None:
        return jsonify({
            "success": False,
            "message": "File bukan gambar yang valid"
        }), 400

    # Mengirim hasil ekstraksi dalam format JSON
    return jsonify({
        "success": True,
        "dimensions": len(fitur),
        "features": fitur
    })


# Menjalankan server Flask
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
