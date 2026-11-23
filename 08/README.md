# Praktikum Minggu 08

# Bab 1. Tujuan Pembelajaran

Setelah menyelesaikan praktikum Modul 8, mahasiswa diharapkan mampu:

1. Memahami konsep arsitektur Microservices dalam sistem terdistribusi.
2. Memahami hubungan antara frontend dan backend melalui layanan REST API.
3. Menggunakan Python dan `uv` untuk menyiapkan lingkungan pengembangan aplikasi.
4. Menggunakan FastAPI untuk membuat layanan REST API.
5. Menggunakan SQLModel sebagai ORM untuk menghubungkan aplikasi Python dengan database SQLite.
6. Membuat tabel database menggunakan SQLModel.
7. Membuat RESTful API endpoint untuk menampilkan data dari database.
8. Menguji RESTful API menggunakan perintah `curl`.

# Bab 2. Dasar Teori

## 2.1 Microservices

Microservices merupakan salah satu arsitektur yang digunakan dalam pengembangan sistem terdistribusi. Pada arsitektur ini, aplikasi dibangun menggunakan beberapa layanan atau service yang memiliki fungsi masing-masing.

Secara umum, aplikasi terdiri dari frontend dan backend. Frontend merupakan bagian aplikasi yang berisi tampilan atau UI/UX dan menjadi tempat pengguna berinteraksi dengan sistem. Sementara itu, backend bertugas menyediakan layanan yang dibutuhkan oleh frontend.

Komunikasi antara frontend dan backend dapat dilakukan menggunakan beberapa teknologi, seperti REST API, GraphQL, dan gRPC.

Pada praktikum ini digunakan REST API dengan FastAPI sebagai framework backend dan SQLModel sebagai ORM untuk mengelola data pada database.

## 2.2 REST API

REST API merupakan mekanisme komunikasi antara aplikasi dengan layanan backend menggunakan protokol HTTP. REST API memungkinkan aplikasi melakukan pertukaran data melalui endpoint tertentu.

Beberapa metode HTTP yang umum digunakan antara lain:

- **GET:** digunakan untuk mengambil atau menampilkan data.
- **POST:** digunakan untuk menambahkan data.
- **PUT:** digunakan untuk memperbarui data.
- **DELETE:** digunakan untuk menghapus data.

Pada praktikum ini digunakan metode GET untuk menampilkan seluruh data yang tersimpan di database SQLite.

## 2.3 FastAPI

FastAPI merupakan framework berbasis Python yang digunakan untuk membangun layanan API. FastAPI mendukung pembuatan endpoint HTTP dan validasi data menggunakan sistem type hints Python.

Pada praktikum ini, FastAPI digunakan untuk membuat endpoint yang mengambil data dari database dan mengembalikannya dalam bentuk JSON.

## 2.4 SQLModel

SQLModel merupakan pustaka Python yang digunakan untuk mengelola database menggunakan pendekatan Object Relational Mapping (ORM).

SQLModel menggabungkan fitur SQLAlchemy dan Pydantic sehingga struktur tabel database dapat didefinisikan menggunakan class Python.

Dengan SQLModel, proses pembuatan tabel, penyimpanan data, dan pengambilan data dapat dilakukan melalui kode Python.

## 2.5 SQLite

SQLite merupakan sistem database relasional yang menyimpan data dalam sebuah file. SQLite tidak membutuhkan server database terpisah sehingga cukup praktis digunakan untuk aplikasi berskala kecil maupun kegiatan pembelajaran.

Pada praktikum ini SQLite digunakan sebagai tempat penyimpanan data yang nantinya akan diakses melalui FastAPI.

## 2.6 Python dan uv

Python merupakan bahasa pemrograman yang digunakan untuk membuat aplikasi pada praktikum ini.

Sementara itu, `uv` merupakan perangkat yang digunakan untuk mengelola instalasi Python, virtual environment, dan package. Dengan menggunakan `uv`, dependensi aplikasi dapat dipasang dan dikelola pada lingkungan virtual yang terpisah dari instalasi Python utama.

# Bab 3. Persiapan Praktikum di Windows

## 3.1 Langkah 1 — Menyiapkan Perangkat Praktikum

Pada praktikum ini digunakan Windows dengan lingkungan Ubuntu melalui WSL. Penggunaan Ubuntu WSL dilakukan agar perintah Linux yang digunakan pada proses instalasi dan konfigurasi dapat dijalankan melalui terminal.

Perangkat dan aplikasi yang dibutuhkan:

1. Windows 10 atau Windows 11.
2. Ubuntu WSL.
3. Visual Studio Code atau editor teks lainnya.
4. Python versi 3.14.4.
5. uv.
6. SQLite.
7. Web browser.
8. Terminal Ubuntu WSL.

Periksa apakah Python sudah tersedia:

```bash
python3 --version
```

Periksa instalasi uv:

```bash
uv --version
```

Periksa instalasi SQLite:

```bash
sqlite3 --version
```

<img src="images/01.png" width="700">

Penjelasan:
Perintah terebut digunakan untuk memeriksa ketersediaan Python, uv, dan SQLite pada lingkungan Ubuntu WSL. Modul mensyaratkan penggunaan Python versi 3.14.4 serta uv yang sudah terpasang dan dipahami penggunaannya.

## 3.2 Langkah 2 — Menyiapkan Folder Praktikum
Masuk ke direktori repository praktikum:

```bash
cd "/mnt/c/Dev/Learn Code/semester3/TERDISTRIBUSI/prak-dis-dec"
```

Buat folder Modul 08:

```bash
mkdir -p 08
cd 08
```

Buat folder source code dan dokumentasi gambar:

```bash
mkdir -p src
mkdir -p images
```

Struktur direktori yang digunakan:

```text
08/
├── images/
├── src/
└── README.md
```

<img src="images/02.a.png" width="700">
<img src="images/02.b.png" width="700">

Penjelasan:
Folder `src` digunakan untuk menyimpan source code aplikasi FastAPI dan SQLModel. Folder `images` digunakan untuk menyimpan screenshot setiap tahapan praktikum, sedangkan `README.md` digunakan sebagai dokumentasi laporan.

## 3.3 Langkah 3 — Memeriksa Instalasi Python Menggunakan uv
Periksa daftar versi Python yang tersedia:

```bash
uv python list
```

Pastikan Python versi 3.14.4 tersedia. Jika belum tersedia, instal menggunakan:

```bash
uv python install 3.14.4
```

Atur versi Python untuk project:

```bash
uv python pin 3.14.4
```

<img src="images/03.png" width="700">

Penjelasan:
Perintah `uv python list` digunakan untuk melihat daftar versi Python yang tersedia. Jika Python versi 3.14.4 belum terpasang, perintah `uv python install 3.14.4` digunakan untuk mengunduh dan memasangnya. Selanjutnya, `uv python pin 3.14.4` digunakan untuk menentukan versi Python yang digunakan pada project.

## 3.4 Langkah 4 — Membuat Virtual Environment
Pastikan terminal berada di dalam folder `08`, kemudian masuk ke folder source code:

```bash
cd src
```

Buat virtual environment menggunakan Python 3.14.4:

```bash
uv venv --python 3.14.4
```

Aktifkan virtual environment:

```bash
source .venv/bin/activate
```

Periksa versi Python:

```bash
python --version
```

<img src="images/04.png" width="700">

Penjelasan:
Virtual environment digunakan untuk memisahkan package yang dibutuhkan aplikasi dari instalasi Python utama. Dengan demikian, dependensi yang digunakan dalam project dapat dikelola secara terpisah. Pada praktikum ini virtual environment dibuat menggunakan Python versi 3.14.4.

## 3.5 Langkah 5 — Menginstal FastAPI dan SQLModel
Pastikan virtual environment sudah aktif.
Instal FastAPI dengan standard dependencies dan SQLModel:

```bash
uv pip install "fastapi[standard]" sqlmodel
```

Setelah proses instalasi selesai, periksa package yang sudah terpasang:

```bash
uv pip list
```

<img src="images/05.a.png" width="700">
<img src="images/05.b.png" width="700">

Penjelasan:
Perintah `uv pip install` digunakan untuk memasang pustaka yang diperlukan dalam pembuatan aplikasi. FastAPI digunakan untuk membuat REST API, sedangkan SQLModel digunakan untuk mengelola database melalui model Python.

# Bab 4. Praktikum A — Menyiapkan Database SQLite

## 4.1 Langkah 1 — Memeriksa Instalasi SQLite
Periksa apakah SQLite sudah terpasang:

```bash
sqlite3 --version
```

<img src="images/06.png" width="700">

Penjelasan:
SQLite digunakan sebagai database untuk menyimpan data aplikasi. Pada praktikum ini SQLite dipilih karena dapat digunakan secara langsung melalui file database tanpa memerlukan server database terpisah.

## 4.2 Langkah 2 — Membuat Database
Pastikan terminal berada di direktori `src` dan virtual environment sudah aktif.
Buat file database menggunakan perintah:

```bash
sqlite3 inventaris.db
```

Jika berhasil, terminal akan masuk ke SQLite shell.
Untuk keluar dari SQLite shell, gunakan:

```sql
.quit
```

Periksa file database yang telah dibuat:

```bash
ls -l inventaris.db
```

<img src="images/07.png" width="700">

Penjelasan:
Perintah `sqlite3 inventaris.db` digunakan untuk membuat atau membuka database dengan nama `inventaris.db`. Database tersebut akan digunakan oleh aplikasi Python untuk menyimpan data inventaris barang.

# Bab 5. Praktikum B — Membuat Source Code REST API

## 5.1 Langkah 1 — Membuat File Source Code
Pada tugas Modul 08, tabel yang dibuat harus berbeda dari tabel contoh `Sdm` pada modul. Oleh karena itu, pada praktikum ini digunakan tabel `Inventaris` yang berisi informasi barang.
Tabel tersebut memiliki satu primary key dan menggunakan lima jenis tipe data sesuai ketentuan tugas:

| Kolom | Tipe Data | Keterangan |
|---|---|---|
| id | INT | Primary key |
| kode | CHAR | Kode barang |
| nama | VARCHAR | Nama barang |
| tersedia | BOOLEAN | Status ketersediaan |
| harga | FLOAT | Harga barang |

Buat file `service.py` di dalam folder `src`:

```bash
nano service.py
```

Masukkan source code berikut
Simpan file menggunakan `Ctrl + O`, tekan `Enter`, kemudian keluar dengan `Ctrl + X`.

<img src="images/08.png" width="700">

Penjelasan:
Source code tersebut digunakan untuk membuat model database dan REST API menggunakan FastAPI serta SQLModel.

Penjelasan bagian kode:

- `class Inventaris(SQLModel, table=True)` digunakan untuk mendefinisikan model yang akan menjadi tabel database.
- `id` merupakan primary key dengan tipe data integer.
- `kode` menggunakan tipe `CHAR(5)` untuk menyimpan kode barang.
- `nama` menggunakan tipe `VARCHAR(100)` untuk menyimpan nama barang.
- `tersedia` menggunakan tipe Boolean untuk menyimpan status ketersediaan barang.
- `harga` menggunakan tipe Float untuk menyimpan harga barang.
- `create_engine()` digunakan untuk membuat koneksi ke database SQLite.
- `get_session()` digunakan untuk menyediakan session database.
- `FastAPI()` digunakan untuk membuat aplikasi API.
- `SQLModel.metadata.create_all(engine)` digunakan untuk membuat tabel berdasarkan model yang telah didefinisikan.
- `@app.get("/inventaris/")` merupakan endpoint GET yang digunakan untuk menampilkan seluruh data inventaris.
- `select(Inventaris)` digunakan untuk mengambil data dari tabel Inventaris.

## 5.2 Langkah 2 — Membuat Script untuk Mengisi Lima Data
Buat file baru dengan nama `seed.py`:

```bash
nano seed.py
```

Masukkan kode berikut:

```python
from sqlmodel import Session, SQLModel, create_engine
from service import Inventaris, engine


SQLModel.metadata.create_all(engine)

data_inventaris = [
    Inventaris(
        kode="BR001",
        nama="Laptop",
        tersedia=True,
        harga=8500000.0
    ),
    Inventaris(
        kode="BR002",
        nama="Keyboard",
        tersedia=True,
        harga=350000.0
    ),
    Inventaris(
        kode="BR003",
        nama="Mouse",
        tersedia=False,
        harga=150000.0
    ),
    Inventaris(
        kode="BR004",
        nama="Monitor",
        tersedia=True,
        harga=1750000.0
    ),
    Inventaris(
        kode="BR005",
        nama="Headset",
        tersedia=False,
        harga=275000.0
    )
]


with Session(engine) as session:
    session.add_all(data_inventaris)
    session.commit()

print("Lima data inventaris berhasil dimasukkan.")
```

Simpan file dengan `Ctrl + O`, tekan `Enter`, kemudian keluar menggunakan `Ctrl + X`.

<img src="images/09.png" width="700">

Penjelasan:
File `seed.py` digunakan untuk memasukkan lima data ke dalam tabel Inventaris menggunakan Python.
Data yang dimasukkan terdiri dari lima barang, yaitu Laptop, Keyboard, Mouse, Monitor, dan Headset. Setiap data memiliki kode barang, nama barang, status ketersediaan, dan harga.
Perintah `session.add_all()` digunakan untuk menambahkan seluruh data ke session database, sedangkan `session.commit()` digunakan untuk menyimpan perubahan ke database SQLite.

## 5.3 Langkah 3 — Menjalankan Script Python
Pastikan terminal berada di dalam folder `src` dan virtual environment masih aktif.
Jalankan script untuk memasukkan data:

```bash
python seed.py
```

Jika proses berhasil, script akan menampilkan pesan:

```text
Lima data inventaris berhasil dimasukkan.
```

<img src="images/10.png" width="700">

Penjelasan:
Perintah `python seed.py` digunakan untuk menjalankan script Python yang telah dibuat. Script tersebut akan membuat tabel jika belum tersedia, kemudian memasukkan lima data inventaris ke database SQLite.

## 5.4 Langkah 4 — Memeriksa Isi Database SQLite
Untuk memastikan data telah tersimpan, buka database menggunakan SQLite:

```bash
sqlite3 inventaris.db
```

Tampilkan struktur tabel:

```sql
.schema inventaris
```

Tampilkan seluruh data:

```sql
SELECT * FROM inventaris;
```

Keluar dari SQLite shell:

```sql
.quit
```

<img src="images/11.png" width="700">

Penjelasan:
Perintah `.schema inventaris` digunakan untuk melihat struktur tabel yang telah dibuat. Sementara itu, perintah `SELECT * FROM inventaris;` digunakan untuk menampilkan seluruh data yang tersimpan pada tabel.

Tahap ini dilakukan untuk memeriksa bahwa tabel Inventaris telah terbentuk dan lima data sudah masuk ke dalam database SQLite.

# Bab 6. Praktikum C — Menjalankan REST API

## 6.1 Langkah 1 — Menjalankan Aplikasi FastAPI
Pastikan terminal berada di dalam direktori `src` dan virtual environment sudah aktif.
Jalankan aplikasi FastAPI menggunakan perintah:

```bash
uvicorn service:app --reload
```

Jika aplikasi berhasil dijalankan, terminal akan menampilkan informasi bahwa server berjalan pada alamat lokal.

Alamat server:

```text
http://127.0.0.1:8000
```

<img src="images/12.png" width="700">

Penjelasan:
Perintah `uvicorn service:app --reload` digunakan untuk menjalankan aplikasi FastAPI.
Keterangan:

- `uvicorn` merupakan server ASGI yang digunakan untuk menjalankan aplikasi FastAPI.
- `service` menunjukkan nama file Python tanpa ekstensi `.py`.
- `app` merupakan objek aplikasi FastAPI yang dibuat di dalam file `service.py`.
- `--reload` digunakan agar server melakukan pemuatan ulang ketika terdapat perubahan pada source code selama proses pengembangan.

## 6.2 Langkah 2 — Mengakses Endpoint REST API
Setelah server berjalan, buka browser dan akses endpoint berikut:

```text
http://127.0.0.1:8000/inventaris/
```

Endpoint tersebut digunakan untuk menampilkan seluruh data yang telah disimpan pada database SQLite.

<img src="images/13.png" width="700">

Penjelasan:
Endpoint `/inventaris/` menggunakan metode GET untuk mengambil seluruh data dari tabel Inventaris. Data yang diperoleh dari database kemudian dikembalikan oleh FastAPI dalam format JSON. Dengan demikian, data yang sebelumnya disimpan menggunakan script Python dapat diakses melalui REST API.

## 6.3 Langkah 3 — Mengakses Dokumentasi API
FastAPI menyediakan dokumentasi API secara otomatis.
Buka alamat berikut pada browser:

```text
http://127.0.0.1:8000/docs
```

<img src="images/14.png" width="700">

Penjelasan:
Halaman `/docs` merupakan dokumentasi interaktif yang disediakan oleh FastAPI. Melalui halaman tersebut, endpoint yang telah dibuat dapat dilihat dan diuji secara langsung.
Dokumentasi ini membantu pengembang memahami endpoint yang tersedia beserta metode HTTP yang digunakan.

## 6.4 Langkah 4 — Menguji REST API Menggunakan curl
Sesuai tugas Modul 08, hasil RESTful API endpoint harus ditampilkan menggunakan `curl`.
Buka terminal Ubuntu WSL baru. Pastikan server FastAPI pada terminal sebelumnya masih berjalan.
Jalankan perintah:

```bash
curl http://127.0.0.1:8000/inventaris/
```

<img src="images/15.png" width="700">

Penjelasan:
Perintah `curl` digunakan untuk mengirimkan HTTP request ke endpoint REST API. Pada pengujian ini digunakan alamat `http://127.0.0.1:8000/inventaris/` untuk mengambil seluruh data inventaris. Jika endpoint berjalan dengan benar, hasil respons akan menampilkan lima data dalam format JSON. Data tersebut berasal dari database SQLite yang sebelumnya telah diisi menggunakan script Python.

# Bab 7. Tugas Modul 08

Pada bagian ini dilakukan pengerjaan tugas Modul 08 mengenai penerapan arsitektur Microservices menggunakan SQLite, SQLModel, dan FastAPI. Tugas dikerjakan dengan membuat sebuah tabel baru yang berbeda dari tabel `Sdm` pada contoh modul, kemudian mengisi data ke dalam database dan menyediakan RESTful API untuk menampilkan seluruh data tersebut. Berdasarkan instruksi pada modul, terdapat empat ketentuan yang harus dikerjakan:

1. Membuat satu tabel baru menggunakan SQLite yang berbeda dari tabel pada contoh, memiliki satu primary key, serta mempunyai tipe data INT, CHAR, VARCHAR, BOOLEAN, dan FLOAT.
2. Mengisi lima data menggunakan script Python.
3. Membuat RESTful API endpoint untuk menampilkan seluruh data yang telah dimasukkan.
4. Menampilkan hasil RESTful API endpoint menggunakan perintah `curl`.

Dalam pengerjaan ini digunakan tabel bernama `Inventaris` yang berfungsi untuk menyimpan data barang.

## 7.1 Langkah 1 — Menyiapkan Folder dan File Praktikum
Sebelum membuat program, terlebih dahulu pastikan terminal berada di direktori `08/src` dan virtual environment sudah aktif.
Periksa lokasi direktori menggunakan perintah:

```bash
pwd
```

Pastikan direktori yang ditampilkan berakhir dengan:

```text
/prak-dis-dec/08/src
```

Selanjutnya, periksa apakah virtual environment sudah aktif. Jika belum, jalankan:

```bash
source .venv/bin/activate
```

Buat dua file Python yang akan digunakan dalam pengerjaan tugas, yaitu `service.py` dan `seed.py`.

```bash
touch service.py seed.py
```

File `service.py` digunakan untuk mendefinisikan tabel database dan membuat RESTful API menggunakan FastAPI. Sementara itu, file `seed.py` digunakan untuk memasukkan lima data barang ke dalam database menggunakan Python.

Periksa isi direktori:

```bash
ls
```

<img src="images/16.png" width="700">

**Penjelasan:**
Pada tahap ini dilakukan persiapan direktori kerja dan file program. Pemisahan file `service.py` dan `seed.py` bertujuan agar proses pengelolaan database dan proses pengisian data memiliki fungsi masing-masing sehingga program lebih mudah dipahami dan dikelola.

## 7.2 Langkah 2 — Membuat Tabel Baru Menggunakan SQLite
Pada langkah ini dibuat sebuah tabel baru bernama `Inventaris`. Tabel tersebut digunakan untuk menyimpan informasi barang dengan struktur kolom sesuai ketentuan tugas.
Struktur tabel yang dibuat adalah sebagai berikut:

| No. | Nama Kolom | Tipe Data | Keterangan |
|---|---|---|---|
| 1 | id | INT | Primary key dan identitas barang |
| 2 | kode | CHAR(5) | Kode barang dengan panjang tetap 5 karakter |
| 3 | nama | VARCHAR(100) | Nama barang dengan panjang maksimal 100 karakter |
| 4 | tersedia | BOOLEAN | Status ketersediaan barang |
| 5 | harga | FLOAT | Harga barang dalam bentuk bilangan desimal |

**Membuat source code service.py**

Buka file `service.py` menggunakan VS Code:

```bash
code service.py
```

Kemudian masukkan source code berikut:

<img src="images/16.b.png" width="700">

**Penjelasan source code:**

1. `from typing import List` digunakan untuk mengimpor tipe data List yang dipakai dalam menentukan bentuk respons API.
2. `FastAPI` digunakan untuk membuat aplikasi RESTful API.
3. `Depends` digunakan untuk menyediakan dependensi session database pada endpoint.
4. `SQLModel` digunakan untuk mendefinisikan struktur tabel dan mengelola data database.
5. `Field` digunakan untuk menentukan atribut kolom, termasuk primary key.
6. `Column`, `CHAR`, dan `VARCHAR` digunakan untuk menentukan tipe data kolom kode dan nama.
7. `class Inventaris(SQLModel, table=True)` digunakan untuk membuat model yang akan direpresentasikan sebagai tabel database.
8. `__tablename__ = "inventaris"` menentukan nama tabel yang dibuat di SQLite.
9. `id` merupakan kolom primary key dengan tipe data INT. Nilainya dibuat secara otomatis ketika data baru dimasukkan.
10. `kode` menggunakan tipe data CHAR(5) untuk menyimpan kode barang.
11. `nama` menggunakan tipe data VARCHAR(100) untuk menyimpan nama barang.
12. `tersedia` menggunakan tipe data Boolean untuk menunjukkan apakah barang tersedia atau tidak.
13. `harga` menggunakan tipe data Float untuk menyimpan harga barang.
14. `create_engine("sqlite:///inventaris.db")` digunakan untuk membuat koneksi ke database SQLite bernama `inventaris.db`.
15. `SQLModel.metadata.create_all(engine)` digunakan untuk membuat tabel berdasarkan model yang telah didefinisikan apabila tabel belum tersedia.
16. Fungsi `get_session()` digunakan untuk menyediakan koneksi session database.
17. `app = FastAPI()` digunakan untuk membuat aplikasi FastAPI.
18. `@app.get("/inventaris/")` merupakan endpoint dengan metode GET yang digunakan untuk mengambil seluruh data inventaris.
19. `select(Inventaris)` digunakan untuk membuat perintah pengambilan seluruh data dari tabel Inventaris.
20. `session.exec(statement).all()` digunakan untuk menjalankan perintah dan mengambil seluruh hasil data dari database.

**Membuat database dan tabel**

Setelah source code disimpan, jalankan perintah berikut:

```bash
python -c "from service import engine; print('Database dan tabel Inventaris berhasil disiapkan.')"
```

Perintah tersebut akan mengimpor konfigurasi database dari `service.py`. Ketika file diimpor, perintah `SQLModel.metadata.create_all(engine)` akan dijalankan sehingga database `inventaris.db` dan tabel `inventaris` dibuat apabila belum tersedia.

Periksa file yang telah terbentuk:

```bash
ls
```

Apabila berhasil, akan terdapat file `inventaris.db` di dalam direktori `src`.

**Screenshot:**

<img src="images/17.png" width="700">

**Penjelasan:**
Pada tahap ini telah dibuat database SQLite bernama `inventaris.db` dan tabel `inventaris` berdasarkan model yang didefinisikan menggunakan SQLModel. Tabel tersebut memiliki satu primary key dan kolom dengan tipe data sesuai ketentuan tugas Modul 08.

## 7.3 Langkah 3 — Membuat Script Python untuk Mengisi Lima Data
Setelah database dan tabel berhasil dibuat, langkah berikutnya adalah memasukkan lima data barang ke dalam tabel `inventaris`.
Proses pengisian data dilakukan menggunakan script Python yang disimpan dalam file `seed.py`.
Buka file tersebut:

```bash
code seed.py
```

Masukkan source code berikut:

<img src="images/18.png" width="700">

**Penjelasan source code:**

1. `from sqlmodel import Session` digunakan untuk mengimpor Session yang berfungsi mengelola transaksi database.
2. `from service import engine, Inventaris` digunakan untuk mengambil koneksi database dan model tabel Inventaris dari file `service.py`.
3. Variabel `data_barang` berisi lima objek Inventaris yang akan dimasukkan ke dalam database.
4. Setiap objek memiliki kode, nama, status ketersediaan, dan harga barang.
5. `with Session(engine) as session` digunakan untuk membuka session database.
6. `session.add_all(data_barang)` digunakan untuk menambahkan seluruh lima objek ke dalam session.
7. `session.commit()` digunakan untuk menyimpan perubahan secara permanen ke database.
8. `print()` digunakan untuk menampilkan pesan setelah proses pengisian data selesai.

**Menjalankan script Python**

Setelah source code disimpan, jalankan perintah berikut melalui terminal:

```bash
python seed.py
```

Apabila berhasil, terminal akan menampilkan:

```text
Lima data inventaris berhasil dimasukkan.
```

**Screenshot:**

<img src="images/19.png" width="700">

**Penjelasan:**
Pada tahap ini dilakukan pengisian lima record ke dalam tabel `inventaris` menggunakan script Python. Data yang dimasukkan terdiri dari lima barang, yaitu Laptop, Keyboard, Mouse, Monitor, dan Headset. Setiap data mempunyai kode barang, nama barang, status ketersediaan, serta harga.

## 7.4 Langkah 4 — Memeriksa Data pada Database SQLite
Setelah proes pengisian data selesai, dilakukan pemeriksaan untuk memastikan bahwa lima data telah tersimpan di dalam database.

Jika SQLite CLI sudah tersedia, jalankan:

```bash
sqlite3 inventaris.db
```

Setelah masuk ke SQLite, tampilkan daftar tabel:

```sql
.tables
```

Selanjutnya, tampilkan struktur tabel:

```sql
.schema inventaris
```

Untuk menampilkan seluruh data yang telah dimasukkan, jalankan:

```sql
SELECT * FROM inventaris;
```

Untuk keluar dari SQLite, gunakan:

```sql
.quit
```

**Screenshot:**

<img src="images/20.png" width="700">

**Penjelasan:**
Pemeriksaan database dilakukan untuk memastikan tabel `inventaris` sudah terbentuk dan berisi lima record sesuai dengan data yang dimasukkan melalui script Python. Perintah `.tables` digunakan untuk menampilkan tabel yang tersedia, sedangkan perintah `SELECT` digunakan untuk mengambil seluruh isi tabel.

## 7.5 Langkah 5 — Menjalankan RESTful API Menggunakan FastAPI
Setelah database berisi lima data, langkah berikutnya adalah menjalankan aplikasi FastAPI agar data dapat diakses melalui RESTful API.
Pastikan terminalberada di direktori `08/src` dan virtual environment masih aktif.
Jalankan perintah berikut:

```bash
uvicorn service:app --reload
```

Keterangan:

- `uvicorn` merupakan server ASGI yang digunakan untuk menjalankan aplikasi FastAPI.
- `service` menunjukkan nama file Python yang digunakan, yaitu `service.py`.
- `app` menunjukkan objek aplikasi FastAPI yang didefinisikan di dalam file tersebut.
- `--reload` digunakan agar server melakukan pemuatan ulang secara otomatis ketika terdapat perubahan source code.

Apabila berhasil, server akan berjalan pada alamat:

```text
http://127.0.0.1:8000
```

Terminal akan menampilkan informasi bahwa aplikasi telah berjalan dan siap menerima request.

**Screenshot:**

<img src="images/21.png" width="700">

**Penjelasan:**
Pada tahap ini aplikasi FastAPI dijalankan menggunakan Uvicorn. Server tersebut berfungsi menerima permintaan dari client dan memberikan respons berdasarkan endpoint yang telah dibuat. Database SQLite menjadi tempat penyimpanan data yang diakses oleh aplikasi.

## 7.6 Langkah 6 — Memeriksa Endpoint RESTful API
Setelah server berjalan, endpoint yang telah dibuat dapat diperiksa melalui browser.
Buka browser dan masukkan alamat berikut:

```text
http://127.0.0.1:8000/docs
```

Halaman tersebut merupakan dokumentasi interaktif FastAPI yang menampilkan endpoint yang tersedia.
Pada halaman dokumentasi, cari endpoint:

```text
GET /inventaris/
```

Klik endpoint tersebut, kemudian pilih tombol **Try it out** dan klik **Execute** untuk mengirimkan permintaan GET.

FastAPI akan menjalankan fungsi `read_inventaris()` untuk mengambil seluruh data dari tabel `inventaris`.

**Screenshot:**

<img src="images/22.png" width="700">

**Penjelasan:**
Halaman dokumentasi `/docs` digunakan untuk melihat dan menguji endpoint yang tersedia pada aplikasi FastAPI. Endpoint `GET /inventaris/` berfungsi mengambil seluruh data inventaris dari database dan mengembalikannya dalam format JSON.

## 7.7 Langkah 7 — Menguji RESTful API Menggunakan curl
Tahap terakhir adalah melakukan pengujian endpoint menggunakan perintah `curl`, sesuai dengan instruksi tugas pada Modul 08.
Biarkan terminal pertama tetap menjalankan server FastAPI. Kemudian buka terminal kedua.
Masuk kembali ke direktori praktikum:

```bash
cd "/mnt/c/Dev/Learn Code/semester3/TERDISTRIBUSI/prak-dis-dec/08/src"
```

Jalankan perintah berikut untuk mengakses endpoint:

```bash
curl http://127.0.0.1:8000/inventaris/
```

Perintah tersebut digunakan untuk mengirimkan HTTP GET request ke endpoint `/inventaris/`.
Apabila proses berhasil, server akan memberikan respons berupa JSON yang berisi seluruh data inventaris.
**Screenshot:**

<img src="images/23.png" width="700">

**Penjelasan:**
Pada tahap ini dilakukan pengujian RESTful API menggunakan `curl`. Perintah tersebut mengirimkan request GET kepada server FastAPI. Server kemudian menjalankan fungsi `read_inventaris()` untuk mengambil seluruh data dari database SQLite.
Hasil pengujian ditampilkan dalam format JSON. Dengan munculnya lima data barang pada respons, dapat diperiksa bahwa endpoint berhasil menyediakan data yang sebelumnya dimasukkan menggunakan script Python.

## 7.8 Analisis Hasil Pengerjaan Tugas

Berdasarkan pengerjaan tugas Modul 08, telah dibuat sebuah tabel baru bernama `inventaris` menggunakan SQLite. Tabel tersebut berbeda dari tabel `Sdm` yang terdapat pada contoh modul dan memiliki satu primary key serta kolom bertipe INT, CHAR, VARCHAR, BOOLEAN, dan FLOAT.
Selanjutnya, lima data barang dimasukkan menggunakan script Python melalui file `seed.py`. Proses penyimpanan data dilakukan menggunakan SQLModel dengan bantuan session database.
RESTful API kemudian dibuat menggunakan FastAPI dengan endpoint `GET /inventaris/`. Endpoint tersebut digunakan untuk mengambil seluruh data yang tersimpan pada database SQLite.
Pengujian dilakukan menggunakan perintah `curl` untuk mengirimkan request kepada endpoint. Respons yang diterima berupa data JSON yang berisi seluruh data inventaris.
Dengan demikian, pengerjaan tugas telah menerapkan penggunaan SQLite sebagai database, SQLModel sebagai ORM untuk mengelola data, serta FastAPI sebagai framework untuk menyediakan RESTful API.


# Bab 8. Kesimpulan

Pada praktikum Modul 08, dipelajari penerapan arsitektur Microservices melalui pembuatan layanan backend menggunakan REST API. Praktikum dimulai dengan menyiapkan lingkungan Python menggunakan uv, membuat virtual environment, serta memasang FastAPI dan SQLModel sebagai pustaka yang digunakan dalam pengembangan aplikasi.

Selanjutnya, dibuat database SQLite dengan tabel Inventaris yang memiliki satu primary key dan beberapa tipe data, yaitu INT, CHAR, VARCHAR, BOOLEAN, dan FLOAT. Lima data inventaris dimasukkan menggunakan script Python dan disimpan ke dalam database.

Setelah database dan data tersedia, aplikasi FastAPI dibuat untuk menyediakan endpoint yang dapat menampilkan seluruh data inventaris dalam bentuk JSON. Endpoint tersebut kemudian diuji melalui browser dan perintah `curl`.

Melalui praktikum ini, mahasiswa dapat memahami bagaimana aplikasi backend menyediakan layanan melalui REST API, bagaimana Python berinteraksi dengan database SQLite menggunakan SQLModel, serta bagaimana data dapat diakses melalui endpoint dalam sebuah arsitektur layanan.