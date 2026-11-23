# Praktikum Minggu 06

# Bab 1. Tujuan Pembelajaran
Setelah menyelesaikan praktikum Modul 6, mahasiswa diharapkan mampu:
1. Memahami konsep Distributed File System dan fungsi Hadoop Distributed File System (HDFS).
2. Mengetahui proses instalasi Apache Hadoop pada lingkungan Linux.
3. Memahami fungsi NameNode dan DataNode dalam sistem penyimpanan HDFS.
4. Melakukan konfigurasi Apache Hadoop melalui file konfigurasi XML.
5. Mengatur kebutuhan Java, PDSH, dan SSH untuk menjalankan layanan Hadoop.
6. Menjalankan dan memantau layanan HDFS.
7. Membuat direktori dan menyalin file dari sistem lokal ke HDFS menggunakan perintah Hadoop File System.

# Bab 2. Dasar Teori

## 2.1 Distributed File System
Distributed File System merupakan sistem file yang memungkinkan data disimpan dan dikelola pada beberapa komputer atau node yang saling terhubung melalui jaringan. Sistem ini memungkinkan pengguna mengakses data melalui satu sistem file meskipun penyimpanan sebenarnya tersebar pada beberapa perangkat.
Distributed File System digunakan untuk mendukung penyimpanan dan pengelolaan data dalam jumlah besar. Dengan sistem ini, penyimpanan tidak hanya bergantung pada satu komputer, tetapi dapat melibatkan beberapa node yang bekerja bersama.

## 2.2 Apache Hadoop
Apache Hadoop merupakan framework yang digunakan untuk menyimpan dan memproses data dalam jumlah besar pada lingkungan terdistribusi. Hadoop menyediakan beberapa komponen untuk mendukung pengelolaan data, salah satunya adalah Hadoop Distributed File System (HDFS).
Pada praktikum ini digunakan Apache Hadoop versi 3.5.0 sesuai dengan versi yang tercantum dalam modul.

## 2.3 Hadoop Distributed File System (HDFS)
Hadoop Distributed File System atau HDFS merupakan sistem penyimpanan terdistribusi yang menjadi bagian dari Apache Hadoop. HDFS dirancang untuk menyimpan file berukuran besar dengan membagi data menjadi beberapa blok yang dapat disimpan pada DataNode.
HDFS memiliki dua komponen utama, yaitu:
**a. NameNode**
NameNode bertugas mengelola metadata sistem file. Informasi yang dikelola meliputi nama file, struktur direktori, dan lokasi blok data yang tersimpan pada DataNode.
**b. DataNode**
DataNode bertugas menyimpan blok data secara fisik. DataNode juga berkomunikasi dengan NameNode untuk memberikan informasi mengenai kondisi dan penyimpanan data.
Kedua komponen tersebut bekerja bersama agar file dapat dikelola melalui sistem penyimpanan HDFS.

## 2.4 Java Development Kit (JDK)
Java Development Kit (JDK) merupakan perangkat pengembangan Java yang dibutuhkan untuk menjalankan Apache Hadoop. Hadoop membutuhkan Java sebagai lingkungan runtime untuk menjalankan berbagai layanan dan komponennya.
Berdasarkan modul, JDK versi 17 digunakan untuk server, sedangkan komputer client dapat menggunakan JDK versi 17 atau 21. Pada praktikum ini digunakan JDK 17 agar sesuai dengan persyaratan server yang tercantum dalam modul.

## 2.5 PDSH (Parallel Distributed Shell)
PDSH merupakan perangkat yang digunakan untuk menjalankan perintah pada beberapa komputer atau node secara bersamaan. PDSH dapat menggunakan SSH sebagai metode komunikasi untuk menjalankan perintah pada node yang dituju.
Dalam praktikum ini, PDSH dikonfigurasi agar menggunakan SSH sebagai jenis komunikasi yang digunakan.

## 2.6 SSH (Secure Shell)
SSH merupakan protokol yang digunakan untuk melakukan komunikasi jarak jauh secara aman antara komputer atau node. Dalam lingkungan Hadoop, SSH digunakan untuk membantu menjalankan layanan pada node.
Pada praktikum ini, SSH dikonfigurasi agar koneksi ke localhost dapat dilakukan tanpa harus memasukkan password setiap kali melakukan koneksi. Pengaturan tersebut dilakukan dengan membuat SSH key dan menambahkan public key ke dalam file `authorized_keys`.

## 2.7 Konfigurasi Apache Hadoop
Apache Hadoop menyediakan beberapa file konfigurasi yang digunakan untuk mengatur layanan dan sistem penyimpanannya.
Beberapa file konfigurasi yang digunakan dalam praktikum ini adalah:

1. **hdfs-site.xml**  
   Digunakan untuk mengatur konfigurasi HDFS, salah satunya jumlah replikasi blok data melalui properti `dfs.replication`.

2. **core-site.xml**  
   Digunakan untuk mengatur konfigurasi dasar Hadoop, termasuk alamat sistem file utama melalui properti `fs.defaultFS`.

3. **mapred-site.xml**  
   Digunakan untuk mengatur konfigurasi MapReduce, termasuk framework pemrosesan yang digunakan.

4. **yarn-site.xml**  
   Digunakan untuk mengatur konfigurasi YARN, termasuk layanan tambahan NodeManager dan pengaturan sumber daya memori.

5. **hadoop-env.sh**  
   Digunakan untuk mengatur variabel lingkungan Hadoop, termasuk lokasi instalasi Java melalui `JAVA_HOME`.

## 2.8 Replikasi Data pada HDFS
Replikasi merupakan proses penyimpanan salinan blok data untuk menjaga ketersediaan data pada sistem terdistribusi. Jumlah salinan data yang disimpan diatur melalui properti `dfs.replication` pada file `hdfs-site.xml`.
Pada praktikum ini digunakan nilai replikasi 1 sesuai dengan konfigurasi yang diberikan dalam modul. Artinya, setiap blok data disimpan dengan satu salinan pada lingkungan praktikum.

## 2.9 Operasi File pada HDFS
HDFS menyediakan perintah command line untuk mengelola file dan direktori. Beberapa perintah yang digunakan dalam praktikum ini antara lain:

- `hdfs dfs -mkdir` digunakan untuk membuat direktori pada HDFS.
- `hdfs dfs -ls` digunakan untuk menampilkan isi direktori.
- `hdfs dfs -put` digunakan untuk menyalin file dari sistem lokal ke HDFS.
- `hdfs dfs -du` digunakan untuk menampilkan informasi penggunaan ruang penyimpanan.

Perintah tersebut digunakan untuk melakukan pengelolaan data pada sistem penyimpanan HDFS.

# Bab 3. Persiapan Praktikum di Windows

## 3.1 Langkah 1 — Menyiapkan Perangkat Praktikum
Karena petunjuk Modul 6 menggunakan perintah Linux, praktikum pada Windows dilakukan melalui WSL2 Ubuntu.
Pastikan perangkat dan aplikasi berikut tersedia:

1. Windows 10 atau Windows 11.
2. Windows PowerShell.
3. WSL2.
4. Ubuntu pada WSL2.
5. Web browser.

Periksa apakah WSL sudah tersedia melalui PowerShell
Kemudian periksa distribusi Linux yang terpasang
Ubuntu belum tersedia, instal melalui PowerShell:

```powershell
wsl --install -d Ubuntu
```

Setelah instalasi selesai, buka Ubuntu dan lakukan konfigurasi username serta password Linux.

<img src="images/01.png" width="700">

Penjelasan: WSL2 digunakan untuk menjalankan lingkungan Linux pada Windows. Dengan menggunakan Ubuntu melalui WSL2, perintah instalasi dan konfigurasi Hadoop yang terdapat dalam modul dapat dijalankan melalui terminal Linux.

## 3.2 Langkah 2 — Memperbarui Paket Ubuntu
Buka terminal Ubuntu, kemudian jalankan perintah:

```bash
sudo apt update
```

Lanjutkan dengan memperbarui paket yang tersedia:

```bash
sudo apt upgrade -y
```

<img src="images/02.png" width="700">

Penjelasan: perintah `apt update` digunakan untuk memperbarui daftar paket dari repository Ubuntu, sedangkan `apt upgrade` digunakan untuk memperbarui paket yang telah terpasang pada sistem.

## 3.3 Langkah 3 — Menyiapkan Java Development Kit
Periksa apakah Java sudah tersedia:

```bash
java -version
```

Periksa compiler Java:

```bash
javac -version
```

<img src="images/03.png" width="700">

Penjelasan: Apache Hadoop membutuhkan Java untuk menjalankan layanan dan komponennya. Pada praktikum ini digunakan JDK 17 sesuai persyaratan server yang tercantum dalam Modul 6.

## 3.4 Langkah 4 — Menginstal PDSH dan SSH
Instal PDSH serta perangkat SSH menggunakan perintah:

```bash
sudo apt install pdsh openssh-client openssh-server -y
```

Periksa instalasi PDSH:

```bash
pdsh -V
```

Periksa instalasi SSH:

```bash
ssh -V
```

Jalankan layanan SSH:

```bash
sudo systemctl enable --now ssh
```

Periksa status layanan:

```bash
sudo systemctl status ssh
```

<img src="images/04.a.png" width="700">
<img src="images/04.b.png" width="700">

Penjelasan: PDSH digunakan untuk menjalankan perintah pada beberapa node, sedangkan SSH digunakan sebagai metode komunikasi antar-node. Keduanya dipersiapkan sebelum melakukan konfigurasi dan menjalankan Hadoop.

# Bab 4. Praktikum A — Instalasi Apache Hadoop

## 4.1 Langkah 1 — Mengunduh Apache Hadoop
Unduh Apache Hadoop versi 3.5.0 melalui halaman resmi Apache Hadoop:

https://hadoop.apache.org/releases.html

<img src="images/05.a.png" width="700">

Pilih distribusi Hadoop versi 3.5.0 dan unduh file arsip dengan format `.tar.gz`.
file dapat diakses dari Ubuntu melalui direktori `/mnt/c/`.
file berada di folder Downloads Windows:

```bash
cd /mnt/c/Users/User/Downloads
```

Penjelasan: Apache Hadoop diunduh dari halaman resmi agar distribusi yang digunakan sesuai dengan versi yang diminta dalam modul, yaitu Hadoop 3.5.0.

## 4.2 Langkah 2 — Mengekstrak Apache Hadoop

Buat direktori untuk menyimpan instalasi Hadoop:

```bash
mkdir -p ~/software/storage
```

Masuk ke direktori tersebut:

```bash
cd ~/software/storage
```

Ekstrak file Hadoop yang telah diunduh:

```bash
tar -xvf /mnt/c/Users/User/Downloads/hadoop-3.5.0.tar.gz
```

Sesuaikan lokasi file dengan tempat penyimpanan sebenarnya.

Setelah proses ekstraksi selesai, buat symbolic link:

```bash
ln -s hadoop-3.5.0 hadoop
```

Periksa hasilnya:

```bash
ls -l
```

<img src="images/06.png" width="700">

Penjelasan: proses ekstraksi digunakan untuk membuka file distribusi Apache Hadoop. Symbolic link bernama `hadoop` dibuat agar direktori instalasi lebih mudah dipanggil tanpa harus selalu menggunakan nama direktori versi lengkap.

## 4.3 Langkah 3 — Mengatur Environment Variable Hadoop

Buat direktori konfigurasi environment:

```bash
mkdir -p ~/env/bash/storage
```

Buat file konfigurasi:

```bash
nano ~/env/bash/storage/hadoop.sh
```

Isi file dengan konfigurasi berikut:

```bash
export HADOOP_HOME=$HOME/software/storage/hadoop
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
```

Simpan file tersebut, kemudian aktifkan konfigurasi:

```bash
source ~/env/bash/storage/hadoop.sh
```

Periksa variabel Hadoop:

```bash
echo $HADOOP_HOME
```

Periksa versi Hadoop:

```bash
hadoop version
```

<img src="images/07.a.png" width="700">
<img src="images/07.b.png" width="700">

Penjelasan: environment variable digunakan untuk menentukan lokasi instalasi Hadoop dan menambahkan direktori executable Hadoop ke dalam `PATH`. Dengan konfigurasi tersebut, perintah Hadoop dapat dijalankan dari terminal tanpa harus masuk ke direktori instalasinya terlebih dahulu.

## 4.4 Langkah 4 — Mengatur PDSH Menggunakan SSH
Atur jenis komunikasi PDSH menggunakan SSH:

```bash
export PDSH_RCMD_TYPE=ssh
```

Agar konfigurasi tetap tersedia ketika terminal dibuka kembali, tambahkan ke file `.bashrc`:

```bash
echo 'export PDSH_RCMD_TYPE=ssh' >> ~/.bashrc
```

Aktifkan kembali konfigurasi:

```bash
source ~/.bashrc
```

Periksa nilai variabel:

```bash
echo $PDSH_RCMD_TYPE
```

<img src="images/08.png" width="700">

Penjelasan: variabel `PDSH_RCMD_TYPE` digunakan untuk menentukan metode komunikasi yang digunakan PDSH. Pada praktikum ini, metode yang dipilih adalah SSH sesuai petunjuk modul.

## 4.5 Langkah 5 — Mengatur SSH Tanpa Password
Buat SSH key menggunakan perintah:

```bash
ssh-keygen -t rsa -P '' -f ~/.ssh/id_rsa
```

Tambahkan public key ke dalam file `authorized_keys`:

```bash
cat ~/.ssh/id_rsa.pub >> ~/.ssh/authorized_keys
```

Atur izin file:

```bash
chmod 0600 ~/.ssh/authorized_keys
```

Uji koneksi SSH ke localhost:

```bash
ssh localhost
```

Jika muncul konfirmasi fingerprint pada koneksi pertama, ketik:

```text
yes
```

Setelah berhasil masuk ke sesi SSH, keluar menggunakan:

```bash
exit
```

<img src="images/09.png" width="700">

Penjelasan: SSH key digunakan untuk melakukan autentikasi tanpa harus memasukkan password setiap kali melakukan koneksi. Public key ditambahkan ke `authorized_keys` agar koneksi SSH ke localhost dapat dilakukan menggunakan key yang telah dibuat.

# Bab 5. Praktikum B — Konfigurasi Apache Hadoop

## 5.1 Langkah 1 — Mengatur hdfs-site.xml
Buka file konfigurasi HDFS:

```bash
nano $HADOOP_HOME/etc/hadoop/hdfs-site.xml
```

Sesuaikan isi file menjadi:

```xml
<configuration>
    <property>
        <name>dfs.replication</name>
        <value>1</value>
    </property>
</configuration>
```

Simpan perubahan konfigurasi.

<img src="images/10.png" width="700">

Penjelasan: file `hdfs-site.xml` digunakan untuk mengatur konfigurasi HDFS. Properti `dfs.replication` menentukan jumlah salinan blok data yang disimpan. Pada praktikum ini digunakan nilai 1 sesuai dengan petunjuk modul.

## 5.2 Langkah 2 — Mengatur core-site.xml
Buka file konfigurasi:

```bash
nano $HADOOP_HOME/etc/hadoop/core-site.xml
```

Isi konfigurasi:

```xml
<configuration>
    <property>
        <name>fs.defaultFS</name>
        <value>hdfs://localhost:9000</value>
    </property>
    <property>
        <name>hadoop.proxyuser.whoami.groups</name>
        <value>*</value>
    </property>
    <property>
        <name>hadoop.proxyuser.whoami.hosts</name>
        <value>*</value>
    </property>
</configuration>
```

<img src="images/11.png" width="700">

Penjelasan: file `core-site.xml` digunakan untuk mengatur konfigurasi dasar Hadoop. Properti `fs.defaultFS` menentukan alamat sistem file utama yang digunakan, yaitu `hdfs://localhost:9000`. Dua properti berikutnya mengatur konfigurasi proxy user sesuai contoh yang diberikan dalam modul.

## 5.3 Langkah 3 — Mengatur mapred-site.xml

Buka file konfigurasi:

```bash
nano $HADOOP_HOME/etc/hadoop/mapred-site.xml
```

Sesuaikan isinya menjadi:

```xml
<configuration>
    <property>
        <name>mapreduce.framework.name</name>
        <value>yarn</value>
    </property>
    <property>
        <name>mapreduce.application.classpath</name>
        <value>$HADOOP_CLASSPATH:$HADOOP_HOME/share/hadoop/mapreduce/*:$HADOOP_MAPRED_HOME/share/hadoop/mapreduce/lib/*</value>
    </property>
</configuration>
```

Simpan perubahan konfigurasi.

<img src="images/12.png" width="700">

Penjelasan: file `mapred-site.xml` digunakan untuk mengatur konfigurasi MapReduce. Properti `mapreduce.framework.name` menentukan YARN sebagai framework yang digunakan, sedangkan properti `mapreduce.application.classpath` mengatur lokasi classpath yang dibutuhkan MapReduce.

## 5.4 Langkah 4 — Mengatur yarn-site.xml
Buka file konfigurasi:

```bash
nano $HADOOP_HOME/etc/hadoop/yarn-site.xml
```

Sesuaikan isinya menjadi:

<img src="images/13.png" width="700">

Penjelasan: file `yarn-site.xml` digunakan untuk mengatur konfigurasi YARN. Pengaturan di dalamnya meliputi layanan tambahan NodeManager, environment variable yang diizinkan, serta alokasi sumber daya memori yang digunakan dalam lingkungan Hadoop.

# Bab 6. Praktikum C — Menjalankan HDFS

## 6.1 Langkah 1 — Mengatur JAVA_HOME

Periksa lokasi Java yang digunakan:

```bash
readlink -f $(which java)
```

Periksa direktori instalasi JDK:

```bash
ls /usr/lib/jvm/
```

Buka file konfigurasi Hadoop:

```bash
nano $HADOOP_HOME/etc/hadoop/hadoop-env.sh
```

Tambahkan atau sesuaikan konfigurasi `JAVA_HOME` dengan lokasi JDK 17 pada komputer.

Contoh konfigurasi:

```bash
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
```

Pastikan lokasi tersebut sesuai dengan hasil pemeriksaan direktori Java.

<img src="images/14.png" width="700">

Penjelasan: variabel `JAVA_HOME` digunakan untuk menunjukkan lokasi instalasi Java yang akan digunakan Hadoop. Konfigurasi ini diperlukan agar layanan Hadoop dapat menemukan Java ketika dijalankan.

## 6.2 Langkah 2 — Melakukan Format NameNode
Pastikan konfigurasi environment Hadoop sudah aktif:

```bash
source ~/env/bash/storage/hadoop.sh
```

Lakukan format NameNode menggunakan perintah:

```bash
hdfs namenode -format
```

Tunggu hingga proses format selesai dan periksa pesan hasil yang ditampilkan terminal.

<img src="images/15.a.png" width="700">
<img src="images/15.b.png" width="700">

Penjelasan: format NameNode merupakan proses inisialisasi metadata pada HDFS sebelum layanan dijalankan. Berdasarkan petunjuk modul, proses ini hanya dilakukan satu kali. Melakukan format ulang dapat menghapus metadata yang diperlukan untuk mengakses data yang sebelumnya tersimpan di HDFS.

## 6.3 Langkah 3 — Menjalankan Daemon HD
Setelah proses format NameNode selesai, jalankan layanan HDFS:

```bash
start-dfs.sh
```

Periksa proses Java yang sedang berjalan:

```bash
jps
```

Perhatikan apakah proses NameNode dan DataNode muncul pada daftar proses.

<img src="images/16.png" width="700">

Penjelasan: perintah `start-dfs.sh` digunakan untuk menjalankan daemon HDFS. Layanan utama yang diperiksa pada tahap ini adalah NameNode dan DataNode. Perintah `jps` digunakan untuk menampilkan proses Java yang sedang berjalan.

## 6.4 Langkah 4 — Memantau HDFS Melalui Web

Buka browser pada Windows, kemudian akses alamat:

```text
http://localhost:9870
```

Periksa halaman web NameNode yang ditampilkan.

Amati informasi mengenai status NameNode, kapasitas penyimpanan, dan DataNode yang terhubung.

<img src="images/17.png" width="700">

Penjelasan: antarmuka web NameNode digunakan untuk memantau kondisi HDFS. Melalui halaman ini, pengguna dapat melihat informasi mengenai layanan NameNode dan kondisi penyimpanan yang dikelola oleh Hadoop.

# Bab 7. Praktikum D — Mengelola File pada HDFS

## 7.1 Langkah 1 — Membuat Direktori datasets pada HDFS
Sesuai tugas pada halaman 13 Modul 6, buat direktori `datasets` pada HDFS.

Periksa username Linux terlebih dahulu:

```bash
whoami
```

Buat direktori menggunakan perintah:

```bash
hdfs dfs -mkdir -p /user/whoami/datasets
```

Periksa direktori yang telah dibuat:

```bash
hdfs dfs -ls /user/whoami
```

<img src="images/18.png" width="700">git status

Penjelasan: perintah `hdfs dfs -mkdir -p` digunakan untuk membuat direktori pada HDFS. Direktori `datasets` dibuat sebagai lokasi penyimpanan file CSV yang akan digunakan pada tugas praktikum.

## 7.2 Langkah 2 — Mencari Tiga File CSV dari Internet
Cari dan unduh tiga file dengan format `.csv` dari internet.
Simpan ketiga file tersebut pada satu direktori lokal di Ubuntu. Contoh direktori yang digunakan:

```bash
mkdir -p ~/datasets
```

Jika file CSV diunduh melalui browser Windows, salin file tersebut ke direktori `~/datasets` pada Ubuntu.

Periksa file yang sudah tersedia:

```bash
ls -lh ~/datasets
```

Pastikan terdapat tiga file CSV sebelum melanjutkan ke proses penyalinan.

<img src="images/19.png" width="700">

Penjelasan: tahap ini dilakukan untuk menyiapkan tiga file CSV yang akan disimpan ke dalam HDFS. File dapat diperoleh dari sumber data di internet, kemudian disimpan terlebih dahulu pada sistem lokal sebelum dipindahkan ke penyimpanan Hadoop.

## 7.3 Langkah 3 — Menyalin File CSV ke HDFS
Setelah ketiga file CSV tersedia pada direktori lokal, salin seluruh file ke direktori HDFS menggunakan perintah:

```bash
hdfs dfs -put ~/datasets/*.csv /user/whoami/datasets/
```

Ganti `NAMA_USER` dengan username Linux yang digunakan.

<img src="images/20.png" width="700">

Penjelasan: perintah `hdfs dfs -put` digunakan untuk menyalin file dari sistem lokal ke HDFS. Tanda `*.csv` digunakan agar seluruh file dengan ekstensi CSV pada direktori sumber ikut disalin ke direktori tujuan.

## 7.4 Langkah 4 — Memeriksa File CSV pada HDFS
Setelah proses penyalinan selesai, periksa isi direktori HDFS:

```bash
hdfs dfs -ls /user/whoami/datasets
```

Periksa penggunaan ruang penyimpanan:

```bash
hdfs dfs -du -h /user/whoami/datasets
```

Pastikan ketiga file CSV sudah muncul pada hasil perintah.

<img src="images/21.png" width="700">

Penjelasan: perintah `hdfs dfs -ls` digunakan untuk menampilkan daftar file yang tersimpan pada direktori HDFS. Sementara itu, perintah `hdfs dfs -du -h` digunakan untuk melihat ukuran file pada direktori tersebut. Hasil pemeriksaan digunakan untuk memastikan bahwa ketiga file CSV sudah berhasil disalin ke HDFS.

# Bab 8. Menghentikan Layanan HDFS

## 8.1 Langkah 1 — Menghentikan Daemon HDFS
Setelah seluruh praktikum selesai, hentikan layanan HDFS menggunakan perintah:

```bash
stop-dfs.sh
```

Periksa kembali proses Java:

```bash
jps
```

<img src="images/22.png" width="700">

Penjelasan: perintah `stop-dfs.sh` digunakan untuk menghentikan daemon HDFS yang sebelumnya dijalankan. Penghentian layanan dilakukan setelah seluruh proses praktikum selesai agar layanan tidak terus berjalan ketika sudah tidak digunakan.

# Bab 9. Kesimpulan
Praktikum Modul 6 membahas Distributed File System menggunakan Apache Hadoop, khususnya HDFS sebagai sistem penyimpanan terdistribusi. Kegiatan praktikum meliputi instalasi Hadoop, pengaturan environment variable, konfigurasi file XML, serta pengaturan Java dan SSH.
Selanjutnya, dilakukan proses format NameNode, menjalankan layanan HDFS, dan memantau kondisi sistem melalui antarmuka web. Pada bagian tugas, dilakukan pembuatan direktori `datasets` serta penyalinan tiga file CSV dari sistem lokal ke HDFS. Melalui praktikum ini, mahasiswa dapat memahami proses konfigurasi dan penggunaan HDFS untuk mengelola file pada lingkungan penyimpanan terdistribusi.