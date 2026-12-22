# Statistik dengan R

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
- [Contoh Kode](#materi-9)

</details>
<!-- LESSON-NAV:END -->

> **Inti materi:** Statistik dengan R membantu mengubah data biologis menjadi kesimpulan yang dapat diperiksa melalui pengolahan data, estimasi efek, pengukuran ketidakpastian, dan analisis yang dapat direproduksi.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Mengimpor, memeriksa, dan merapikan data biologis menggunakan struktur data dasar R.
- Menghitung statistik deskriptif serta mengenali variasi, pencilan, dan data hilang.
- Memilih analisis statistik berdasarkan pertanyaan penelitian, desain eksperimen, dan jenis variabel.
- Menafsirkan ukuran efek, interval kepercayaan, dan p-value secara bersama-sama.
- Menulis skrip analisis sederhana yang dapat dijalankan ulang dan diaudit.

<a id="materi-2"></a>

## Konsep Utama

### 1. R sebagai lingkungan analisis statistik

R adalah bahasa pemrograman sekaligus lingkungan komputasi untuk analisis statistik. Dalam bioinformatika, R banyak digunakan untuk eksplorasi data, pemodelan, dan analisis omik melalui ekosistem paket seperti Bioconductor.

Berbeda dari pekerjaan manual pada spreadsheet, skrip R menyimpan urutan transformasi dan keputusan analisis. Hal ini membantu peneliti menelusuri bagaimana tabel mentah menghasilkan kesimpulan tertentu.

R membedakan huruf besar dan kecil. Objek `ekspresi` berbeda dari `Ekspresi`, sehingga penamaan yang konsisten penting untuk mengurangi kesalahan.

```r
# Komentar diawali tanda pagar
ekspresi <- c(8, 9, 10, 10, 11, 12)

mean(ekspresi)
sd(ekspresi)
length(ekspresi)
```

Operator `<-` memberikan nilai kepada objek. Fungsi `c()` menggabungkan elemen menjadi vektor, sedangkan `mean()`, `sd()`, dan `length()` menghitung rata-rata, simpangan baku sampel, dan jumlah elemen.

### 2. Struktur data dan jenis variabel

Struktur yang sering digunakan adalah **vektor**, **matriks**, **data frame**, dan **list**. Matriks menyimpan elemen dengan tipe dasar yang sama, sedangkan data frame dapat menyimpan kolom numerik, teks, dan kategorik sekaligus.

Pada tabel metadata sampel, satu baris biasanya mewakili satu sampel dan satu kolom mewakili satu variabel. Namun, matriks ekspresi gen sering menggunakan gen sebagai baris dan sampel sebagai kolom; orientasi harus diperiksa, bukan diasumsikan.

```r
metadata <- data.frame(
  sampel = c("S1", "S2", "S3", "S4"),
  kelompok = factor(
    c("kontrol", "kontrol", "perlakuan", "perlakuan"),
    levels = c("kontrol", "perlakuan")
  ),
  umur_minggu = c(8, 9, 8, 9)
)

str(metadata)
```

Gunakan `factor` untuk variabel kategorik dalam pemodelan. Urutan level menentukan kategori referensi, yang memengaruhi cara koefisien model ditafsirkan.

### 3. Impor, pemeriksaan, dan pembersihan data

Data biologis sering berasal dari berkas CSV atau TSV. Setelah membaca berkas, periksa nama kolom, tipe data, jumlah baris, identitas sampel, dan nilai yang hilang.

```r
# Jalankan bila berkas tersedia
data <- read.csv(
  "metadata_sampel.csv",
  stringsAsFactors = FALSE
)

head(data)
str(data)
summary(data)
colSums(is.na(data))
```

Dalam R, `NA` menunjukkan nilai hilang, bukan nol. Perintah `mean(x, na.rm = TRUE)` mengabaikan nilai hilang, tetapi keputusan mengabaikannya tetap memerlukan alasan ilmiah.

Data hilang dapat berkaitan dengan proses biologis atau keterbatasan pengukuran. Sebagai contoh, protein yang tidak terdeteksi belum tentu benar-benar tidak ada; konsentrasinya mungkin berada di bawah batas deteksi.

Pemeriksaan duplikasi juga perlu mempertimbangkan unit pengamatan. Identitas pasien yang berulang dapat sah pada studi longitudinal, tetapi mencurigakan pada tabel yang seharusnya berisi satu baris per pasien.

### 4. Statistik deskriptif dan variasi

Rata-rata sampel merangkum pusat data:

$$
\bar{x} = \frac{1}{n}\sum_{i=1}^{n}x_i
$$

Simpangan baku sampel mengukur penyebaran pengamatan:

$$
s = \sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}
$$

Median dan rentang antarkuartil lebih tahan terhadap nilai ekstrem dibandingkan rata-rata dan simpangan baku. Untuk distribusi yang sangat menceng, keduanya sering memberikan ringkasan yang lebih representatif.

```r
x <- c(8, 9, 10, 10, 11, 12)

c(
  rata_rata = mean(x),
  median = median(x),
  simpangan_baku = sd(x),
  IQR = IQR(x)
)
```

Simpangan baku berbeda dari **standard error** atau galat baku. Simpangan baku menggambarkan variasi antarobservasi, sedangkan galat baku menggambarkan ketidakpastian suatu estimator.

Untuk rata-rata dari pengamatan independen dengan varians yang sama:

$$
SE(\bar{x}) = \frac{s}{\sqrt{n}}
$$

Menambah jumlah pengamatan independen dapat memperkecil galat baku. Menambah pengukuran teknis dari sampel biologis yang sama tidak otomatis memberikan peningkatan informasi yang setara.

### 5. Desain eksperimen menentukan analisis

Pemilihan metode dimulai dari pertanyaan penelitian dan cara data diperoleh. Dua kelompok independen berbeda dari pengukuran sebelum–sesudah pada individu yang sama, meskipun keduanya menghasilkan dua kumpulan angka.

**Replikasi biologis** berasal dari unit biologis yang berbeda, misalnya hewan atau kultur independen. **Replikasi teknis** mengukur ulang bahan biologis yang sama dan terutama membantu menilai variasi pengukuran.

Memperlakukan seluruh replikasi teknis sebagai sampel independen dapat menyebabkan *pseudoreplikasi*. Akibatnya, ketidakpastian tampak terlalu kecil dan bukti statistik terlihat lebih kuat daripada yang sebenarnya.

Variabel pengganggu juga harus diperhatikan. Jika semua kontrol diproses pada satu batch dan semua perlakuan pada batch lain, efek perlakuan sulit dipisahkan dari efek batch.

### 6. Estimasi, pengujian, dan pemodelan

Untuk dua kelompok independen, uji t Welch membandingkan rata-rata tanpa mensyaratkan varians kedua kelompok sama. Meski demikian, independensi pengamatan tetap penting, dan pencilan atau distribusi sangat menceng dapat mengganggu analisis, terutama pada sampel kecil.

Untuk data berpasangan, analisis harus mempertahankan pasangan yang benar. Pada uji t berpasangan, asumsi normalitas berkaitan dengan distribusi **selisih dalam pasangan**, bukan keharusan setiap kelompok berdistribusi normal secara terpisah.

Regresi linear memperluas perbandingan kelompok dengan memasukkan kovariat:

$$
y_i = \beta_0 + \beta_1 T_i + \beta_2 A_i + \varepsilon_i
$$

Di sini, $T_i$ dapat menunjukkan perlakuan dan $A_i$ menunjukkan umur. Koefisien $\beta_1$ menyatakan perbedaan rata-rata yang diperkirakan setelah penyesuaian terhadap umur, dengan asumsi model yang digunakan sesuai.

```r
# Contoh bentuk model jika kolom tersebut tersedia
# model <- lm(kadar ~ kelompok + umur, data = data)
# summary(model)
```

Normalitas dalam regresi linear terutama berkaitan dengan galat untuk inferensi sampel kecil, bukan kewajiban agar semua variabel mentah berdistribusi normal. Linearitas, pola varians residual, dan independensi juga perlu dinilai.

### 7. Ukuran efek, interval kepercayaan, dan miskonsepsi

Ukuran efek menjawab seberapa besar perbedaan atau hubungan yang ditemukan. Interval kepercayaan menunjukkan rentang nilai parameter yang kompatibel dengan data menurut prosedur dan asumsi model.

Dalam interpretasi frekuentis, interval kepercayaan 95% berasal dari prosedur yang akan mencakup parameter sebenarnya pada sekitar 95% pengulangan studi sejenis. Ini bukan probabilitas 95% bahwa parameter tetap berada dalam interval tertentu setelah interval dihitung.

**Miskonsepsi umum:** p-value kecil berarti efeknya besar dan penting secara biologis.

**Koreksi:** p-value dipengaruhi ukuran efek, variasi, ukuran sampel, dan asumsi analisis. Efek kecil dapat menghasilkan p-value kecil pada studi besar, sehingga kesimpulan harus menyertakan ukuran efek, interval kepercayaan, dan konteks biologis.

<a id="materi-3"></a>

## Tabel dan Diagram

### Panduan awal pemilihan analisis

| Pertanyaan | Struktur data | Metode awal | Catatan penting |
|---|---|---|---|
| Apakah rata-rata dua kelompok berbeda? | Numerik, kelompok independen | Uji t Welch | Periksa independensi dan pencilan |
| Apakah terjadi perubahan dalam individu? | Numerik, berpasangan | Uji t berpasangan | Identitas dan urutan pasangan harus benar |
| Apakah dua variabel numerik berhubungan? | Pasangan pengukuran | Korelasi Pearson atau Spearman | Hubungan tidak membuktikan sebab-akibat |
| Bagaimana pengaruh beberapa prediktor? | Respons numerik | Regresi linear | Periksa residual dan variabel pengganggu |
| Apakah dua kategori berasosiasi? | Tabel frekuensi | Uji chi-kuadrat atau Fisher | Pilihan bergantung pada struktur dan frekuensi harapan |
| Gen mana yang berbeda ekspresinya? | Count RNA-seq | DESeq2 atau edgeR | Memerlukan model count dan koreksi pengujian berganda |

Tabel ini merupakan titik awal, bukan aturan otomatis. Jenis variabel saja tidak cukup tanpa informasi desain eksperimen dan tujuan inferensi.

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Desain dan unit sampel"]
    B --> C["Impor dan validasi"]
    C --> D["Ringkas dan eksplorasi"]
    D --> E["Pilih model"]
    E --> F["Periksa asumsi"]
    F --> G{"Memadai?"}
    G -->|Tidak| H["Tinjau data dan model"]
    H --> E
    G -->|Ya| I["Estimasi dan ketidakpastian"]
    I --> J["Interpretasi biologis"]
    J --> K["Simpan skrip dan hasil"]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, mulai dari pertanyaan biologis menuju pelaporan yang dapat direproduksi. Simpul persegi menunjukkan tahap kerja, sedangkan simpul keputusan menunjukkan evaluasi kesesuaian analisis. Diagram menyederhanakan proses nyata: peninjauan desain dan kualitas data dapat diperlukan pada tahap mana pun, dan pergantian model tidak boleh dilakukan hanya untuk mencari p-value kecil.

<a id="materi-4"></a>

## Contoh Konkret

### Input: kadar protein pada dua kelompok

Misalkan sebuah eksperimen mengukur kadar relatif protein pada 12 hewan yang berbeda. Enam hewan mendapat kontrol dan enam mendapat perlakuan, dengan satu pengukuran per hewan.

Data berikut bersifat ilustratif dan menggunakan satuan arbitrer. Kita mengasumsikan alokasi perlakuan dilakukan secara acak dan tidak ada pengganggu utama yang diketahui.

```r
data <- data.frame(
  sampel = sprintf("S%02d", 1:12),
  kelompok = factor(
    rep(c("kontrol", "perlakuan"), each = 6),
    levels = c("kontrol", "perlakuan")
  ),
  kadar = c(
    8, 9, 10, 10, 11, 12,
    11, 12, 13, 13, 14, 15
  )
)
```

### Langkah 1: validasi dan ringkasan

```r
stopifnot(
  nrow(data) == 12,
  !anyDuplicated(data$sampel),
  !anyNA(data),
  is.numeric(data$kadar)
)

ringkasan <- do.call(
  rbind,
  lapply(split(data$kadar, data$kelompok), function(x) {
    c(n = length(x), mean = mean(x), sd = sd(x))
  })
)

ringkasan
```

Rata-rata kontrol adalah 10 dan rata-rata perlakuan adalah 13. Simpangan baku kedua kelompok sekitar 1,41, sehingga selisih rata-rata yang diamati adalah 3 satuan.

### Langkah 2: uji t Welch dan interval kepercayaan

Urutan argumen berikut sengaja menetapkan selisih sebagai perlakuan dikurangi kontrol. Cara ini menghindari kebingungan arah efek akibat urutan kategori.

```r
kontrol <- data$kadar[data$kelompok == "kontrol"]
perlakuan <- data$kadar[data$kelompok == "perlakuan"]

hasil <- t.test(
  x = perlakuan,
  y = kontrol,
  alternative = "two.sided",
  var.equal = FALSE,
  conf.level = 0.95
)

selisih <- mean(perlakuan) - mean(kontrol)

selisih
hasil$p.value
hasil$conf.int
```

Hasilnya memberikan p-value sekitar 0,004 dan interval kepercayaan 95% untuk selisih rata-rata sekitar 1,18 hingga 4,82 satuan. Angka tersebut dibulatkan; keluaran R menyimpan presisi lebih tinggi.

### Langkah 3: interpretasi biologis

Data mendukung adanya perbedaan rata-rata kadar protein, dengan kelompok perlakuan lebih tinggi sekitar 3 satuan. Interval kepercayaan menunjukkan bahwa besaran efek masih memiliki ketidakpastian yang cukup berarti.

Kesimpulan ini belum menjelaskan mekanisme molekuler atau manfaat fisiologisnya. Validitas biologis tetap bergantung pada kualitas pengukuran, desain eksperimen, dan relevansi perubahan kadar protein terhadap fungsi yang diteliti.

### Langkah 4: simpan hasil analisis

```r
write.csv(
  data,
  "data_protein.csv",
  row.names = FALSE
)

capture.output(
  hasil,
  file = "hasil_uji_welch.txt"
)

capture.output(
  sessionInfo(),
  file = "informasi_sesi.txt"
)
```

Simpan pula skrip yang menjalankan seluruh langkah tersebut. Jika analisis menggunakan simulasi atau prosedur acak, tambahkan `set.seed()` dan dokumentasikan penggunaannya; contoh ini tidak memerlukan pengacakan komputasional.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Analisis omik dan pengujian berganda

Dalam transkriptomika, satu eksperimen dapat menghasilkan pengujian untuk banyak gen. Menggunakan ambang p-value yang sama tanpa koreksi dapat menghasilkan banyak temuan positif palsu.

Metode Benjamini–Hochberg digunakan untuk mengendalikan *false discovery rate* atau FDR pada kondisi yang sesuai. FDR bukan probabilitas bahwa satu gen tertentu merupakan temuan palsu, melainkan berkaitan dengan proporsi temuan palsu di antara hasil yang dinyatakan signifikan.

```r
p_mentah <- c(0.001, 0.02, 0.04, 0.20, 0.70)
p_terkoreksi <- p.adjust(p_mentah, method = "BH")

data.frame(p_mentah, p_terkoreksi)
```

Untuk RNA-seq, jangan mengganti alur analisis khusus dengan uji t sederhana pada count mentah. DESeq2 dan edgeR memperhitungkan karakteristik count, variasi biologis, dan perbedaan ukuran pustaka.

### Integrasi data dan reproduktibilitas

Kemampuan SQL membantu menyiapkan tabel metadata, sedangkan Linux dan shell membantu menjalankan skrip secara konsisten. Skrip R dapat dijalankan dari terminal dengan `Rscript analisis.R`.

Ketika menggabungkan anotasi gen dan hasil analisis, periksa versi genom serta identitas seperti Ensembl ID atau simbol gen. Penggabungan yang salah dapat menghasilkan tabel yang tampak valid tetapi menghubungkan hasil statistik dengan gen yang keliru.

Pada pemodelan prediktif, termasuk deep learning, statistik membantu merancang evaluasi dan memahami ketidakpastian. Pemisahan data harus mencegah kebocoran informasi, misalnya dengan memastikan sampel dari pasien yang sama tidak tersebar antara data latih dan data uji.

<a id="materi-6"></a>

## Ringkasan

- R mendukung analisis biologis melalui skrip yang dapat diperiksa dan dijalankan ulang.
- Analisis dimulai dari pertanyaan, desain eksperimen, dan definisi unit independen.
- Statistik deskriptif menjelaskan pola data; inferensi mengukur ketidakpastian berdasarkan asumsi tertentu.
- Ukuran efek, interval kepercayaan, dan p-value perlu dilaporkan bersama.
- Data omik memerlukan perhatian terhadap normalisasi, batch, pengujian berganda, dan model yang sesuai.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Buat data frame berisi identitas delapan sampel, kelompok perlakuan, dan kadar metabolit. Periksa tipe setiap kolom serta keberadaan nilai hilang.
2. Jelaskan perbedaan simpangan baku dan galat baku. Mengapa tiga pengukuran teknis dari satu pasien tidak setara dengan tiga pasien independen?
3. Modifikasi contoh protein menjadi data sebelum–sesudah pada enam hewan. Analisis apa yang sesuai, dan informasi apa yang diperlukan untuk membentuk pasangan?
4. Sebuah gen memiliki p-value kecil tetapi perubahan ekspresi sangat kecil. Bagaimana Anda menilai kepentingan biologisnya dan menangani pengujian ribuan gen?
5. Semua sampel kontrol diproses pada hari pertama dan semua sampel perlakuan pada hari kedua. Jelaskan masalah inferensinya dan usulkan perbaikan desain eksperimen.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **R Core Team, *An Introduction to R*.** Pengantar resmi mengenai objek, fungsi, impor data, dan analisis dasar.
- **Dokumentasi R:** gunakan `?t.test`, `?lm`, `?p.adjust`, dan `?read.table` untuk mempelajari argumen serta asumsi fungsi.
- **Wickham, Çetinkaya-Rundel, dan Grolemund, *R for Data Science*.** Materi pengolahan data dan alur kerja analisis dengan R.
- **Bioconductor.** Dokumentasi dan vignette paket untuk analisis data biologis, termasuk DESeq2, edgeR, dan limma.
- **Dokumentasi paket `renv`.** Panduan pengelolaan dependensi paket agar lingkungan proyek lebih mudah direproduksi.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Mathematics/06-Statistics-with-R/main.py`

<details><summary>Contoh output</summary>

```text
STATISTIK DENGAN R — simulasi konsep dalam Python
Tidak menjalankan R dan tidak memerlukan paket eksternal.
Padanan R: data.frame -> list of dict; NA -> None; sd -> stdev.
Pertanyaan: berapa selisih ekspresi perlakuan terhadap kontrol?

1. Pemeriksaan dan pembersihan
Jumlah baris mentah: 13; identitas sampel unik.
Pengukuran hilang: 1; sampel: P7.
Nilai hilang tidak diganti nol; analisis memakai pengukuran tersedia.
Ini keputusan demonstrasi, bukan bukti bahwa kehilangan data acak.

2. Statistik deskriptif
Kontrol   : n=6, rata-rata=10.00, median=10.00, SD=1.41, Q1=9.25, Q3=10.75
  Kandidat pencilan (pagar 1,5 IQR): []
Perlakuan : n=6, rata-rata=14.00, median=12.50, SD=5.10, Q1=11.25, Q3=13.75
  Kandidat pencilan (pagar 1,5 IQR): [24.0]
Kandidat pencilan tetap disertakan; perlu pemeriksaan biologis/teknis.

3. Estimasi efek dan ketidakpastian
Selisih rata-rata (perlakuan - kontrol): 4.00 satuan.
CI bootstrap persentil 95%: [0.83, 8.33] satuan.
Bootstrap: 5.000 ulangan, seed=2025; hasil dapat direproduksi.
CI ini pendekatan; sampel kecil dan pencilan membatasi keandalannya.

4. Uji permutasi dua sisi
Pembagian label ekstrem: 42 dari 924.
p-value eksak: 0.0455.
Hipotesis nol: label dapat dipertukarkan antar pengamatan (distribusi kelompok sama).
Asumsi: sampel independen dan label dapat dipertukarkan di bawah H0.
Data berpasangan atau berkelompok memerlukan desain analisis lain.

5. Interpretasi
Pada data tersedia, rata-rata perlakuan lebih tinggi 4.00 satuan.
p-value bukan probabilitas H0 benar atau ukuran besarnya efek.
Nilai p kecil tidak otomatis berarti efek penting secara biologis.
CI bukan probabilitas 95% bahwa parameter tetap ada di interval ini.
Pertimbangkan efek, CI, pencilan, data hilang, dan desain bersama-sama.
Data sintetis ini tidak membuktikan hubungan sebab-akibat.
```

</details>
