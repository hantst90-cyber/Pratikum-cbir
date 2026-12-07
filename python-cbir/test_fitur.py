import cv2
import numpy as np

# 1. Membaca gambar
gambar = cv2.imread("sample.jpg")

if gambar is None:
    print("Gambar tidak ditemukan! Pastikan sample.jpg ada di folder ini.")
    exit()

print("Ukuran asli gambar:", gambar.shape)

# 2. Mengubah ukuran gambar menjadi 256 x 256
gambar = cv2.resize(gambar, (256, 256))
print("Ukuran setelah resize:", gambar.shape)

# 3. Mengubah warna BGR menjadi HSV
hsv = cv2.cvtColor(gambar, cv2.COLOR_BGR2HSV)

# 4. Menghitung histogram warna
hist = cv2.calcHist(
    [hsv], [0, 1, 2], None,
    [8, 8, 8],
    [0, 180, 0, 256, 0, 256]
)

# 5. Mengubah histogram menjadi 512 angka
fitur = hist.flatten()

# 6. Normalisasi fitur
fitur = fitur / fitur.sum()

print("Jumlah fitur:", len(fitur))
print("Total nilai fitur:", round(float(fitur.sum()), 4))
print("10 fitur pertama:", np.round(fitur[:10], 4))

# 7. Menampilkan 5 warna dominan
lima_terbesar = np.argsort(fitur)[::-1][:5]

print("5 bin warna paling dominan:")
for nomor_bin in lima_terbesar:
    print(f"Bin ke-{nomor_bin}: {fitur[nomor_bin] * 100:.2f}% piksel")