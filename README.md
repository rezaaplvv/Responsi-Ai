<div align="center">
  <h1 style="border-bottom: none;">Klasifikasi Wajah Hewan</h1>
  <p style="font-size: 1.2em; color: #555;">Sistem deteksi berbasis Deep Learning untuk mengidentifikasi wajah Kucing, Anjing, dan Hewan Liar.</p>
  
  <br>

  <a href="https://responsi-ai-huhusfbl3aptdpwb8zptnu.streamlit.app/" style="background-color: #007bff; color: white; padding: 12px 25px; text-decoration: none; border-radius: 5px; font-weight: bold; font-family: sans-serif;">Lihat Website</a>

  <br><br>
</div>

<hr>

### Deskripsi Proyek
Proyek ini dikembangkan sebagai solusi klasifikasi gambar menggunakan arsitektur **Convolutional Neural Network (CNN)**. Model ini dilatih menggunakan framework **PyTorch** untuk mengenali pola visual yang membedakan antara kategori hewan peliharaan dan hewan liar melalui input gambar wajah.

### Fitur Utama
* **Klasifikasi Real-time**: Unggah gambar dan dapatkan hasil prediksi secara instan.
* **Metrik Keyakinan**: Menampilkan persentase tingkat kepercayaan model terhadap hasil prediksi.
* **Antarmuka Berbasis Web**: Diimplementasikan menggunakan Streamlit untuk kemudahan akses pengguna.

### Teknologi Yang Digunakan
* **Bahasa Pemrograman**: Python
* **Framework Deep Learning**: PyTorch & Torchvision
* **Antarmuka Web**: Streamlit
* **Pengolahan Citra**: Pillow (PIL)
* **Visualisasi Data**: Matplotlib & NumPy

### Struktur Repositori
1.  app.py : Skrip utama untuk menjalankan aplikasi Streamlit.
2.  model_animal.pth : File bobot model yang telah dilatih (state dictionary).
3.  requirements.txt : Daftar pustaka Python yang diperlukan untuk menjalankan aplikasi.
4.  animal_classifier.ipynb : Dokumentasi proses pelatihan model dari awal hingga evaluasi.
5.  uraiin.pdf : Laporan tertulis mengenai metodologi dan hasil optimalisasi model.

### Cara Menjalankan Secara Lokal
Jika ingin menjalankan aplikasi di perangkat lokal, ikuti langkah berikut:

1. Pastikan Python sudah terinstal di sistem Anda.
2. Instal pustaka yang diperlukan dengan menjalankan perintah: pip install -r requirements.txt
3. Jalankan aplikasi dengan perintah: streamlit run app.py

<hr>

<div align="center">
  <p style="font-size: 0.9em; color: #888;">Tugas Responsi Kecerdasan Buatan - 2026</p>
</div>
