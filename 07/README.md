# Praktikum Minggu 07

# Bab 1. Tujuan Pembelajaran

Setelah menyelesaikan praktikum Modul 7, mahasiswa diharapkan mampu:

1. Memahami konsep Cloud Computing dan model layanan XaaS.
2. Membedakan karakteristik layanan SaaS, PaaS, dan IaaS beserta contoh penerapannya.
3. Menyiapkan dan menjalankan aplikasi web menggunakan Python dan Flask.
4. Memahami konsep containerization dalam pengembangan aplikasi.
5. Membuat Dockerfile dan membangun Docker Image dari aplikasi Flask.
6. Menjalankan aplikasi berbasis container menggunakan Docker.
7. Memahami penggunaan Podman sebagai alternatif untuk membangun dan menjalankan container.

# Bab 2. Dasar Teori

## 2.1 Cloud Computing

Cloud Computing merupakan teknologi yang memungkinkan pengguna mengakses sumber daya komputasi melalui jaringan internet. Sumber daya tersebut dapat berupa server, penyimpanan, aplikasi, database, maupun layanan komputasi lainnya.

Dengan Cloud Computing, pengguna tidak harus menyediakan seluruh infrastruktur secara mandiri karena sumber daya komputasi dapat disediakan dan dikelola oleh penyedia layanan cloud sesuai kebutuhan.

## 2.2 XaaS (Everything as a Service)

XaaS merupakan konsep penyediaan berbagai layanan teknologi informasi melalui internet. Layanan ini memungkinkan pengguna memanfaatkan sumber daya teknologi tanpa harus memiliki dan mengelola seluruh infrastrukturnya sendiri.

Beberapa model layanan XaaS yang dibahas dalam praktikum ini adalah:

**a. Software as a Service (SaaS)**

SaaS merupakan layanan perangkat lunak yang dapat digunakan secara langsung melalui internet. Pengguna tidak perlu melakukan instalasi maupun mengelola infrastruktur aplikasi secara mandiri.

Contoh: Google Workspace, yang menyediakan layanan Gmail, Google Drive, Google Docs, Google Sheets, dan Google Meet.

**b. Platform as a Service (PaaS)**

PaaS merupakan layanan yang menyediakan platform untuk mengembangkan, menjalankan, dan mengelola aplikasi. Pengembang dapat berfokus pada pembuatan aplikasi tanpa harus mengelola seluruh infrastruktur server.

Contoh: Microsoft Azure App Service, yang menyediakan platform untuk menjalankan aplikasi web dan API.

**c. Infrastructure as a Service (IaaS)**

IaaS merupakan layanan penyediaan infrastruktur komputasi virtual melalui internet. Pengguna dapat mengatur server virtual, sistem operasi, jaringan, dan penyimpanan sesuai kebutuhan.

Contoh: Amazon EC2, yang menyediakan server virtual dengan konfigurasi sumber daya sesuai kebutuhan pengguna.

## 2.3 Containerization

Containerization merupakan teknologi untuk mengemas aplikasi beserta dependensi yang dibutuhkan ke dalam sebuah container. Dengan teknologi ini, aplikasi dapat dijalankan pada lingkungan yang berbeda dengan konfigurasi yang lebih konsisten.

Container berbeda dengan Virtual Machine karena container berbagi kernel sistem operasi host, sedangkan Virtual Machine menjalankan sistem operasi sendiri.

## 2.4 Docker

Docker merupakan platform yang digunakan untuk membangun, mengemas, dan menjalankan aplikasi di dalam container. Docker menggunakan Dockerfile sebagai instruksi untuk membangun sebuah image.

Beberapa komponen Docker antara lain:

- **Dockerfile:** File yang berisi instruksi untuk membangun image.
- **Docker Image:** Template yang berisi aplikasi dan dependensi yang dibutuhkan.
- **Docker Container:** Instance dari image yang sedang dijalankan.
- **Docker Engine:** Komponen yang digunakan untuk menjalankan dan mengelola container.

## 2.5 Podman

Podman merupakan perangkat untuk mengelola container dan image. Podman dapat digunakan sebagai alternatif Docker dan mendukung penggunaan Dockerfile yang sama untuk membangun image.

Pada sistem operasi Windows, Podman menggunakan lingkungan virtual melalui Podman Machine untuk menjalankan container Linux.

## 2.6 Flask

Flask merupakan framework web berbasis Python yang digunakan untuk membangun aplikasi web. Flask memiliki struktur yang sederhana dan dapat dikembangkan sesuai kebutuhan aplikasi.

Dalam praktikum ini, Flask digunakan sebagai aplikasi contoh yang akan dijalankan secara lokal, kemudian dikemas menjadi container menggunakan Docker dan Podman.

# Bab 3. Persiapan Praktikum di Windows

## 3.1 Langkah 1 — Menyiapkan Perangkat Praktikum

Pastikan perangkat dan aplikasi berikut telah tersedia:

1. Windows 10 atau Windows 11.
2. PowerShell.
3. Git.
4. Python melalui uv.
5. Docker Desktop.
6. Podman Desktop.
7. Web browser.

Periksa instalasi Git:

```powershell
git --version
```

Periksa instalasi Docker:

```powershell
docker --version
docker compose version
```

Periksa instalasi Podman:

```powershell
podman --version
```

<img src="images/01.png" width="700">

Penjelasan: perintah tersebut digunakan untuk memeriksa apakah Git, Docker, Docker Compose, dan Podman sudah tersedia melalui terminal PowerShell. Docker Desktop dan Podman Desktop juga harus dijalankan ketika masing-masing digunakan.

## 3.2 Langkah 2 — Menyiapkan Folder Praktikum

Masuk ke direktori repository praktikum:

```powershell
cd "C:\Dev\Learn Code\semester3\TERDISTRIBUSI\prak-dis-dec"
```

Buat folder untuk Modul 7:

```powershell
mkdir 07
cd 07
```

Buat folder untuk source code dan dokumentasi:

```powershell
mkdir src
mkdir images
```

Struktur direktori yang digunakan:

```text
07/
├── images/
├── src/
└── README.md
```

<img src="images/02.png" width="700">

Penjelasan: folder `src` digunakan untuk menyimpan source code aplikasi Flask, sedangkan folder `images` digunakan untuk menyimpan screenshot hasil praktikum. File `README.md` digunakan sebagai laporan praktikum.

# Bab 4. Praktikum A — Mengenal Model Layanan XaaS

## 4.1 Langkah 1 — Mengidentifikasi Layanan SaaS

Pada tahap ini dilakukan pengamatan terhadap layanan Software as a Service (SaaS).

Contoh layanan yang digunakan adalah Google Workspace.

<img src="images/03.png" width="700">

Penjelasan:

Google Workspace merupakan contoh SaaS karena menyediakan berbagai aplikasi yang dapat digunakan secara langsung melalui internet. Pengguna dapat menggunakan Gmail, Google Drive, Google Docs, Google Sheets, dan Google Meet tanpa harus mengelola server maupun infrastruktur aplikasi tersebut.

## 4.2 Langkah 2 — Mengidentifikasi Layanan PaaS

Contoh layanan PaaS yang digunakan adalah Microsoft Azure App Service.

<img src="images/04.png" width="700">

Penjelasan:

Azure App Service merupakan layanan PaaS yang menyediakan platform untuk menjalankan aplikasi web dan API. Pengembang dapat mengunggah dan menjalankan aplikasi tanpa harus mengelola seluruh infrastruktur server secara langsung.

## 4.3 Langkah 3 — Mengidentifikasi Layanan IaaS

Contoh layanan IaaS yang digunakan adalah Amazon EC2.

<img src="images/05.png" width="700">

Penjelasan:

Amazon EC2 merupakan layanan IaaS yang menyediakan server virtual. Pengguna dapat menentukan kapasitas komputasi, sistem operasi, jaringan, serta penyimpanan sesuai kebutuhan.

## 4.4 Langkah 4 — Membandingkan Arsitektur XaaS

Berdasarkan ketiga layanan yang telah diamati, dapat dibuat gambaran perbedaan arsitektur SaaS, PaaS, dan IaaS.

```mermaid
flowchart TB
    A[Cloud Computing]
    A --> B[SaaS]
    A --> C[PaaS]
    A --> D[IaaS]

    B --> E[Aplikasi siap digunakan]
    E --> F[Google Workspace]

    C --> G[Platform pengembangan aplikasi]
    G --> H[Azure App Service]

    D --> I[Infrastruktur server virtual]
    I --> J[Amazon EC2]
```

<img src="images/06.png" width="700">

Penjelasan: ketiga model layanan memiliki tingkat pengelolaan yang berbeda. SaaS menyediakan aplikasi siap pakai, PaaS menyediakan platform untuk mengembangkan dan menjalankan aplikasi, sedangkan IaaS menyediakan infrastruktur komputasi virtual yang dapat dikonfigurasi oleh pengguna.

# Bab 5. Praktikum B — Containerized Application Menggunakan Flask

## 5.1 Langkah 1 — Mengunduh Repository Flask

Masuk ke folder `src`:

```powershell
cd src
```

Unduh repository Flask dari GitHub:

```powershell
git clone https://github.com/pallets/flask
```

Masuk ke folder repository:

```powershell
cd flask
```

Periksa keberadaan folder tutorial:

```powershell
Test-Path ".\examples\tutorial"
```

<img src="images/07.png" width="700">

Penjelasan: perintah `git clone` digunakan untuk mengunduh source code Flask dari GitHub. Folder `examples/tutorial` berisi contoh aplikasi Flask yang digunakan sebagai bahan praktikum.

## 5.2 Langkah 2 — Menyalin Aplikasi Tutorial

Kembali ke direktori `src`:

```powershell
cd ..
```

Salin folder tutorial menjadi folder aplikasi praktikum:

```powershell
Copy-Item -Recurse ".\flask\examples\tutorial" ".\flask-app"
```

Masuk ke folder aplikasi:

```powershell
cd flask-app
```

Periksa isi direktori:

```powershell
Get-ChildItem
```

<img src="images/08.png" width="700">

Penjelasan: folder tutorial disalin menjadi `flask-app` agar proses instalasi dan konfigurasi dapat dilakukan pada direktori kerja praktikum tanpa mengubah repository Flask asli.

## 5.3 Langkah 3 — Menyiapkan Python dan uv

Periksa apakah uv telah tersedia:

```powershell
uv --version
```

Periksa versi Python yang tersedia:

```powershell
uv python list
```

<img src="images/09.png" width="700">


Penjelasan: uv digunakan untuk mengelola instalasi Python, virtual environment, dan package. Pada praktikum ini digunakan Python versi 3.14.4 sesuai langkah yang diminta dalam modul.

## 5.4 Langkah 4 — Membuat Virtual Environment

Buat virtual environment menggunakan perintah:

```powershell
uv venv --python 3.14.4
```

Aktifkan virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Periksa versi Python:

```powershell
python --version
```

<img src="images/10.png" width="700">

Penjelasan: virtual environment digunakan untuk memisahkan dependensi aplikasi dari instalasi Python utama. Dengan demikian, package yang dibutuhkan aplikasi dapat dikelola secara terpisah.

## 5.5 Langkah 5 — Menginstal Dependensi Aplikasi

Pastikan virtual environment masih aktif dan terminal berada di direktori `flask-app`.

Jalankan perintah:

```powershell
uv pip install -e .
```

Periksa package yang telah terpasang:

```powershell
uv pip list
```

<img src="images/11.png" width="700">

Penjelasan: perintah `uv pip install -e .` digunakan untuk menginstal aplikasi beserta dependensi yang tercantum dalam konfigurasi project. Opsi `-e` menunjukkan bahwa instalasi dilakukan dalam mode editable, sedangkan tanda titik menunjukkan direktori project saat ini.

## 5.6 Langkah 6 — Menginisialisasi Database

Sebelum aplikasi dijalankan, lakukan inisialisasi database menggunakan perintah:

```powershell
flask --app flaskr init-db
```

<img src="images/12.png" width="700">

Penjelasan: perintah tersebut menjalankan perintah `init-db` yang disediakan oleh aplikasi Flask tutorial. Proses ini digunakan untuk menyiapkan database awal agar aplikasi dapat menggunakan fitur penyimpanan data.

## 5.7 Langkah 7 — Menjalankan Aplikasi Flask

Setelah database berhasil diinisialisasi, jalankan aplikasi menggunakan perintah:

```powershell
flask --app flaskr run
```

Buka browser dan akses alamat:

```text
http://127.0.0.1:5000
```

<img src="images/13.png" width="700">

Penjelasan: perintah tersebut menjalankan aplikasi Flask menggunakan server pengembangan bawaan Flask. Aplikasi dapat diakses melalui browser menggunakan port 5000.

## 5.8 Langkah 8 — Menguji Aplikasi Flask

Setelah aplikasi berhasil berjalan, lakukan pengujian melalui browser.

Pengujian dilakukan dengan membuka halaman aplikasi, mencoba fitur registrasi, dan melakukan login menggunakan akun yang telah dibuat.

<img src="images/14.png" width="700">

Penjelasan: tahap ini dilakukan untuk memastikan aplikasi Flask dapat diakses melalui browser dan fitur dasar aplikasi dapat digunakan sebelum aplikasi dikemas ke dalam container.

# Bab 6. Praktikum C — Menjalankan Aplikasi Menggunakan Docker

## 6.1 Langkah 1 — Menyiapkan Docker Desktop

Buka Docker Desktop dan tunggu sampai Docker Engine siap digunakan.

Periksa versi Docker melalui PowerShell:

```powershell
docker --version
```

Periksa informasi Docker Engine:

```powershell
docker info
```

<img src="images/15.png" width="700">

Penjelasan: Docker Desktop digunakan untuk menjalankan Docker Engine pada Windows. Perintah `docker info` digunakan untuk memastikan Docker Engine dapat diakses dan siap digunakan untuk membangun serta menjalankan container.

## 6.2 Langkah 2 — Membuat Dockerfile

Pastikan terminal berada di direktori `flask-app`.

Buat file dengan nama `Dockerfile` pada direktori utama aplikasi.

<img src="images/16.png" width="700">

Penjelasan:

- `FROM python:3.14` menentukan image dasar yang menyediakan Python versi 3.14.
- `RUN mkdir /app` membuat direktori aplikasi di dalam image.
- `WORKDIR /app` menentukan direktori kerja.
- `ADD . /app/` menyalin isi project ke dalam direktori aplikasi.
- `RUN pip install -e .` menginstal aplikasi beserta dependensinya.
- `RUN flask --app flaskr init-db` menjalankan inisialisasi database ketika image dibangun.
- `EXPOSE 5000` menunjukkan port yang digunakan aplikasi di dalam container.
- `CMD` menentukan perintah yang dijalankan ketika container dimulai. Parameter `--host=0.0.0.0` memungkinkan aplikasi diakses dari luar container.

## 6.3 Langkah 3 — Membangun Docker Image

Setelah Dockerfile selesai dibuat, jalankan perintah berikut untuk membangun image:

```powershell
docker build -f Dockerfile -t flaskr:1.0.0 .
```

<img src="images/17.png" width="700">

Penjelasan: perintah `docker build` digunakan untuk membangun Docker Image berdasarkan instruksi dalam Dockerfile.

Keterangan:

- `-f Dockerfile` menentukan file konfigurasi yang digunakan.
- `-t flaskr:1.0.0` memberikan nama dan tag pada image.
- `.` menunjukkan direktori saat ini sebagai build context.

## 6.4 Langkah 4 — Memeriksa Docker Image

Setelah proses build selesai, periksa image yang tersedia:

```powershell
docker image ls
```

Periksa detail image:

```powershell
docker image inspect flaskr:1.0.0
```

<img src="images/18.png" width="700">

Penjelasan: perintah `docker image ls` digunakan untuk menampilkan daftar image yang tersedia pada Docker, sedangkan `docker image inspect` digunakan untuk melihat informasi detail dari image yang telah dibuat.

## 6.5 Langkah 5 — Menjalankan Docker Container

Jalankan container menggunakan perintah:

```powershell
docker run -p 5001:5000 flaskr:1.0.0
```

<img src="images/19.png" width="700">

Penjelasan: perintah `docker run` digunakan untuk menjalankan container berdasarkan image `flaskr:1.0.0`.

Parameter `-p 5001:5000` digunakan untuk menghubungkan port 5001 pada komputer host dengan port 5000 di dalam container. Dengan demikian, aplikasi dapat diakses dari luar container melalui port 5001.

## 6.6 Langkah 6 — Menguji Aplikasi di Browser

Buka browser dan akses alamat:

```text
http://localhost:5001
```

<img src="images/20.png" width="700">

Penjelasan: pengujian dilakukan untuk memastikan aplikasi Flask yang berjalan di dalam Docker Container dapat diakses melalui browser menggunakan port yang telah dipetakan.

## 6.7 Langkah 7 — Memeriksa Status Container

Buka PowerShell baru, kemudian jalankan:

```powershell
docker ps
```

<img src="images/21.png" width="700">

Penjelasan: perintah `docker ps` digunakan untuk menampilkan daftar container yang sedang berjalan. Informasi yang ditampilkan meliputi container ID, image, status, dan pemetaan port.

Untuk menghentikan container yang berjalan di terminal utama, tekan `Ctrl + C`.

# Bab 7. Praktikum D — Menjalankan Aplikasi Menggunakan Podman

## 7.1 Langkah 1 — Menyiapkan Podman

Pastikan Podman Desktop telah terpasang dan buka aplikasi tersebut.

Periksa versi Podman:

```powershell
podman --version
```

Periksa status Podman Machine:

```powershell
podman machine list
```

<img src="images/22.png" width="700">

Penjelasan: Podman Machine merupakan lingkungan virtual yang digunakan Podman pada Windows untuk menjalankan container Linux.

## 7.2 Langkah 2 — Membangun Image Menggunakan Podman

Pastikan terminal berada di direktori `flask-app`, yaitu direktori yang memiliki Dockerfile.

Jalankan perintah:

```powershell
podman build -f Dockerfile -t flaskr:1.0.0 .
```

<img src="images/23.png" width="700">
<img src="images/23.2.png" width="700">

Penjelasan: perintah `podman build` digunakan untuk membangun image berdasarkan instruksi yang terdapat pada Dockerfile. Podman dapat menggunakan Dockerfile yang sama dengan Docker untuk membangun aplikasi menjadi container image.

## 7.3 Langkah 3 — Memeriksa Podman Image

Setelah proses build selesai, periksa daftar image:

```powershell
podman image ls
```

<img src="images/24.png" width="700">

Penjelasan: perintah tersebut digunakan untuk menampilkan image yang tersedia pada penyimpanan Podman. Image yang telah dibangun seharusnya memiliki nama `flaskr` dengan tag `1.0.0`.

## 7.4 Langkah 4 — Menjalankan Podman Container

Jalankan aplikasi menggunakan perintah:

```powershell
podman run -p 5001:5000 flaskr:1.0.0
```

<img src="images/25.png" width="700">

Penjelasan: perintah `podman run` digunakan untuk membuat sekaligus menjalankan container dari image yang telah dibangun. Pemetaan port 5001:5000 memungkinkan aplikasi diakses melalui komputer host.

## 7.5 Langkah 5 — Menguji Aplikasi di Browser

Buka browser dan akses alamat:

```text
http://localhost:5001
```

<img src="images/26.png" width="700">

Penjelasan: tahap ini digunakan untuk memastikan aplikasi Flask dapat berjalan dan diakses melalui browser setelah dijalankan menggunakan Podman.

## 7.6 Langkah 6 — Memeriksa Status Container

Buka PowerShell baru, kemudian jalankan:

```powershell
podman ps
```

<img src="images/27.png" width="700">

Penjelasan: perintah `podman ps` digunakan untuk menampilkan container yang sedang berjalan beserta informasi image, status, dan pemetaan port.

Untuk menghentikan container yang berjalan di terminal utama, tekan `Ctrl + C`.

# Bab 8. Kesimpulan

Praktikum Modul 7 membahas konsep Cloud Computing melalui model layanan SaaS, PaaS, dan IaaS serta penerapan containerization pada aplikasi web. Pada praktikum ini, aplikasi Flask disiapkan menggunakan Python dan uv, kemudian dijalankan secara lokal untuk memastikan aplikasi dapat digunakan.Selanjutnya, aplikasi dikemas menjadi Docker Image menggunakan Dockerfile dan dijalankan sebagai container melalui Docker. Proses yang sama juga dilakukan menggunakan Podman sebagai alternatif pengelolaan container. Melalui praktikum ini, mahasiswa dapat memahami proses pengemasan aplikasi beserta dependensinya serta perbedaan penggunaan Docker dan Podman dalam menjalankan aplikasi berbasis container.