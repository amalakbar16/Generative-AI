# Pengantar

Perjalanan Anda dalam kelas Belajar Fundamental Generative AI kini telah sampai pada salah satu tahap paling krusial. Submission ini menjadi salah satu langkah terakhir sebelum Anda menuntaskan kelas ini. Pada modul-modul sebelumnya, Anda telah mempelajari dasar-dasar Generative AI dan melihat bagaimana sebuah model bisa menghasilkan teks, audio, hingga visual. Pada submission ini, fokus kita dipersempit ke satu area yang cukup menjadi buah bibir dalam dunia Generative AI, yaitu gambar yang sudah Anda pelajari pada modul Generative AI untuk gambar.

Selama ini, Generative AI untuk gambar mungkin terlihat sangat mudah dari sisi pengguna. Ketika menggunakan layanan seperti Gemini atau DALL·E, Anda cukup menuliskan prompt, lalu dalam hitungan detik sebuah gambar muncul, contohnya adalah ilustrasi di bawah ini yang dibuat oleh Nano Banana Pro dengan prompt *“A futuristic cyberpunk city at night, neon lights, flying cars, ultra detailed”*.

![dos-d7718f6543c24ea223e00c30f521a8a120260112122327.jpeg][image1]

Prosesnya terlihat sederhana dan nyaris instan. Namun, dalam konteks pembelajaran di kelas ini, peran Anda tidak berhenti sebagai pengguna. Anda diajak untuk masuk lebih dalam dan memahami cara kerjanya di balik layar.

Alih-alih menggunakan model siap pakai berskala besar, submission ini mengajak Anda menggunakan pendekatan yang lebih *engineering-oriented*. Anda akan bekerja langsung dengan model difusi, khususnya Stable Diffusion 1.5, dan memahami pipeline generasi gambar dengan berbagai konfigurasi serta *usecase*\-nya.

Di sini, Anda akan berhadapan dengan berbagai aspek teknis penting, seperti pengaturan seed agar hasil gambar bisa diulang, komparasi beberapa konfigurasi parameter, serta manipulasi kanvas dan masker untuk mendukung fitur *inpainting* dan *outpainting*.

Akan sangat disayangkan jika kemampuan sebesar ini hanya berakhir sebagai kode statis yang berjalan di dalam notebook tentunya. Potensi Generative AI justru terasa ketika teknologi ini dikemas menjadi aplikasi yang interaktif dan bisa digunakan oleh orang lain. Oleh karena itu, submission ini dirancang sebagai jembatan antara pemahaman konsep pada modul Generative AI untuk Gambar dan penerapannya dalam bentuk aplikasi nyata.

Dalam proyek ini, Anda akan membangun sebuah aplikasi sederhana yang kita sebut Generative Image Suite, meskipun Anda bebas menamainya apa pun. Aplikasi ini bersifat end to end dan mampu melakukan text to image generation, sekaligus manipulasi gambar melalui *inpainting* dan *outpainting* dalam satu antarmuka. Seluruh fitur tersebut akan dibungkus dalam aplikasi web sederhana menggunakan Streamlit.

Submission ini memberi gambaran bagaimana tools kreatif berbasis Generative AI dibangun di dunia nyata. Dengan menyelesaikannya, Anda akan menunjukkan pemahaman dalam merancang solusi Generative AI secara *end-to-end*.

Selamat berkreasi, *Coders*\!

# Kriteria

Submission ini mengharuskan Anda untuk melalui dua tahapan, yaitu eksperimen dan pembuatan interface. Oleh karena itu, penting untuk memperhatikan beberapa hal berikut ini sebelum memulai pengerjaan proyek.

* Pastikan notebook dapat dijalankan sepenuhnya tanpa *error* sebelum dikirimkan, agar seluruh proses berjalan dengan baik dan hasil dapat diverifikasi.  
* Penuhi terlebih dahulu kriteria **Basic submission** sebelum melanjutkan ke level **Skilled** dan **Advanced**.  
* Jika mengalami keterbatasan komputasi, Anda sangat dianjurkan untuk memanfaatkan GPU *free tier* yang tersedia di Google Colab atau Kaggle.  
* Anda bebas menggunakan *prompt* apa pun selama tidak mengandung unsur SARA atau hal-hal negatif. Namun, untuk keperluan perbandingan, sangat disarankan menggunakan prompt yang sama.

### **Kriteria 1: Melakukan Image Generation dari Teks (Text-to-Image)**

* Membuat fungsi generate\_simple\_image() standar menggunakan *Stable Diffusion Pipeline* dari library *Diffuser* menggunakan model runwayml/stable-diffusion-v1-5dan berisi parameter dasar berikut.  
  * Prompt  
  * Negative\_prompt  
  * Seed  
* Membuat fungsi generate\_advanced\_image() dengan tetap menggunakan *Stable Diffusion Pipeline* dan model yang sama, serta berisi beberapa parameter tambahan berikut.  
  * Prompt  
  * Negative\_prompt  
  * Seed  
  * Guidance\_scale  
  * num\_inference\_step  
* Melakukan *proses image generation* untuk menghasilkan gambar yang semirip mungkin dengan gambar berikut yang juga telah disediakan di template Notebook menggunakan kedua fungsi yang telah dibuat. Gunakan **Seed bernilai 222** dan negative prompt *"photorealistic, realistic, photograph, 3d render, messy, blurry, low quality, bad art, ugly, sketch, grainy, unfinished, chromatic aberration”*.  
  * **Gambar untuk fungsi** generate\_simple\_image()  
    ![dos-b44497c301f89303274d6f50a8156c1520260112122315.jpeg][image2]  
  * **Gambar untuk fungsi** generate\_advanced\_image()  
    ![dos-767f884f92bea1ab24b66e89d3e2bf3820260112122318.jpeg][image3]

    Pastikan *prompt* yang digunakan pada kedua fungsi sama, sehingga hasilnya dapat dibandingkan secara objektif.

**Reject (0 pts)**

* Tidak membuat fungsi generate\_simple\_image() standar menggunakan *Stable Diffusion Pipeline* dari library *Diffuser* atau justru menggunakan library dan model lain.  
* Tidak membuat fungsi generate\_advanced\_image() dengan tetap menggunakan *Stable Diffusion Pipeline*, tanpa menambahkan parameter selain prompt.  
* Tidak melakukan *proses image generation* menggunakan kedua fungsi yang telah dibuat atau gambar yang dihasilkan sama sekali tidak mendekati gambar contoh yang diberikan. Selain itu, menggunakan *prompt* yang berbeda pada kedua fungsi yang dibuat.

**Basic (2 pts)**

* Membuat fungsi generate\_simple\_image() standar menggunakan *Stable Diffusion Pipeline* dari library *Diffuser* menggunakan model runwayml/stable-diffusion-v1-5dan berisi parameter dasar berikut.  
  * Prompt  
  * Negative\_prompt  
  * Seed  
* Membuat fungsi generate\_advanced\_image() dengan tetap menggunakan *Stable Diffusion Pipeline* dan model yang sama, serta berisi beberapa parameter tambahan berikut.  
  * Prompt  
  * Negative\_prompt  
  * Seed  
  * Guidance\_scale  
  * num\_inference\_step  
* Melakukan *proses image generation* untuk menghasilkan gambar yang semirip mungkin dengan gambar berikut yang juga telah disediakan di template Notebook menggunakan kedua fungsi yang telah dibuat Gunakan **Seed bernilai 222** dan negative prompt *"photorealistic, realistic, photograph, 3d render, messy, blurry, low quality, bad art, ugly, sketch, grainy, unfinished, chromatic aberration”*.  
  * **Gambar untuk fungsi** generate\_simple\_image()  
    ![dos-039c1ea0739f1d04b674ea631091f2f420260112122314.jpeg][image4]  
  * **Gambar untuk fungsi** generate\_advanced\_image()  
    ![dos-3b3cd62a94c48cf5db697f3c9c83258120260112122318.jpeg][image5]

Pastikan *prompt* yang digunakan pada kedua fungsi sama, sehingga hasilnya dapat dibandingkan secara objektif.

**Skilled (3 pts)**

* Semua ketentuan Basic terpenuhi.  
* Melakukan eksperimen dengan beberapa nilai *Guidance Scale* atau *CFG scale* yang berbeda untuk melihat pengaruhnya terhadap tingkat kesesuaian gambar dengan prompt.  
* Melakukan eksperimen pada jumlah *inference steps* dengan membandingkan hasil dari step rendah (5–15) dan step tinggi (30–50).  
* Menuliskan hasil perbandingan dari masing-masing eksperimen tersebut secara jelas pada bagian notebook yang telah disediakan, disertai dengan observasi terhadap perubahan visual yang terlihat.  
  * **Guidance Scale**  
    * **Gambar dengan "Scale" Rendah:"**  
      Jelaskan karakteristik gambar yang dihasilkan, seperti tingkat detail, kesesuaian dengan prompt, dan variasi visual yang terlihat."  
    * **Gambar dengan "Scale" Tinggi:**  
      "Jelaskan perbedaan yang terlihat dibandingkan guidance scale rendah, terutama pada detail gambar dan kedekatannya dengan prompt."  
  * **Jumlah Inference Step**

    * **Gambar dengan "Step" Rendah:**  
      "Jelaskan karakteristik gambar yang dihasilkan, seperti tingkat detail, ketajaman, serta kemungkinan munculnya noise atau artefak.  
    * **Gambar dengan "Step" Tinggi:**  
      "Jelaskan perbedaan yang terlihat dibandingkan step rendah, terutama pada detail gambar, kehalusan hasil, dan stabilitas visual."

**Advanced (4 pts)**

* Semua ketentuan Skilled terpenuhi.  
* Melakukan *batch inference* untuk menghasilkan empat gambar sekaligus, kemudian menampilkannya dalam bentuk *grid* 2×2 agar hasilnya mudah dibandingkan.  
* Mengimplementasikan fungsi load\_scheduler(pipe, scheduler\_name) yang memungkinkan pergantian algoritma sampling secara fleksibel tanpa perlu memuat ulang model. Berikut beberapa algoritma sampling yang perlu disertakan.  
  * Euler A  
  * DPM++  
  * DDIM  
* Menuliskan hasil perbandingan gambar yang dihasilkan oleh 3 Scheduler yang berbeda tersebut pada bagian yang telah disediakan pada notebook.  
  * **Jumlah Inference Step**

    * **Gambar dengan "Euler A Scheduler":**  
      "Jelaskan karakteristik gambar yang dihasilkan."  
    * **Gambar dengan "DPM++ Scheduler":**  
      "Jelaskan karakteristik gambar yang dihasilkan."  
    * **Gambar dengan "DDIM Scheduler":**  
      "Jelaskan karakteristik gambar yang dihasilkan."

### **Kriteria 2: Menyempurnakan Gambar Melalui Image-to-Image**

* Membuat fungsi inpaint\_engine() yang menerima input berupa *image*, *mask*, dan *prompt*, serta wajib menggunakan model khusus *Stable Diffusion Inpainting*, yaitu runwayml/stable-diffusion-inpainting.  
* Melakukan proses *masking* secara manual dengan menentukan area yang akan di-mask secara *hardcode* melalui pendekatan *trial and error*.  
* Hasil Inpainting yang Anda lakukan perlu dibuat semirip mungkin atau setidaknya menambahkan broken satelite seperti pada Gambar yang ditetapkan berikut ini. (Gunakan **Seed bernilai 9**)  
  * **Gambar yang Diharapkan**  
    **![dos-7cc21dd717182a63aa40764d9066464520260112122318.jpeg][image6]**

**Reject (0 pts)**

* Tidak membuat fungsi inpaint\_engine() yang menerima input berupa image, mask, dan prompt, atau tidak menggunakan model yang berbeda dengan yang diberitahukan.  
* Tidak melakukan proses masking secara manual dengan menentukan area yang akan di-mask secara hardcode melalui pendekatan trial and error.  
* Hasil Inpainting yang dilakukan berbeda jauh (tidak mirip) dengan Gambar yang ditetapkan.

**Basic (2 pts)**

* Membuat fungsi inpaint\_engine() yang menerima input berupa *image*, *mask*, dan *prompt*, serta wajib menggunakan model khusus *Stable Diffusion Inpainting*, yaitu runwayml/stable-diffusion-inpainting.  
* Melakukan proses *masking* secara manual dengan menentukan area yang akan di-mask secara *hardcode* melalui pendekatan *trial and error*.  
* Hasil Inpainting yang Anda lakukan perlu dibuat semirip mungkin atau setidaknya menambahkan broken satelite seperti pada Gambar yang ditetapkan berikut ini. (Gunakan **Seed bernilai 9**)  
  * **Gambar yang Diharapkan**  
    **![dos-d2d8407ec6d6d8947d4c5121691e8e9b20260112122318.jpeg][image7]**

**Skilled (3 pts)**

* Semua ketentuan Basic terpenuhi.  
* Menerapkan masking menggunakan model *segmentation* untuk menghasilkan area *mask* secara otomatis.  
* Membuat fungsi prepare\_outpainting() yang mampu memperluas kanvas ke satu arah tertentu (kiri, kanan, atas, atau bawah).  
* Melakukan proses outpainting pada satu sisi saja menggunakan gambar hasil inpainting sebagai input.

**Advanced (4 pts)**

* Semua ketentuan Skilled terpenuhi.  
* Mengembangkan logika outpainting lebih lanjut untuk mendukung fitur “Zoom Out”, sehingga gambar dapat diperluas secara bertahap ke berbagai arah.  
* Menerapkan *Refiner Pattern Logic* dengan menggunakan teknik *Two-Stage Generation* (*Base* \+ *Refiner*).  
  * **Stage 1:** Menghasilkan latent awal menggunakan pipeline Base dengan parameter denoising\_end=0.8.  
  * **Stage 2:** Melanjutkan proses dengan mengoper *latent* tersebut ke *pipelineImg2Img* untuk penyempurnaan hasil menggunakan parameter denoising\_start=0.8.

### **Kriteria 3: Membuat Interface dengan Streamlit**

* Melengkapi logic generate gambar dan menggunakan interface yang memanfaatkan Streamlit yang telah disediakan di template notebook.   
* *Interface*wajib memiliki beberapa komponen berikut:  
  * *Text input* untuk memasukkan *prompt* dan *negative prompt*.  
  * *Slider*untuk mengatur hyperparameter, yaitu:  
    * guidance\_scale  
    * num\_inference\_steps  
  * Tombol Generate untuk memulai proses pembuatan gambar.  
* Gambar hasil generation harus ditampilkan langsung pada layar setelah proses selesai.  
* Screen record hasil interface yang terbentuk dengan menampilkan tampilan interface-nya cukup 1-5 menit dan simpan videonya dalam format .mp4

**Reject (0 pts)**

* Tidak melengkapi logic generate gambar dan menggunakan interface yang memanfaatkan Streamlit yang telah disediakan di template notebook.   
* *Interface*tidak memiliki beberapa komponen berikut:  
  * *Text input* untuk memasukkan *prompt* dan *negative prompt*.  
  * *Slider*untuk mengatur hyperparameter, yaitu:  
    * guidance\_scale  
    * num\_inference\_steps  
  * Tombol Generate untuk memulai proses pembuatan gambar.  
* Gambar hasil generation tidak ditampilkan langsung pada layar setelah proses selesai.  
* Tidak melakukan screen record hasil interface yang terbentuk dengan menampilkan tampilan interface-nya dan tidak menyimpan videonya dalam format .mp4

**Basic (2 pts)**

* Melengkapi logic generate gambar dan menggunakan interface yang memanfaatkan Streamlit yang telah disediakan di template notebook.   
* *Interface*wajib memiliki beberapa komponen berikut:  
  * *Text input* untuk memasukkan *prompt* dan *negative prompt*.  
  * *Slider*untuk mengatur hyperparameter, yaitu:  
    * guidance\_scale  
    * num\_inference\_steps  
  * Tombol Generate untuk memulai proses pembuatan gambar.  
* Gambar hasil generation harus ditampilkan langsung pada layar setelah proses selesai.  
* Screen record hasil interface yang terbentuk dengan menampilkan tampilan interface-nya cukup 1-5 menit dan simpan videonya dalam format .mp4

**Skilled (3 pts)**

* Semua ketentuan Basic terpenuhi.  
* Menambahkan input num\_images untuk menghasilkan beberapa gambar dalam satu kali proses, kemudian menampilkan hasil batch generation (misalnya 4 gambar) dalam format Grid 2×2.  
* Mengintegrasikan Dropdown (Selectbox) yang memungkinkan pengguna memilih di antara Scheduler berikut.  
  * Euler A  
  * DPM++  
  * DDIM  
* Menambahkan tombol “*Clear Memory*” pada *interface* pengguna yang berfungsi untuk memanggil gc.collect() dan torch.cuda.empty\_cache(), untuk membantu manajemen memori dan VRAM GPU secara manual.

**Advanced (4 pts)**

* Semua ketentuan  Skilled terpenuhi.  
* Menambahkan tab baru pada *interface* aplikasi yang secara khusus digunakan untuk melakukan proses Inpainting dan outpainting (zoom-out) terhadap gambar yang telah di-generate sebelumnya.  
* Mengintegrasikan library **streamlit-drawable-canvas** ke dalam aplikasi, sehingga pengguna dapat mencoret atau menggambar langsung pada gambar hasil generasi di browser untuk membentuk mask, yang kemudian dikirimkan ke fungsi Inpainting.

# Ketentuan Penilaian

**Perhitungan Nilai**

Nilai akhir yang Anda dapatkan diperoleh melalui perhitungan formula berikut.

| Nilai Akhir \= Total Points / Jumlah Kriteria |
| :---- |

**Catatan**:  
Perhitungan nilai akhir di atas digunakan apabila setiap kriteria mendapatkan nilai 2 pts atau tidak ada kriteria yang ditolak.

**Tabel Penilaian:**   
Adapun untuk penilaian submission dapat dilihat pada tabel berikut.

| Ketentuan Penilaian |  |  |  |  |  |
| :---: | :---: | :---: | :---: | :---: | ----- |
| **Nilai Akhir** | **Nilai Dicoding** | **Nilai Huruf** | **Level of Mastery** | **Makna Nilai** | **Keterangan** |
| \< 1 | Rejected | E | \- | Tidak Lulus | Anda sudah mencoba, tetapi belum memenuhi kompetensi minimal. |
| 1 \- \< 2 | Bintang 2 | D | Bellow Basic | Kurang | Anda sudah memenuhi semua kompetensi minimal, tetapi terdapat area yang masih bisa ditingkatkan. |
| 2 \- \< 3 | Bintang 3 | C | Basic | Cukup | Anda sudah memenuhi semua kompetensi minimal dari learning objective. |
| 3 \- \< 4 | Bintang 4 | B | Skilled | Mahir | Anda sudah memenuhi semua kompetensi dengan baik atau mahir. |
| 4 | Bintang 5 | A | Advanced | Tingkat Lanjut | Anda sudah memenuhi semua kompetensi dengan sangat baik atau tingkat lanjut. |

# Ketentuan Berkas

Beberapa poin ini perlu diperhatikan ketika mengirimkan berkas submission salah satunya menggunakan bahasa pemrograman Python. Lalu dokumen yang dikumpulkan adalah sebagai berikut.

* Notebook Pipeline tempat Anda bereksperimen dengan format .ipynb.  
  * **Template Notebook Pipeline:**[\[Template\]\_Pipeline\_submission\_BFGAI\_Nama-siswa.ipynb](https://colab.research.google.com/drive/1LrsNIPwbgM4bg2bLYNbvy9eX_AEgnX1U?usp=sharing)  
* Notebook Streamlit yang digunakan untuk membuat interface dengan format .ipynb.  
  * **Template Notebook Streamlit:** [\[Template\]\_Streamlit\_submission\_BFGAI\_Nama-siswa.ipynb](https://colab.research.google.com/drive/13ULZSc8FA-zVoOUkcDFk7RCRIRgqWB6M?usp=sharing)  
* Video Demo Singkat dari aplikasi Streamlit dengan format .mp4 sebagai bukti otentik bahwa aplikasi pernah berjalan lancar.  
* Kumpulkan seluruh pekerjaan Anda dalam 1 folder dan kirim dalam bentuk yang telah di-zip.  
* File .ipynb yang dikirim telah dijalankan terlebih dahulu sehingga output ada tanpa reviewer perlu menjalankan ulang notebook.

BFGAI\_Nama-siswa.zip

├── Pipeline\_submission\_BFGAI\_Nama-siswa.ipynb

├── Streamlit\_submission\_BFGAI\_Nama-siswa.ipynb

├── video\_demo\_aplikasi\_BFGAI.mp4

* ├── requirements.txt

# Tips & Trik

1. Bagi yang belum mengetahui cara mendapatkan Authentication Token Ngrok milik sendiri, Anda dapat mengikuti langkah-langkah berikut ini.  
   1. Kunjungi laman web Ngrok melalui tautan berikut ini: [ngrok.com](https://ngrok.com/)  
      [![dos-cea25efce6c9d9bcacadd5cdfd0e132920260115170040.jpeg][image8]](https://ngrok.com/) 

   2. Setelah itu, lakukan *sign up* atau *sign in* dengan akun Google milik Anda  
   3. Anda kemudian akan diarahkan ke homepage Ngrok dan segera akses bagian *“Your Authtoken”* seperti yang ditunjukan pada gambar di bawah ini.  
      ![dos-3ab3f4cd286e9f0989ba7b234d25fc3720260115170100.jpeg][image9]  
   4. Setelah itu, Anda dapat langsung meng-*copy authentication token* yang tersedia pada tampilan tersebut dan kembali ke notebook proyek.  
2. Hindari penggunaan *Stable Diffusion XL* (SDXL) untuk kebutuhan aplikasi ini, terutama pada lingkungan dengan kapasitas VRAM terbatas. Model SDXL memiliki ukuran parameter dan kebutuhan memori yang jauh lebih besar, sehingga rawan menyebabkan *Out-of-Memory* (OoM), khususnya saat Anda memuat lebih dari satu model. Cara paling sederhana untuk mengenali model SDXL adalah melalui nama model atau repository-nya.  
   ![dos-2996a90a3fb0fc9803916cb1d96f384d20260115170121.jpeg][image10]  
   Model SDXL hampir selalu mengandung kata kunci berikut pada nama repositorinya.  
   * qsdxl  
   * stable-diffusion-xl  
   * sd-xl

     Contoh:  
   * stabilityai/stable-diffusion-xl-base-1.0  
   * stabilityai/stable-diffusion-xl-refiner-1.0  
3. Hindari memuat ulang model berulang kali untuk setiap task yang berbeda. Jika beberapa usecase atau task memungkinkan untuk menggunakan arsitektur dan checkpoint model yang sama, sebaiknya gunakan instance model yang sama. Hal ini dapat memberikan Anda keuntungan.  
   * Mengurangi waktu yang dibutuhkan untuk loading banyak model baru  
   * Mengefisiensi penggunaan VRAM dan Disk atau penyimpanan

     Selama perbedaannya hanya pada parameter atau treatment dengan fungsi tambahan, tidak diperlukan inisialisasi model baru.  
4. Untuk membuat file requirements.txt terdapat beberapa cara salah satunya menggunakan pip freeze atau pipreqs. Berikut cara penggunaan dan perbedaannya.  
   * **pip freeze**  
     pip freeze menghasilkan daftar semua library Python yang diinstal di lingkungan saat ini beserta versinya.  
   * pip freeze requirements.txt  
   * **pipreqs**  
     pipreqs menghasilkan file requirements.txt yang hanya mencantumkan library yang digunakan dalam proyek berdasarkan impor yang ada dalam file kode.  
   * pipreqs /path/to/your/project  
   * Tentunya kedua cara tersebut memiliki kelebihan dan kekurangan. Untuk mengetahui lebih lengkap terkait freeze dan pipreqs, Anda dapat membaca di tautan berikut: [Ternyata Mengelola Dependensi Proyek Python Semudah Ini, lo\!.](https://www.dicoding.com/blog/ternyata-mengelola-dependensi-proyek-python-semudah-ini-lo/)  
5. Untuk export project yang Anda kerjakan di Colaboratory sebagai berkas ipynb, klik tombol file yang berada di pojok kiri atas Colaboratory dan pilih download .ipynb.  
   ![dos-90b3925e3ca03d28fa6ec278dad5d32120260115170330.jpeg][image11] 

 

2. 

# lainnya

### **Submission yang Tidak Sesuai Kriteria**

Jika **tidak sesuai dengan kriteria**, submission Anda akan **ditolak** oleh reviewer. Berikut poin-poinnya.

1. **Tidak melampirkan file** yang diminta pada ketentuan berkas submission.  
2. Tidak menggunakan atau mengubah struktur template yang telah disediakan.  
3. Menambahkan kode atau fitur di luar instruksi yang diberikan.  
4. Dokumen notebook **tidak dijalankan terlebih dahulu**, sehingga output sel kode tidak terekam.  
5. Tidak menampilkan hasil generate gambar pada antarmuka Streamlit.  
6. Tidak mengimplementasikan fitur wajib sesuai level, mulai dari Basic, lalu Skilled, hingga ke Advanced.  
7. Menggunakan model atau pipeline di luar yang dianjurkan, misalnya tidak menggunakan *Stable Diffusion*, tetapi menggunakan model lain seperti GAN.

   ### **Forum Diskusi**

Jika mengalami kesulitan, Anda bisa bertanya langsung ke [forum diskusi](https://www.dicoding.com/academies/818/discussions/459602).

### **Ketentuan Proses Review**

Beberapa hal yang perlu Anda ketahui mengenai proses review.

* Tim penilai akan mengulas submission Anda dalam waktu selambatnya 3 hari kerja, tidak termasuk hari Sabtu, Minggu, dan libur nasional.  
* Tidak disarankan untuk melakukan submit berkali-kali karena akan memperlama proses penilaian yang dilakukan tim penilai.  
* Anda akan mendapat notifikasi hasil pengumpulan submission via email atau dapat mengecek status submission pada akun Dicoding.
