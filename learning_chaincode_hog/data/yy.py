import cv2
import numpy as np
import matplotlib.pyplot as plt

# Fungsi untuk memetakan perubahan koordinat ke kode arah (0-7)
def get_chain_code(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    # Catatan: Sumbu Y pada citra OpenCV membesar ke bawah
    mapping = {
        (1, 0): 0,  (1, -1): 1, (0, -1): 2, (-1, -1): 3,
        (-1, 0): 4, (-1, 1): 5, (0, 1): 6,  (1, 1): 7
    }
    return mapping.get((dx, dy), -1)

def proses_chain_code(image_path):
    # L1: Baca citra grayscale
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"Citra {image_path} tidak ditemukan!")
        return
    
    # L1: Thresholding (Binarisasi)
    # Gunakan THRESH_BINARY_INV jika background asli putih dan objek hitam
    _, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    
    # L2: Ekstraksi Kontur
    # Gunakan CHAIN_APPROX_NONE agar setiap piksel tepi tersimpan (tidak diringkas)
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    kontur_utama = max(contours, key=cv2.contourArea)
    kontur_utama = kontur_utama.reshape(-1, 2)
    
    # L3: Hitung Chain Code
    chain_code = []
    for i in range(len(kontur_utama)):
        p1 = kontur_utama[i]
        # Titik selanjutnya, melingkar ke awal jika sudah di akhir
        p2 = kontur_utama[(i + 1) % len(kontur_utama)] 
        code = get_chain_code(p1, p2)
        if code != -1:
            chain_code.append(code)
            
    # L4: Hitung Differential Chain Code
    diff_chain_code = []
    for i in range(len(chain_code)):
        c1 = chain_code[i]
        c2 = chain_code[(i + 1) % len(chain_code)]
        diff = (c2 - c1) % 8
        diff_chain_code.append(diff)
        
    # Perhitungan Geometri
    luas = cv2.contourArea(kontur_utama)
    perimeter = cv2.arcLength(kontur_utama, True)
    
    # Visualisasi
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Plot 1: Gambar Asli dengan Kontur
    img_contour = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    cv2.drawContours(img_contour, contours, -1, (0, 255, 0), 2)
    axes[0].imshow(cv2.cvtColor(img_contour, cv2.COLOR_BGR2RGB))
    axes[0].set_title('Citra & Kontur')
    
    # Plot 2: Histogram Chain Code Biasa
    axes[1].hist(chain_code, bins=np.arange(9)-0.5, edgecolor='black', rwidth=0.8)
    axes[1].set_xticks(range(8))
    axes[1].set_title('Histogram Arah (Biasa)')
    
    # Plot 3: Histogram Differential Chain Code
    axes[2].hist(diff_chain_code, bins=np.arange(9)-0.5, edgecolor='black', color='orange', rwidth=0.8)
    axes[2].set_xticks(range(8))
    axes[2].set_title('Histogram Differential')
    
    plt.show()
    
    # Output Wajib
    print(f"Panjang Chain Code: {len(chain_code)}")
    print(f"30 Kode Pertama: {chain_code[:30]}")
    print(f"Luas Area: {luas}")
    print(f"Perimeter: {perimeter:.2f}")
    
# Cara Penggunaan:
# proses_chain_code('data/chaincode/shapes/square.png')