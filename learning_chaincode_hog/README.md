# Paket Aset SGD: Chain Code dan HOG

Isi paket ini:

- `data/chaincode/shapes/`: citra biner bentuk sederhana untuk ekstraksi kontur dan chain code.
- `data/chaincode/variations/`: citra translasi, skala, rotasi, dan noise untuk uji robustnes chain code.
- `data/hog/`: citra tekstur/orientasi dan siluet sederhana untuk eksperimen HOG.
- `data/video/`: video/GIF serta frame objek bergerak untuk analisis chain code per frame.
- `starter_code/chaincode_hog_experiment.py`: kode awal Python untuk ekstraksi chain code dan HOG.
- `rubric/rubrik_penilaian.csv`: indikator penilaian tugas.

Aturan penggunaan:

1. Gunakan citra biner untuk Chain Code. Objek harus kontras terhadap latar.
2. Gunakan citra grayscale/RGB untuk HOG. Ukuran citra boleh diseragamkan, misalnya 128x128.
3. Simpan hasil visualisasi: kontur, kode arah, histogram arah, visualisasi HOG, dan tabel perbandingan parameter.
4. Untuk video, proses minimal 10 frame dan bandingkan kestabilan chain code antar-frame.
