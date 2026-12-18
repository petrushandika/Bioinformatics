# Database & SQL untuk Data Biologis

<!-- LESSON-NAV:START -->
[Beranda](../../README.md) · [Kurikulum](../../README.md#bagian-4)

<details>
<summary>Peta materi</summary>

- [Tujuan Pembelajaran](#materi-1)
- [Konsep Utama](#materi-2)
- [Tabel dan Diagram](#materi-3)
- [Contoh Konkret](#materi-4)
- [Hubungan dengan Bioinformatika](#materi-5)
- [Ringkasan](#materi-6)
- [Pertanyaan Latihan](#materi-7)
- [Bacaan Lanjutan](#materi-8)

</details>
<!-- LESSON-NAV:END -->

> **Inti materi:** Database dan SQL membantu menyimpan, menghubungkan, serta menelusuri data biologis secara konsisten sehingga analisis dapat diulang dan diperiksa.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menjelaskan perbedaan database, sistem manajemen database, tabel, dan SQL.
- Merancang skema relasional sederhana untuk data biologis menggunakan kunci primer dan kunci asing.
- Menulis kueri untuk menyaring, menggabungkan, dan merangkum data biologis.
- Mengenali masalah kualitas data, nilai hilang, duplikasi, dan provenance.
- Menggunakan hasil kueri secara tepat sebagai masukan analisis bioinformatika.

<a id="materi-2"></a>

## Konsep Utama

### 1. Mengapa data biologis membutuhkan database?

Sebuah proyek bioinformatika dapat menghasilkan metadata sampel, sekuens, anotasi gen, hasil kuantifikasi ekspresi, dan keluaran analisis. Jika semuanya disimpan dalam berkas terpisah tanpa aturan penghubung, identitas sampel mudah tertukar dan anotasi dapat terduplikasi.

Database adalah kumpulan data yang diorganisasi agar dapat diakses dan dikelola. **Database management system** atau DBMS adalah perangkat lunak pengelolanya, misalnya SQLite, PostgreSQL, dan MySQL.

Database tidak selalu menggantikan berkas biologis. Berkas FASTQ, BAM, atau matriks besar sering tetap disimpan dalam format khusus, sedangkan database menyimpan metadata, lokasi berkas, checksum, dan hubungan antarobjek.

### 2. Model relasional: tabel dan hubungan

Dalam database relasional, data disusun menjadi tabel. Setiap baris merepresentasikan satu entitas atau pengamatan, sedangkan kolom merepresentasikan atribut dengan tipe data tertentu.

Untuk eksperimen ekspresi gen, kita dapat memisahkan:

- `genes`: identitas dan anotasi gen.
- `samples`: identitas serta kondisi sampel.
- `expression`: nilai ekspresi suatu gen pada suatu sampel.

**Primary key** atau kunci primer mengidentifikasi setiap baris secara unik. **Foreign key** atau kunci asing menghubungkan baris dengan entitas pada tabel lain.

Pada tabel `expression`, pasangan `(sample_id, gene_id)` dapat menjadi kunci primer gabungan. Pilihan ini mengasumsikan bahwa setiap pasangan sampel–gen hanya memiliki satu nilai dalam dataset tersebut; jika ada beberapa metode kuantifikasi atau versi analisis, skemanya perlu diperluas.

### 3. Normalisasi skema dan integritas data

Normalisasi skema mengurangi pengulangan informasi dan mencegah inkonsistensi saat data diperbarui. Contohnya, kondisi perlakuan disimpan sekali pada tabel `samples`, bukan diulang pada setiap pengukuran ekspresi.

Istilah ini berbeda dari **normalisasi ekspresi**, yang menyesuaikan ukuran kuantifikasi terhadap faktor teknis tertentu. Normalisasi skema mengatur struktur penyimpanan, bukan mengubah nilai biologis.

Integritas dapat dijaga melalui beberapa batasan:

- `PRIMARY KEY`: mencegah identitas ganda.
- `FOREIGN KEY`: memastikan objek yang dirujuk tersedia.
- `NOT NULL`: mewajibkan suatu nilai diisi.
- `CHECK`: membatasi nilai, misalnya ekspresi tidak negatif.
- `UNIQUE`: mencegah duplikasi pada atribut yang harus unik.

Batasan tersebut tidak menjamin kebenaran biologis. Sampel yang salah label tetap dapat lolos jika labelnya memenuhi aturan database.

### 4. SQL sebagai bahasa untuk bertanya kepada data

**Structured Query Language** atau SQL digunakan untuk mendefinisikan struktur, memasukkan data, dan mengajukan pertanyaan. SQL bersifat deklaratif: pengguna menyatakan hasil yang dibutuhkan, sedangkan DBMS menentukan strategi eksekusinya.

Operasi yang paling sering digunakan meliputi:

| Komponen SQL | Fungsi | Contoh biologis |
|---|---|---|
| `SELECT` | Memilih kolom atau ekspresi | Mengambil ID gen dan TPM |
| `WHERE` | Menyaring baris | Memilih sampel perlakuan |
| `JOIN` | Menghubungkan tabel | Mengaitkan ekspresi dengan kondisi |
| `GROUP BY` | Membentuk kelompok | Mengelompokkan menurut gen |
| `AVG`, `COUNT`, `SUM` | Merangkum nilai | Menghitung rerata per kondisi |
| `HAVING` | Menyaring kelompok | Memilih kelompok dengan cukup pengamatan |
| `ORDER BY` | Mengurutkan hasil | Mengurutkan berdasarkan rasio ekspresi |

`WHERE` menyaring baris sebelum agregasi, sedangkan `HAVING` menyaring kelompok setelah agregasi. Perbedaan ini penting agar jumlah pengamatan dan rerata dihitung dari data yang benar.

### 5. JOIN, nilai hilang, dan penggandaan baris

`INNER JOIN` mempertahankan pasangan baris yang cocok pada kedua tabel. `LEFT JOIN` mempertahankan seluruh baris tabel kiri, termasuk yang tidak memiliki pasangan di tabel kanan.

Nilai `NULL` menunjukkan nilai yang tidak tersedia atau tidak diketahui; nilainya bukan nol. Gunakan `IS NULL`, bukan `= NULL`, untuk mengujinya.

Fungsi seperti `AVG(kolom)` mengabaikan `NULL`, sedangkan `COUNT(*)` menghitung seluruh baris. Karena itu, rerata sebaiknya diperiksa bersama jumlah nilai yang benar-benar terukur.

**Miskonsepsi umum:** `JOIN` hanya menambahkan kolom sehingga jumlah baris pasti tetap.

**Koreksi:** jumlah baris bergantung pada hubungan antartabel. Jika satu gen memiliki beberapa anotasi, penggabungan ekspresi dengan anotasi dapat menggandakan pengukuran dan membiaskan agregasi; periksa keunikan kunci dan hubungan satu-ke-banyak sebelum menghitung ringkasan.

### 6. Transaksi, indeks, dan reproduksibilitas

Transaksi memperlakukan sekumpulan perubahan sebagai satu unit. Jika impor gagal, `ROLLBACK` dapat membatalkan perubahan yang belum disahkan, sedangkan `COMMIT` mengesahkannya.

Indeks membantu pencarian pada kolom tertentu, terutama kolom yang sering dipakai untuk penyaringan atau penggabungan. Namun, indeks membutuhkan ruang dan menambah pekerjaan saat penulisan data, sehingga tidak perlu dibuat untuk semua kolom.

Untuk reproduksibilitas, simpan asal data, tanggal pengambilan, versi anotasi, versi perangkat lunak, dan parameter pemrosesan. Kueri yang sama dapat memberi hasil berbeda ketika isi database atau anotasinya berubah.

<a id="materi-3"></a>

## Tabel dan Diagram

Berikut rancangan minimal untuk data ekspresi gen:

| Tabel | Satu baris merepresentasikan | Kunci primer | Hubungan penting |
|---|---|---|---|
| `genes` | Satu gen | `gene_id` | Dirujuk oleh `expression` |
| `samples` | Satu sampel | `sample_id` | Dirujuk oleh `expression` |
| `expression` | Satu pengukuran gen–sampel | `sample_id`, `gene_id` | Merujuk kedua tabel lainnya |

```mermaid
flowchart TD
    M["Metadata sampel"] --> S["samples"]
    A["Anotasi gen"] --> G["genes"]
    Q["Hasil kuantifikasi"] --> E["expression"]
    S --> J["JOIN berdasarkan ID"]
    G --> J
    E --> J
    J --> R["Ringkasan per kondisi"]
    R --> V["Visualisasi dan analisis"]
```

**Cara membaca diagram:** alur bergerak dari atas ke bawah, dari sumber data menuju tabel, penggabungan, dan analisis. Simpul berbentuk kotak mewakili sumber, penyimpanan, atau proses; panah menunjukkan aliran penggunaan data, bukan hubungan sebab-akibat biologis. Diagram menyederhanakan pekerjaan nyata karena belum menampilkan kontrol kualitas, versi analisis, dan penanganan kegagalan impor.

<a id="materi-4"></a>

## Contoh Konkret

### Input: ekspresi gen pada dua kondisi

Kita menggunakan data sintetis tiga gen dan empat sampel: dua kontrol serta dua perlakuan. ID gen berikut sengaja dibuat untuk latihan dan tidak merujuk gen nyata.

Nilai TPM dianggap berasal dari proses kuantifikasi sebelumnya. Tabel hanya memuat sebagian gen dari dataset hipotetis, sehingga jumlah TPM dalam tabel ini tidak harus mencapai satu juta per sampel.

| Gen | C1: kontrol | C2: kontrol | T1: perlakuan | T2: perlakuan |
|---|---:|---:|---:|---:|
| G001 | 8 | 12 | 36 | 44 |
| G002 | 90 | 110 | 95 | 105 |
| G003 | 0 | 0 | 1 | 3 |

TPM memperhitungkan panjang fitur dan skala total kelimpahan dalam suatu sampel. Walaupun berguna untuk eksplorasi, TPM bukan pengganti otomatis bagi data hitungan dan model statistik yang dibutuhkan dalam analisis ekspresi diferensial.

### Langkah 1: membuat database dan tabel

Jalankan SQLite melalui terminal Linux:

```bash
sqlite3 ekspresi.db
```

Kemudian jalankan SQL berikut:

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE genes (
    gene_id TEXT PRIMARY KEY,
    description TEXT NOT NULL
);

CREATE TABLE samples (
    sample_id TEXT PRIMARY KEY,
    condition TEXT NOT NULL
        CHECK (condition IN ('kontrol', 'perlakuan'))
);

CREATE TABLE expression (
    sample_id TEXT NOT NULL,
    gene_id TEXT NOT NULL,
    tpm REAL NOT NULL CHECK (tpm >= 0),
    PRIMARY KEY (sample_id, gene_id),
    FOREIGN KEY (sample_id) REFERENCES samples(sample_id),
    FOREIGN KEY (gene_id) REFERENCES genes(gene_id)
);
```

Pada SQLite, penegakan foreign key perlu diaktifkan pada koneksi yang digunakan. Struktur ini mencegah dua nilai untuk pasangan gen–sampel yang sama dan menolak nilai TPM negatif.

### Langkah 2: memasukkan data

```sql
BEGIN TRANSACTION;

INSERT INTO genes VALUES
('G001', 'Gen sintetis 1'),
('G002', 'Gen sintetis 2'),
('G003', 'Gen sintetis 3');

INSERT INTO samples VALUES
('C1', 'kontrol'),
('C2', 'kontrol'),
('T1', 'perlakuan'),
('T2', 'perlakuan');

INSERT INTO expression VALUES
('C1', 'G001', 8),
('C2', 'G001', 12),
('T1', 'G001', 36),
('T2', 'G001', 44),
('C1', 'G002', 90),
('C2', 'G002', 110),
('T1', 'G002', 95),
('T2', 'G002', 105),
('C1', 'G003', 0),
('C2', 'G003', 0),
('T1', 'G003', 1),
('T2', 'G003', 3);

COMMIT;
```

Dalam pipeline nyata, validasi keberhasilan seluruh operasi sebelum melakukan `COMMIT`. Jika suatu tahap gagal, lakukan `ROLLBACK` agar dataset tidak tersimpan dalam keadaan parsial.

### Langkah 3: memeriksa kelengkapan data

```sql
SELECT
    s.sample_id,
    s.condition,
    COUNT(e.gene_id) AS jumlah_gen
FROM samples AS s
LEFT JOIN expression AS e
    ON s.sample_id = e.sample_id
GROUP BY s.sample_id, s.condition
ORDER BY s.sample_id;
```

Hasil yang diharapkan adalah tiga gen untuk setiap sampel. Penggunaan `LEFT JOIN` membuat sampel tanpa pengukuran tetap terlihat, dengan jumlah gen nol.

Dalam dataset nyata, jumlah gen yang sama belum membuktikan bahwa semua sampel memuat himpunan ID gen yang sama. Pemeriksaan identitas gen dan duplikasi tetap diperlukan.

### Langkah 4: menghitung rerata dan rasio eksploratif

Untuk menghindari pembagian dengan nol, kita menambahkan pseudocount sebesar 1 TPM:

$$
R_g =
\frac{\overline{\mathrm{TPM}}_{g,\mathrm{perlakuan}}+1}
{\overline{\mathrm{TPM}}_{g,\mathrm{kontrol}}+1}
$$

Pseudocount tersebut hanya pilihan ilustratif. Nilainya memengaruhi rasio, terutama untuk gen berekspresi rendah.

```sql
WITH ringkasan AS (
    SELECT
        e.gene_id,
        AVG(CASE
            WHEN s.condition = 'kontrol' THEN e.tpm
        END) AS mean_kontrol,
        AVG(CASE
            WHEN s.condition = 'perlakuan' THEN e.tpm
        END) AS mean_perlakuan
    FROM expression AS e
    JOIN samples AS s
        ON e.sample_id = s.sample_id
    GROUP BY e.gene_id
)
SELECT
    gene_id,
    mean_kontrol,
    mean_perlakuan,
    ROUND(
        (mean_perlakuan + 1.0) / (mean_kontrol + 1.0),
        3
    ) AS rasio_pseudocount
FROM ringkasan
ORDER BY rasio_pseudocount DESC;
```

Bagian `WITH` mendefinisikan **common table expression** atau CTE, yaitu hasil antara bernama yang berlaku dalam kueri tersebut. `CASE` memilih nilai dari kondisi tertentu, sementara nilai lainnya menjadi `NULL` dan tidak masuk perhitungan `AVG`.

### Hasil dan interpretasi biologis

| gene_id | mean_kontrol | mean_perlakuan | rasio_pseudocount |
|---|---:|---:|---:|
| G001 | 10,0 | 40,0 | 3,727 |
| G003 | 0,0 | 2,0 | 3,000 |
| G002 | 100,0 | 100,0 | 1,000 |

G001 menunjukkan kenaikan rerata TPM pada perlakuan, sedangkan rerata G002 sama pada kedua kondisi. G003 tidak terdeteksi pada kontrol tetapi memiliki nilai rendah pada perlakuan, sehingga rasionya sangat dipengaruhi pseudocount.

Hasil ini adalah ringkasan eksploratif, **bukan bukti ekspresi diferensial yang signifikan**. Kesimpulan biologis memerlukan pemeriksaan kualitas, variasi antarulangan, desain eksperimen, dan analisis statistik yang sesuai; identitas serta fungsi gen juga harus diverifikasi sebelum menyusun hipotesis mekanistik.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Menghubungkan hasil sekuens dan anotasi

Setelah multiple sequence alignment atau analisis filogenetik, database dapat menghubungkan sekuens dengan organisme, accession, metode alignment, dan hasil pohon. Nama tampilan saja biasanya tidak cukup untuk menjaga hubungan tersebut.

Gunakan identifier stabil beserta namespace dan versi jika tersedia. Simbol gen dapat berubah atau ambigu, dan pengenal dari NCBI, Ensembl, serta UniProt tidak selalu memiliki hubungan satu-ke-satu.

### Menyiapkan data untuk machine learning

SQL membantu memilih kohort, menggabungkan label dengan fitur, dan memeriksa distribusi kelas sebelum data dimuat ke scikit-learn. Misalnya, metadata dapat digunakan untuk memastikan sampel dari pasien yang sama tidak tersebar sembarangan antara data latih dan data uji.

Database tidak otomatis mencegah **data leakage**. Pemisahan kelompok biologis harus dirancang secara eksplisit, dan transformasi yang belajar dari data harus dipasang hanya pada data latih.

### Mengintegrasikan SQL dengan Python

Hasil kueri dapat dimuat langsung sebagai DataFrame:

```python
import sqlite3
import pandas as pd

query = """
SELECT e.sample_id, e.gene_id, e.tpm
FROM expression AS e
JOIN samples AS s ON e.sample_id = s.sample_id
WHERE s.condition = ?
"""

with sqlite3.connect("ekspresi.db") as conn:
    df = pd.read_sql_query(
        query,
        conn,
        params=("perlakuan",)
    )

print(df.head())
```

Parameter `?` memisahkan nilai masukan dari sintaks SQL dan membantu mencegah SQL injection. Hindari menyusun kueri dengan menyisipkan masukan pengguna langsung melalui penggabungan string.

### Memilih penyimpanan yang sesuai

SQLite praktis untuk pembelajaran dan proyek lokal berbasis berkas. PostgreSQL lebih sesuai ketika dibutuhkan layanan database terpusat, akses banyak pengguna, serta pengaturan hak akses yang lebih kompleks.

Data genomik berskala besar mungkin memerlukan kombinasi database relasional, berkas terindeks, dan format matriks khusus. Untuk data manusia, rancangan juga harus mempertimbangkan privasi, pembatasan akses, dan kebijakan penggunaan data.

<a id="materi-6"></a>

## Ringkasan

- Database relasional memisahkan entitas dan menghubungkannya melalui kunci yang jelas.
- SQL mendukung penyaringan, penggabungan, dan agregasi data biologis secara terstruktur.
- Validasi mencakup tipe data, keunikan, kelengkapan, serta hubungan antartabel.
- `NULL`, nol, dan ketiadaan baris memiliki makna berbeda.
- Ringkasan SQL membantu eksplorasi, tetapi tidak menggantikan model statistik atau validasi biologis.
- Provenance, versi anotasi, dan desain eksperimen diperlukan agar hasil dapat ditafsirkan dan direproduksi.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Mengapa kondisi sampel lebih baik disimpan pada tabel `samples` daripada diulang pada setiap baris `expression`? Jelaskan satu risiko jika nilainya diperbarui secara tidak konsisten.
2. Tulis kueri untuk menampilkan `gene_id`, `sample_id`, dan `tpm` pada sampel perlakuan dengan TPM lebih besar dari 20.
3. Bagaimana hasil pemeriksaan kelengkapan berubah jika `LEFT JOIN` diganti dengan `INNER JOIN` dan ada sampel tanpa data ekspresi?
4. Sebuah gen memiliki empat anotasi fungsi. Apa risiko menggabungkan anotasi tersebut dengan ekspresi sebelum menghitung rerata per kondisi?
5. Mengapa rasio G003 tidak cukup untuk menyatakan bahwa gen tersebut merespons perlakuan secara signifikan? Sebutkan data atau analisis tambahan yang diperlukan.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi resmi SQLite:** sintaks SQL, foreign key, transaksi, dan antarmuka command line.
- **Dokumentasi resmi PostgreSQL:** tutorial SQL, constraint, indeks, dan pengelolaan akses.
- **Dokumentasi pandas:** penggunaan `read_sql_query` untuk integrasi SQL dan Python.
- **NCBI:** pengenal rekaman, metadata biologis, serta hubungan antarsumber data.
- **Ensembl dan UniProt:** anotasi gen atau protein, pemetaan identifier, dan versi rilis.
- **Database System Concepts**, karya Silberschatz, Korth, dan Sudarshan: dasar model relasional, rancangan skema, dan transaksi.
