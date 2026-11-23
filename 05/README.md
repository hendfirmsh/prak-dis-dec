# Praktikum Minggu 05

# Bab 1. Tujuan Pembelajaran

Setelah menyelesaikan praktikum Modul 5, mahasiswa diharapkan mampu:

1. Memahami konsep Fault Tolerance pada sistem terdistribusi.
2. Memahami konsep Load Balancing untuk meningkatkan ketersediaan aplikasi.
3. Membuat dan menjalankan aplikasi web menggunakan framework Blacksheep.
4. Menggunakan Docker Compose untuk menjalankan beberapa instance aplikasi.
5. Memahami penggunaan Nginx sebagai proxy load balancer.
6. Memahami konsep Failure Detection menggunakan mekanisme heartbeat.
7. Memahami penerapan retry untuk menangani kegagalan komunikasi.
8. Memahami pola desain Circuit Breaker untuk mencegah kegagalan berantai.

# Bab 2. Dasar Teori

## 2.1 Fault Tolerance
Fault Tolerance merupakan kemampuan suatu sistem untuk tetap beroperasi ketika terjadi kegagalan pada sebagian komponennya. Dalam sistem terdistribusi, kegagalan dapat terjadi pada aplikasi, server, jaringan, maupun layanan lain yang saling terhubung.
Penerapan Fault Tolerance bertujuan untuk mengurangi dampak kegagalan sehingga layanan tetap dapat digunakan oleh pengguna.

## 2.2 Load Balancing
Load Balancing merupakan teknik untuk membagi permintaan yang masuk ke beberapa instance aplikasi atau server. Teknik ini digunakan agar beban kerja tidak hanya ditangani oleh satu instance.
Dengan menjalankan lebih dari satu instance aplikasi, sistem dapat memiliki ketersediaan layanan yang lebih baik. Pada praktikum ini, proses Load Balancing dilakukan menggunakan Docker Compose dan Nginx.

## 2.3 Docker dan Docker Compose
Docker merupakan platform yang digunakan untuk membangun dan menjalankan aplikasi di dalam container. Container memungkinkan aplikasi dijalankan bersama dependensi yang dibutuhkan dalam lingkungan yang lebih konsisten.
Docker Compose digunakan untuk mengatur beberapa service container melalui file konfigurasi `docker-compose.yml`. Pada praktikum ini, Docker Compose digunakan untuk menjalankan aplikasi Blacksheep dan Nginx secara bersamaan serta membuat dua instance aplikasi.

## 2.4 Nginx
Nginx merupakan web server yang juga dapat digunakan sebagai reverse proxy dan load balancer. Nginx menerima permintaan dari pengguna kemudian meneruskannya ke server aplikasi yang berada di belakangnya.
Dalam praktikum ini, Nginx digunakan sebagai perantara antara pengguna dan beberapa instance aplikasi Blacksheep.

## 2.5 Blacksheep
Blacksheep merupakan framework web berbasis Python yang mendukung ASGI. Framework ini digunakan untuk membuat aplikasi web yang akan dijadikan contoh dalam penerapan Load Balancing.
Pada praktikum ini, aplikasi Blacksheep dibuat menggunakan template bawaan dan digunakan untuk menguji proses menjalankan beberapa instance aplikasi.

## 2.6 Failure Detection
Failure Detection merupakan proses untuk mendeteksi apakah suatu komponen atau layanan sedang berjalan atau mengalami kegagalan.
Pada sistem terdistribusi, proses ini diperlukan karena aplikasi dapat mengalami gangguan akibat server tidak aktif, koneksi terputus, maupun layanan yang tidak memberikan respons.

## 2.7 Heartbeat
Heartbeat merupakan mekanisme untuk memeriksa ketersediaan suatu layanan melalui pengiriman permintaan atau pemeriksaan secara berkala.
Jika layanan memberikan respons, maka layanan dapat dianggap aktif. Sebaliknya, jika layanan tidak memberikan respons sesuai yang diharapkan, kondisi tersebut dapat menjadi indikasi adanya kegagalan.

## 2.8 Retry
Retry merupakan mekanisme untuk mengulangi suatu permintaan ketika terjadi kegagalan. Mekanisme ini berguna ketika kegagalan bersifat sementara, misalnya akibat gangguan jaringan atau layanan yang belum siap.

Pada praktikum ini digunakan library Tenacity untuk mengatur percobaan ulang permintaan. Pengaturan retry dapat mencakup jumlah percobaan dan jeda waktu antarpercobaan.

## 2.9 Circuit Breaker
Circuit Breaker merupakan pola desain yang digunakan untuk mencegah kegagalan berantai dengan menghentikan sementara permintaan menuju layanan yang mengalami kegagalan.
Circuit Breaker memiliki tiga status utama:

- **Closed:** permintaan diizinkan dan kegagalan dipantau.
- **Open:** permintaan dihentikan sementara setelah jumlah kegagalan mencapai batas tertentu.
- **Half-Open:** sejumlah permintaan percobaan diizinkan untuk memeriksa apakah layanan sudah pulih.

Jika permintaan percobaan berhasil, Circuit Breaker kembali ke status Closed. Jika masih gagal, Circuit Breaker kembali ke status Open.

# Bab 3. Persiapan Praktikum di Windows

## 3.1 Langkah 1 — Menyiapkan Perangkat Praktikum
Pastikan perangkat dan aplikasi berikut telah tersedia:
1. Windows 10 atau Windows 11.
2. PowerShell.
3. Python melalui uv.
4. Docker Desktop.
5. Web browser.
6. Visual Studio Code (opsional, untuk mengelola file praktikum).

Periksa instalasi uv:

```powershell
uv --version
```

Periksa versi Python:

```powershell
python --version
```

Periksa instalasi Docker:

```powershell
docker --version
docker compose version
```

Periksa apakah Docker Engine dapat digunakan:

```powershell
docker ps
```

<img src="images/01.png" width="700">

Penjelasan:
Perintah tersebut digunakan untuk memeriksa apakah uv, Python, Docker, dan Docker Compose sudah tersedia melalui PowerShell. Docker Desktop harus dalam keadaan berjalan agar perintah Docker dapat digunakan.

## 3.2 Langkah 2 — Menyiapkan Folder Praktikum
Masuk ke direktori repository praktikum:

```powershell
cd "C:\Dev\Learn Code\semester3\TERDISTRIBUSI\prak-dis-dec"
```

Buat folder Modul 5:

```powershell
mkdir 05
cd 05
```

Buat folder untuk menyimpan dokumentasi dan file pendukung:

```powershell
mkdir images
mkdir src
```

Struktur direktori awal:

```text
05/
├── images/
├── src/
└── README.md
```

<img src="images/02.png" width="700">

Penjelasan:
Folder `src` digunakan untuk menyimpan file dan source code yang digunakan dalam praktikum. Folder `images` digunakan untuk menyimpan screenshot setiap tahapan praktikum, sedangkan `README.md` digunakan sebagai laporan.

## 3.3 Langkah 3 — Menyiapkan Python dan uv
Masuk ke folder kerja:

```powershell
cd src
mkdir workspace-05
cd workspace-05
```

Periksa versi Python yang tersedia melalui uv:

```powershell
uv python list
```
Tentukan versi Python untuk project:

```powershell
uv python pin 3.14.4
```
Buat virtual environment:
```powershell
uv venv
```
Aktifkan virtual environment pada PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```
Periksa versi Python:
```powershell
python --version
```

<img src="images/03.png" width="700">

Penjelasan:
Pada praktikum ini digunakan Python versi 3.14.4 dan uv sebagai pengelola lingkungan Python. Virtual environment dibuat agar dependensi yang digunakan selama praktikum terpisah dari instalasi Python utama. Perintah aktivasi virtual environment disesuaikan dengan Windows PowerShell. Pada Linux, modul menggunakan perintah `source .venv/bin/activate`.

# Bab 4. Praktikum A — Load Balancing Aplikasi

## 4.1 Langkah 1 — Menginstal Blacksheep dan Blacksheep CLI
Pastikan virtual environment sudah aktif.
Instal framework Blacksheep:

```powershell
uv pip install blacksheep
```

Instal Blacksheep CLI:

```powershell
uv pip install blacksheep-cli
```

<img src="images/04.png" width="700">
<img src="images/04.b.png" width="700">

Penjelasan:
Blacksheep digunakan sebagai framework untuk membuat aplikasi web berbasis Python. Sementara itu, Blacksheep CLI digunakan untuk membantu proses pembuatan project melalui terminal.

## 4.2 Langkah 2 — Membuat Project Blacksheep
Pada terminal di direktori `workspace-05`.
Jalankan perintah:

```powershell
blacksheep create
```

Pada proses pembuatan project, gunakan konfigurasi sesuai petunjuk :

- Project name: `blacksheep_lb`
- Template: `mvc`
- OpenAPI Documentation: `yes`
- Settings library: `essentials-configuration`
- Configuration format: `TOML`

Setelah proses selesai, periksa direktori project:

```powershell
Get-ChildItem
```

<img src="images/05.png" width="700">

Penjelasan:
Perintah `blacksheep create` digunakan untuk membuat project aplikasi baru. Pada tahap ini dipilih template MVC dengan konfigurasi sesuai petunjuk modul. Hasilnya adalah direktori `blacksheep_lb` yang berisi struktur awal aplikasi Blacksheep.

## 4.3 Langkah 3 — Menginstal Dependensi Project
Masuk ke direktori aplikasi:

```powershell
cd blacksheep_lb
```

Instal dependensi yang tercantum pada `requirements.txt`:

```powershell
uv pip install -r requirements.txt
```

<img src="images/06.png" width="700">

Penjelasan:
File `requirements.txt` berisi daftar package yang dibutuhkan oleh aplikasi. Perintah tersebut digunakan untuk memasang seluruh dependensi agar aplikasi dapat dijalankan dengan baik.

## 4.4 Langkah 4 — Menjalankan Aplikasi Blacksheep
Jalankan aplikasi menggunakan perintah:

```powershell
python dev.py
```

Setelah server berjalan, buka browser dan akses:

```text
http://localhost:44777
```

<img src="images/07.png" width="700">

Penjelasan:
Perintah `python dev.py` digunakan untuk menjalankan server pengembangan aplikasi Blacksheep. Aplikasi dapat diakses melalui browser menggunakan alamat `localhost` pada port 44777.
Tahap ini dilakukan untuk memastikan aplikasi dapat berjalan secara lokal sebelum dikemas menggunakan Docker.

## 4.5 Langkah 5 — Memeriksa Dockerfile Aplikasi
Pada direktori `blacksheep_lb`, periksa file `Dockerfile` yang telah dibuat oleh Blacksheep CLI.

<img src="images/08.png" width="700">

Penjelasan:
Dockerfile merupakan file yang berisi instruksi untuk membangun Docker Image. Pada project Blacksheep, Dockerfile digunakan untuk menyiapkan lingkungan Python, memasang dependensi aplikasi, dan menentukan konfigurasi ketika container dijalankan. Sesuai modul, aplikasi di dalam container menggunakan port 80, berbeda dengan port 44777 yang digunakan ketika aplikasi dijalankan secara lokal.

## 4.6 Langkah 6 — Menyiapkan Direktori Nginx
Kembali ke direktori `workspace-05`:
Buat direktori untuk konfigurasi Nginx:
Masuk ke direktori Nginx
Buat file bernama `Dockerfile`

Isi file `Dockerfile` dengan konfigurasi berikut:

```dockerfile
FROM nginx

RUN rm /etc/nginx/conf.d/default.conf

COPY nginx.conf /etc/nginx/nginx.conf
```

<img src="images/09.png" width="700">

Penjelasan:
Dockerfile tersebut menggunakan image Nginx sebagai dasar. File konfigurasi bawaan Nginx dihapus, kemudian diganti dengan file `nginx.conf` yang akan dibuat pada langkah berikutnya.

## 4.7 Langkah 7 — Membuat Konfigurasi Nginx
Masih di dalam direktori `nginx`, buat file konfigurasi
Isi file `nginx.conf`:

```nginx
events {
    worker_connections 4096;
}

http {
    upstream backend {
        server bs_app:80;
    }

    server {
        listen 80;

        location / {
            proxy_pass http://backend;
        }
    }
}
```

<img src="images/10.png" width="700">

Penjelasan:
Konfigurasi tersebut digunakan untuk mengatur Nginx sebagai reverse proxy. Bagian `upstream backend` mendefinisikan kelompok server aplikasi yang akan dituju. Sementara itu, `proxy_pass` digunakan untuk meneruskan permintaan yang masuk ke Nginx menuju backend . Nama `bs_app` mengacu pada service aplikasi yang akan didefinisikan dalam file Docker Compose.

## 4.8 Langkah 8 — Membuat File Docker Compose
Kembali ke direktori `workspace-05`
Buat file `docker-compose.yml`
Isi file `docker-compose.yml`:

```yaml
services:
  bs_app:
    build: ./blacksheep_lb

  nginx:
    container_name: nginx
    build: ./nginx
    ports:
      - "80:80"
    depends_on:
      - bs_app
```

<img src="images/11.png" width="700">

Penjelasan:
File `docker-compose.yml` digunakan untuk mengatur service yang akan dijalankan oleh Docker Compose.
Pada konfigurasi tersebut terdapat dua service, yaitu:

- `bs_app`: aplikasi Blacksheep yang akan dijalankan dalam container.
- `nginx`: service Nginx yang berfungsi sebagai reverse proxy dan load balancer.

Bagian `ports` digunakan untuk menghubungkan port 80 pada komputer host dengan port 80 di dalam container Nginx. Sementara itu, `depends_on` menunjukkan bahwa service Nginx bergantung pada service `bs_app`.

## 4.9 Langkah 9 — Memeriksa Struktur Direktori
Periksa struktur direktori praktikum:

<img src="images/12.png" width="700">

Penjelasan:
Struktur tersebut menunjukkan pemisahan antara aplikasi Blacksheep, konfigurasi Nginx, dan file Docker Compose. Pemisahan direktori ini mempermudah pengelolaan masing-masing komponen dalam penerapan Load Balancing.

## 4.10 Langkah 10 — Menjalankan Dua Instance Aplikasi
Pastikan Docker Desktop sudah berjalan dan terminal berada di direktori `workspace-05`, yaitu direktori yang berisi `docker-compose.yml`.
Jalankan :

```powershell
docker compose up --build -d --scale bs_app=2
```

<img src="images/13.png" width="700">

Penjelasan:
Perintah tersebut digunakan untuk membangun image dan menjalankan service yang telah didefinisikan dalam Docker Compose.
Keterangan:
- `up`: menjalankan service.
- `--build`: membangun image sebelum container dijalankan.
- `-d`: menjalankan container di latar belakang.
- `--scale bs_app=2`: menjalankan dua instance dari service `bs_app`.
Dengan menjalankan dua instance aplikasi, praktikum dapat mengamati penerapan beberapa instance aplikasi di belakang Nginx.

## 4.11 Langkah 11 — Memeriksa Container yang Berjalan
Periksa container yang sedang berjalan:

```powershell
docker ps
```

<img src="images/14.png" width="700">

Penjelasan:
Perintah `docker ps` digunakan untuk menampilkan daftar container yang sedang berjalan. Pada tahap ini, periksa apakah terdapat dua container aplikasi `bs_app` dan satu container Nginx.
Hasil aktual pemeriksaan dicatat berdasarkan tampilan terminal setelah perintah dijalankan.

## 4.12 Langkah 12 — Menguji Aplikasi Melalui Nginx
Buka browser dan akses alamat:

```text
http://localhost
```

<img src="images/15.png" width="700">

Penjelasan:
Pengujian ini dilakukan untuk memastikan aplikasi dapat diakses melalui Nginx. Pengguna tidak perlu mengakses instance aplikasi secara langsung karena permintaan terlebih dahulu diterima oleh Nginx.

## 4.13 Langkah 13 — Memeriksa Log Container
Periksa daftar cotainer:

```powershell
docker ps
```

Kemudian periksa log container aplikasi menggunakan ID atau nama container yang ditampilkan:

```powershell
docker logs <container_id>
```

<img src="images/16.png" width="700">

Penjelasan:
Perintah `docker logs` digunakan untuk melihat keluaran log dari container. Log dapat digunakan untuk mengamati aktivitas aplikasi dan membantu memeriksa apakah permintaan dari pengguna diterima oleh instance aplikasi Untuk memastikan pembagian permintaan benar-benar terjadi pada kedua instance, perhatikan log dari masing-masing container. Jangan menyimpulkan bahwa kedua instance telah menerima permintaan sebelum hasil log diperiksa.

## 4.14 Langkah 14 — Menghentikan Service Docker Compose
Setelah pengujian selesai, hentikan seluruh service menggunakan perintah:

```powershell
docker compose down
```

<img src="images/17.png" width="700">

Penjelasan:
Perintah `docker compose down` digunakan untuk menghentikan dan menghapus container serta jaringan yang dibuat oleh Docker Compose. Langkah ini dilakukan agar resource yang digunakan selama praktikum tidak terus berjalan setelah pengujian selesai.

# Bab 5. Praktikum B — Failure Detection

## 5.1 Langkah 1 — Menyiapkan File Praktikum Failure Detection
Pada bagian ini digunakan beberapa script Python yang disediakan untuk menguji mekanisme Failure Detection.
Struktur direktori yang dibutuhkan berdasarkan modul:

<img src="images/18.png" width="700">

Penjelasan:
Direktori `heartbeat` digunakan untuk menyimpan script pemeriksaan ketersediaan server. Sementara itu, direktori `failure-detection` digunakan untuk menyimpan script pengujian mekanisme retry dan circuit breaker.

## 5.2 Langkah 2 — Menguji Mekanisme Heartbeat Saat Server Tidak Aktif
Pastikan aplikasi Blacksheep tidak sedang berjalan pada port 44777.
Buka PowerShell dan masuk ke direktori `heartbeat`:

```powershell
cd .\heartbeat
```

Jalankan script:

```powershell
python check-server.py localhost 44777
```

<img src="images/19.png" width="700">

Penjelasan:
Pengujian pertama dilakukan ketika aplikasi Blacksheep tidak aktif. Script digunakan untuk memeriksa apakah server pada alamat `localhost` dengan port `44777` dapat memberikan respons.
Hasil pengujian dicatat sesuai keluaran yang muncul pada terminal. Ketika server tidak aktif, pemeriksaan seharusnya menunjukkan bahwa layanan tidak dapat dihubungi.

## 5.3 Langkah 3 — Menguji Mekanisme Heartbeat Saat Server Aktif
Jalankan aplikasi Blacksheep pada terminal lain:

```powershell
cd .\workspace-05\blacksheep_lb
python dev.py
```

Setelah aplikasi berjalan, buka PowerShell baru dan jalankan kembali script heartbeat:

```powershell
cd .\workspace-05\heartbeat
python check-server.py localhost 44777
```

<img src="images/20.a.png" width="700">
<img src="images/20.b.png" width="700">

Penjelasan:
Pada pengujian kedua, aplikasi Blacksheep sudah aktif sehingga script heartbeat kembali dijalankan untuk memeriksa ketersediaan server.
Hasil dari pengujian ini dibandingkan dengan pengujian ketika server tidak aktif. Perbedaan respons menunjukkan bagaimana mekanisme heartbeat dapat digunakan untuk mengetahui kondisi suatu layanan.

## 5.4 Langkah 4 — Menginstal Library Tenacity
Pastikan virtual environment telah aktif.

Instal library Tenacity:

```powershell
uv pip install tenacity
```

Periksa package yang telah terpasang:

```powershell
uv pip show tenacity
```

<img src="images/21.png" width="700">

Penjelasan:
Tenacity merupakan library Python yang digunakan untuk mengatur mekanisme pengulangan suatu operasi ketika terjadi kegagalan. Pada praktikum ini, Tenacity digunakan untuk membantu penerapan retry ketika aplikasi mencoba mengakses layanan yang tidak selalu tersedia.

## 5.5 Langkah 5 — Menguji Retry Saat Aplikasi Aktif
Pastikan aplikasi Blacksheep berjalan pada port 44777.
Buka PowerShell baru, kemudian masuk ke direktori `failure-detection`:

```powershell
cd .\workspace-05\failure-detection
```

Jalankan script:

```powershell
python check-retry.py
```

<img src="images/22.png" width="700">

Penjelasan:
Pengujian dilakukan ketika aplikasi Blacksheep aktif. Script `check-retry.py` digunakan untuk mengirim permintaan ke aplikasi dan mengamati proses retry yang diterapkan.
Berdasarkan potongan kode , mekanisme retry menggunakan Tenacity dengan batas percobaan sebanyak lima kali dan jeda dua detik antarpercobaan. Hasil aktual tetap dicatat berdasarkan keluaran script ketika dijalankan.

## 5.6 Langkah 6 — Menguji Retry Saat Aplikasi Tidak Aktif
Hentikan aplikasi Blacksheep dengan menekan `Ctrl + C` pada terminal tempat server berjalan.
Setelah aplikasi berhenti, jalankan kembali:

```powershell
python check-retry.py
```

<img src="images/23.png" width="700">

Penjelasan:
Pada tahap ini, script dijalankan ketika aplikasi Blacksheep tidak aktif. Permintaan yang dikirim tidak dapat memperoleh respons normal dari server sehingga mekanisme retry akan mencoba mengulangi permintaan sesuai konfigurasi. Perbedaan hasil dengan pengujian sebelumnya digunakan untuk memahami bagaimana retry menangani kegagalan komunikasi dengan layanan.

## 5.7 Langkah 7 — Menguji Circuit Breaker Saat Aplikasi Aktif
Pastikan aplikasi Blacksheep kembali berjalan pada port 44777.
Buka PowerShell baru dan masuk ke direktori `failure-detection`:

```powershell
cd .\workspace-05\failure-detection
```

Jalankan script:

```powershell
python check-circuit-breaker.py
```

<img src="images/24.png" width="700">

Penjelasan:
Pengujian pertama dilakukan ketika aplikasi Blacksheep aktif. Script `check-circuit-breaker.py` digunakan untuk mengamati bagaimana mekanisme Circuit Breaker menangani permintaan menuju layanan. Berdasarkan potongan kode, konfigurasi Circuit Breaker menggunakan batas kegagalan sebanyak tiga kali dan waktu reset selama sepuluh detik.

## 5.8 Langkah 8 — Menguji Circuit Breaker Saat Aplikasi Tidak Aktif
Hentikan aplikasi Blacksheep dengan menekan `Ctrl + C`.
Setelah server berhenti, jalankan kembali:

```powershell
python check-circuit-breaker.py
```

<img src="images/25.a.png" width="700">
<img src="images/25.b.png" width="700">

Penjelasan:
Pengujian dilakukan ketika aplikasi Blacksheep tidak aktif. Pada kondisi ini, permintaan yang dikirim akan mengalami kegagalan karena server tidak memberikan respons.
Circuit Breaker akan memantau jumlah kegagalan. Ketika batas kegagalan tercapai, statusnya dapat berubah dari Closed menjadi Open sehingga permintaan berikutnya dihentikan sementara. Setelah waktu reset tercapai, Circuit Breaker dapat memasuki status Half-Open untuk menguji apakah layanan telah pulih.

# Bab 6. Kesimpulan

Praktikum Modul 5 membahas penerapan Fault Tolerance pada sistem terdistribusi melalui dua materi utama, yaitu Load Balancing dan Failure Detection. Pada bagian Load Balancing, aplikasi Blacksheep dijalankan menggunakan Docker Compose dengan dua instance aplikasi dan Nginx sebagai reverse proxy. Pada bagian Failure Detection, dilakukan pengujian mekanisme heartbeat, retry menggunakan Tenacity, dan Circuit Breaker untuk menangani kondisi ketika layanan mengalami kegagalan. Melalui praktikum ini, mahasiswa dapat memahami beberapa cara untuk meningkatkan ketersediaan aplikasi dan mengurangi dampak kegagalan pada sistem terdistribusi.