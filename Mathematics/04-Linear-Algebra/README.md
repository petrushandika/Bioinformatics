# Aljabar Linear & Matriks

[Halaman utama](../../README.md) · [← Probability](../03-Probability/README.md)

Data banyak sampel dan banyak gen lebih mudah dipahami sebagai matriks. Bab ini bergerak dari bentuk data dan operasi dasar menuju sistem persamaan, SVD, dan alasan PCA dapat merangkum variasi.

**Bekal awal:** Vektor, persamaan, serta rata-rata dan varians; sintaks Python dasar.

**Target praktik:** Periksa dimensi setiap operasi dan jelaskan apa yang diwakili skor PCA.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Dari data biologis menjadi vektor dan matriks](#materi-1-dari-data-biologis-menjadi-vektor-dan-matriks)
  - [2. Operasi dasar dan pemeriksaan dimensi](#materi-2-operasi-dasar-dan-pemeriksaan-dimensi)
  - [3. Hasil kali titik, norma, dan kemiripan](#materi-3-hasil-kali-titik-norma-dan-kemiripan)
  - [4. Transformasi linear dan kombinasi fitur](#materi-4-transformasi-linear-dan-kombinasi-fitur)
  - [5. Sistem persamaan, rank, dan invers](#materi-5-sistem-persamaan-rank-dan-invers)
  - [6. Kuadrat terkecil untuk data yang tidak tepat cocok](#materi-6-kuadrat-terkecil-untuk-data-yang-tidak-tepat-cocok)
  - [7. Nilai eigen, vektor eigen, dan SVD](#materi-7-nilai-eigen-vektor-eigen-dan-svd)
  - [8. PCA sebagai penerapan aljabar linear](#materi-8-pca-sebagai-penerapan-aljabar-linear)
- [Tabel dan Diagram](#materi-tabel-dan-diagram)
- [Contoh Konkret](#materi-contoh-konkret)
- [Hubungan dengan Bioinformatika](#materi-hubungan-dengan-bioinformatika)
- [Ringkasan](#materi-ringkasan)
- [Pertanyaan Latihan](#materi-pertanyaan-latihan)
- [Bacaan Lanjutan](#materi-bacaan-lanjutan)
- [Contoh Kode](#materi-contoh-kode)

</details>

<a id="materi-tujuan-pembelajaran"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

1. Merepresentasikan data bioinformatika sebagai vektor dan matriks serta menjelaskan makna dimensinya.
2. Melakukan operasi matriks dasar, termasuk transpose, perkalian, dan hasil kali titik.
3. Menjelaskan sistem persamaan linear, independensi linear, rank, dan pendekatan kuadrat terkecil.
4. Menginterpretasikan nilai eigen, vektor eigen, dan dekomposisi nilai singular dalam analisis data.
5. Menggunakan NumPy untuk perhitungan matriks sederhana dan memahami dasar reduksi dimensi dengan PCA.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-dari-data-biologis-menjadi-vektor-dan-matriks"></a>

### 1. Dari data biologis menjadi vektor dan matriks

Aljabar linear mempelajari vektor, matriks, serta transformasi yang bekerja pada keduanya. Dalam bioinformatika, aljabar linear menyediakan bahasa matematis untuk mengolah banyak pengukuran sekaligus.

**Skalar** adalah satu bilangan, misalnya nilai ekspresi satu gen pada satu sampel. **Vektor** adalah kumpulan bilangan yang tersusun, sedangkan **matriks** adalah susunan bilangan dalam baris dan kolom.

Vektor ekspresi dua gen pada satu sampel dapat ditulis sebagai:

$$
\mathbf{x}=
\begin{bmatrix}
1\\
2
\end{bmatrix}
$$

Jika terdapat tiga sampel dan dua gen, seluruh data dapat disusun menjadi:

$$
X=
\begin{bmatrix}
1 & 2\\
2 & 1\\
3 & 3
\end{bmatrix}
$$

Matriks tersebut memiliki **bentuk** atau *shape* $3\times2$. Elemen $x_{ij}$ menyatakan nilai pada baris ke-$i$ dan kolom ke-$j$.

Dalam materi ini, digunakan konvensi:

- Baris mewakili sampel.
- Kolom mewakili fitur, misalnya gen.
- Karena itu, $X\in\mathbb{R}^{n\times p}$ berarti terdapat $n$ sampel dan $p$ fitur bernilai real.

> [!IMPORTANT]
> Konvensi ini tidak universal. Berkas ekspresi gen juga sering menempatkan gen pada baris dan sampel pada kolom. Selalu periksa orientasi data sebelum menghitung.

<a id="materi-2-operasi-dasar-dan-pemeriksaan-dimensi"></a>

### 2. Operasi dasar dan pemeriksaan dimensi

Dua matriks dapat dijumlahkan atau dikurangkan jika bentuknya sama. Operasi dilakukan pada posisi yang bersesuaian:

$$
\begin{bmatrix}
1 & 2\\
3 & 4
\end{bmatrix}
+
\begin{bmatrix}
2 & 0\\
1 & 3
\end{bmatrix}
=
\begin{bmatrix}
3 & 2\\
4 & 7
\end{bmatrix}
$$

Perkalian dengan skalar mengalikan setiap elemen:

$$
2X=
\begin{bmatrix}
2 & 4\\
4 & 2\\
6 & 6
\end{bmatrix}
$$

**Transpose**, ditulis $X^\top$, menukar baris dengan kolom. Jika $X$ berukuran $n\times p$, maka $X^\top$ berukuran $p\times n$.

Perkalian matriks berbeda dari perkalian elemen demi elemen. Jika:

$$
A\in\mathbb{R}^{m\times n},
\qquad
B\in\mathbb{R}^{n\times p},
$$

maka $AB$ terdefinisi dan berukuran $m\times p$. Elemennya dihitung sebagai:

$$
(AB)_{ij}=\sum_{k=1}^{n}a_{ik}b_{kj}
$$

Secara umum, $AB\neq BA$. Bahkan, salah satu urutan dapat terdefinisi sementara urutan lainnya tidak.

Dalam NumPy:

- `A @ B` berarti perkalian matriks.
- `A * B` berarti perkalian elemen demi elemen, mengikuti aturan *broadcasting*.

Karena *broadcasting* kadang membuat operasi yang keliru tetap berjalan, biasakan memeriksa `.shape`.

<a id="materi-3-hasil-kali-titik-norma-dan-kemiripan"></a>

### 3. Hasil kali titik, norma, dan kemiripan

Untuk dua vektor dengan panjang sama, **hasil kali titik** atau *dot product* didefinisikan sebagai:

$$
\mathbf{x}^\top\mathbf{y}
=
\sum_{j=1}^{p}x_jy_j
$$

Misalnya, untuk $\mathbf{x}=(1,2)^\top$ dan $\mathbf{y}=(2,1)^\top$:

$$
\mathbf{x}^\top\mathbf{y}=1(2)+2(1)=4
$$

**Norma Euclidean** mengukur panjang vektor:

$$
\|\mathbf{x}\|_2=\sqrt{\sum_jx_j^2}
$$

Adapun jarak Euclidean antara dua sampel adalah:

$$
d(\mathbf{x},\mathbf{y})=\|\mathbf{x}-\mathbf{y}\|_2
$$

Kemiripan kosinus membandingkan arah dua vektor:

$$
\operatorname{cosim}(\mathbf{x},\mathbf{y})
=
\frac{\mathbf{x}^\top\mathbf{y}}
{\|\mathbf{x}\|_2\|\mathbf{y}\|_2}
$$

Untuk contoh di atas, kemiripannya adalah $4/5=0{,}8$.

Ukuran-ukuran ini menjawab pertanyaan berbeda. Jarak memperhitungkan selisih nilai, sedangkan kosinus terutama menilai kesamaan arah. Kosinus tidak terdefinisi jika salah satu vektor bernorma nol.

Dua vektor disebut **ortogonal** jika hasil kali titiknya nol. Secara geometris, keduanya tegak lurus.

<a id="materi-4-transformasi-linear-dan-kombinasi-fitur"></a>

### 4. Transformasi linear dan kombinasi fitur

Matriks dapat dipandang sebagai aturan untuk mengubah vektor masukan menjadi keluaran:

$$
\mathbf{y}=A\mathbf{x}
$$

Transformasi linear mempertahankan penjumlahan dan perkalian skalar:

$$
A(\alpha\mathbf{x}+\beta\mathbf{z})
=
\alpha A\mathbf{x}+\beta A\mathbf{z}
$$

Untuk matriks data dengan sampel pada baris, pembentukan skor fitur biasanya ditulis:

$$
\mathbf{s}=X\mathbf{w}
$$

Jika $\mathbf{w}=(1,-1)^\top$, skor setiap sampel adalah nilai gen pertama dikurangi nilai gen kedua. Pada matriks contoh:

$$
X\mathbf{w}
=
\begin{bmatrix}
-1\\
1\\
0
\end{bmatrix}
$$

Ini adalah contoh **kombinasi linear** fitur. Prinsip yang sama muncul pada regresi, PCA, dan lapisan linear dalam jaringan saraf.

Transformasi yang menambahkan konstanta, seperti $\mathbf{y}=A\mathbf{x}+\mathbf{b}$ dengan $\mathbf{b}\neq0$, disebut transformasi **afin**, bukan transformasi linear murni.

<a id="materi-5-sistem-persamaan-rank-dan-invers"></a>

### 5. Sistem persamaan, rank, dan invers

Sistem persamaan linear dapat ditulis ringkas sebagai:

$$
A\mathbf{x}=\mathbf{b}
$$

Misalnya:

$$
\begin{aligned}
2x_1+x_2&=5\\
x_1+2x_2&=4
\end{aligned}
$$

Sistem ini memiliki solusi $x_1=2$ dan $x_2=1$.

Vektor-vektor disebut **independen linear** jika tidak ada satu vektor yang dapat dibentuk dari kombinasi linear vektor lainnya. **Rank** matriks adalah jumlah maksimum kolom yang independen linear; nilainya juga sama dengan jumlah maksimum baris independen.

Jika satu kolom merupakan dua kali kolom lain, kolom tersebut tidak menambah rank. Dalam data biologis, fitur yang sangat berkorelasi dapat membawa informasi yang hampir berulang, meskipun tidak selalu bergantung linear secara tepat.

Untuk matriks persegi, invers $A^{-1}$ memenuhi:

$$
A^{-1}A=AA^{-1}=I
$$

dengan $I$ sebagai matriks identitas. Invers ada hanya jika matriks persegi tersebut memiliki rank penuh.

Secara teori, solusi dapat ditulis $\mathbf{x}=A^{-1}\mathbf{b}$. Dalam komputasi, gunakan pemecah sistem seperti `numpy.linalg.solve`, bukan menghitung invers secara eksplisit. Matriks yang hampir singular dapat membuat solusi sangat sensitif terhadap perubahan kecil pada data.

<a id="materi-6-kuadrat-terkecil-untuk-data-yang-tidak-tepat-cocok"></a>

### 6. Kuadrat terkecil untuk data yang tidak tepat cocok

Data eksperimen mengandung variasi dan galat. Karena itu, persamaan $X\boldsymbol{\beta}=\mathbf{y}$ sering tidak memiliki solusi tepat.

Pendekatan **kuadrat terkecil** mencari koefisien yang meminimalkan jumlah kuadrat residual:

$$
\hat{\boldsymbol{\beta}}
=
\arg\min_{\boldsymbol{\beta}}
\|\mathbf{y}-X\boldsymbol{\beta}\|_2^2
$$

Residual adalah selisih antara nilai pengamatan dan prediksi.

Jika kolom-kolom $X$ independen linear, solusi teoritisnya:

$$
\hat{\boldsymbol{\beta}}
=
(X^\top X)^{-1}X^\top\mathbf{y}
$$

Namun, implementasi numerik sebaiknya memakai `numpy.linalg.lstsq`, yang menghindari pembentukan invers tersebut secara langsung.

Dalam regresi dengan intersep, matriks desain biasanya menyertakan satu kolom berisi angka satu. Pada data dengan fitur jauh lebih banyak daripada sampel, solusi koefisien dapat tidak unik; regularisasi sering diperlukan.

<a id="materi-7-nilai-eigen-vektor-eigen-dan-svd"></a>

### 7. Nilai eigen, vektor eigen, dan SVD

Untuk matriks persegi $A$, vektor tak nol $\mathbf{v}$ disebut **vektor eigen** jika:

$$
A\mathbf{v}=\lambda\mathbf{v}
$$

Nilai $\lambda$ disebut **nilai eigen**. Transformasi oleh $A$ mempertahankan garis yang dibentang oleh $\mathbf{v}$; skalanya berubah menurut $\lambda$.

Dalam analisis data, matriks kovarians sangat penting. Matriks ini simetris dan memiliki nilai eigen tidak negatif. Vektor eigennya dapat dipilih saling ortonormal: saling ortogonal dan masing-masing bernorma satu.

**Dekomposisi nilai singular**, atau SVD, berlaku juga untuk matriks tidak persegi:

$$
X=U\Sigma V^\top
$$

Pada bentuk SVD penuh untuk matriks $n\times p$:

- $U$ berukuran $n\times n$.
- $\Sigma$ berukuran $n\times p$, dengan nilai singular pada diagonal utamanya.
- $V$ berukuran $p\times p$.

Nilai singular mengukur kekuatan komponen-komponen matriks. Mempertahankan hanya beberapa nilai singular terbesar menghasilkan pendekatan ber-rank rendah, yang berguna untuk kompresi dan reduksi dimensi.

<a id="materi-8-pca-sebagai-penerapan-aljabar-linear"></a>

### 8. PCA sebagai penerapan aljabar linear

**Principal Component Analysis** atau PCA mencari arah variasi terbesar dalam data.

Pertama, pusatkan setiap fitur dengan mengurangi rata-ratanya:

$$
X_c=X-\mathbf{1}\boldsymbol{\mu}^\top
$$

Di sini, $\boldsymbol{\mu}$ adalah vektor rata-rata fitur dan $\mathbf{1}$ adalah vektor berisi satu. Matriks kovarians sampelnya adalah:

$$
S=\frac{1}{n-1}X_c^\top X_c
$$

Vektor eigen $S$ menjadi arah komponen utama. Nilai eigennya menyatakan varians sepanjang arah tersebut.

Jika $W_k$ memuat $k$ vektor eigen dengan nilai eigen terbesar, koordinat sampel dalam ruang baru adalah:

$$
Z=X_cW_k
$$

PCA juga dapat dihitung melalui SVD pada $X_c$. Jika nilai singularnya $\sigma_i$, varians komponen terkait adalah $\sigma_i^2/(n-1)$.

**Pemusatan berbeda dari penskalaan.** Standardisasi membagi fitur terpusat dengan simpangan bakunya. Keputusan untuk melakukan standardisasi harus mempertimbangkan satuan, distribusi, dan tujuan analisis.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

| Konsep | Bentuk atau syarat | Makna dalam data biologis |
|---|---|---|
| Matriks data $X$ | $n\times p$ | Sampel dan fitur |
| Transpose $X^\top$ | $p\times n$ | Menukar orientasi data |
| Skor $X\mathbf{w}$ | $n\times1$ | Ringkasan berbobot setiap sampel |
| Kovarians $S$ | $p\times p$ | Variasi bersama antarfitur |
| Rank | Maksimal $\min(n,p)$ | Banyaknya arah informasi independen |
| Skor PCA $Z$ | $n\times k$ | Representasi sampel berdimensi rendah |

Diagram berikut memperlihatkan alur PCA dan titik pemeriksaan biologisnya:

```mermaid
flowchart TD
    A["Matriks sampel dan fitur"] --> B["Periksa mutu data"]
    B --> C["Prapemrosesan sesuai data"]
    C --> D["Pusatkan fitur"]
    D --> E{"Perlu standardisasi?"}
    E -->|Ya| F["Bagi simpangan baku"]
    E -->|Tidak| G["SVD atau kovarians"]
    F --> G
    G --> H["Pilih komponen utama"]
    H --> I["Hitung skor sampel"]
    I --> J["Periksa variasi dan metadata"]
```

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

Gunakan data ilustratif tiga sampel dan dua gen berikut. Nilainya dianggap sudah berada pada skala yang sesuai untuk latihan; bukan data eksperimen nyata.

| Sampel | Gen A | Gen B |
|---|---:|---:|
| S1 | 1 | 2 |
| S2 | 2 | 1 |
| S3 | 3 | 3 |

Rata-rata kedua gen adalah 2, sehingga:

$$
X_c=
\begin{bmatrix}
-1 & 0\\
0 & -1\\
1 & 1
\end{bmatrix}
$$

Matriks kovariansnya:

$$
S=\frac{1}{2}X_c^\top X_c
=
\begin{bmatrix}
1 & 0{,}5\\
0{,}5 & 1
\end{bmatrix}
$$

Nilai eigennya adalah $1{,}5$ dan $0{,}5$. Karena total variansnya 2, komponen utama pertama menjelaskan:

$$
\frac{1{,}5}{1{,}5+0{,}5}\times100\%=75\%
$$

Arah komponen pertama dapat dipilih sebagai:

$$
\mathbf{v}_1=\frac{1}{\sqrt{2}}
\begin{bmatrix}
1\\
1
\end{bmatrix}
$$

Komponen ini merangkum peningkatan bersama kedua gen. Arah kedua membandingkan keduanya.

```python
import numpy as np

X = np.array([
    [1.0, 2.0],
    [2.0, 1.0],
    [3.0, 3.0]
])

Xc = X - X.mean(axis=0)
cov = Xc.T @ Xc / (X.shape[0] - 1)

# eigh sesuai untuk matriks simetris.
eigenvalues, eigenvectors = np.linalg.eigh(cov)
order = np.argsort(eigenvalues)[::-1]

eigenvalues = eigenvalues[order]
W = eigenvectors[:, order]
scores = Xc @ W

print("Bentuk data:", X.shape)
print("Nilai eigen:", eigenvalues)
print("Proporsi varians:", eigenvalues / eigenvalues.sum())
print("Skor PCA:\n", scores)
```

Proporsi varians yang diperoleh adalah `0.75` dan `0.25`. Tanda vektor eigen dapat berbeda antarimplementasi: $\mathbf{v}$ dan $-\mathbf{v}$ mewakili sumbu yang sama. Pembalikan tanda skor tidak mengubah kesimpulan PCA.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

**Analisis ekspresi gen.** Data transkriptomik dapat disusun sebagai matriks sampel dan gen. PCA membantu mengeksplorasi variasi dominan, mendeteksi sampel menyimpang, dan memeriksa hubungan dengan metadata. Namun, komponen utama tidak otomatis mewakili mekanisme biologis tertentu.

**Regresi dan pemodelan.** Matriks desain menggabungkan variabel seperti kondisi perlakuan, usia, atau batch. Kerangka aljabar linearnya mendasari banyak model statistik. Meski demikian, data hitungan RNA-seq umumnya memerlukan model distribusi yang sesuai, bukan sekadar regresi linear biasa pada hitungan mentah.

**Genetika populasi.** PCA pada data genotipe yang dipraproses dengan tepat dapat merangkum struktur populasi. Hasilnya dipengaruhi pemilihan varian, keterkaitan antarlokus, dan mutu data.

**Struktur biomolekul.** Koordinat atom dapat ditulis sebagai matriks dengan tiga kolom. Rotasi, translasi, dan penyelarasan struktur menggunakan operasi matriks; SVD berperan dalam sejumlah metode penyelarasan.

Dalam semua penerapan tersebut, perhitungan yang benar belum menjamin interpretasi yang benar. Normalisasi, data hilang, batch, dan perancu biologis harus diperiksa. PCA bersifat eksploratif, bukan uji signifikansi atau bukti hubungan sebab-akibat.

<a id="materi-ringkasan"></a>

## Ringkasan

- Vektor dan matriks merepresentasikan pengukuran biologis secara terstruktur.
- Dimensi menentukan apakah suatu operasi matriks valid.
- Hasil kali titik, norma, dan jarak merangkum hubungan antarvektor.
- Rank menunjukkan banyaknya arah independen; rank rendah dapat menandakan redundansi.
- Sistem linear dan kuadrat terkecil mendasari pemodelan statistik.
- Nilai eigen dan SVD membantu menemukan struktur dominan dalam data.
- PCA menghasilkan representasi berdimensi rendah yang memaksimalkan varians proyeksi, tetapi tetap memerlukan interpretasi biologis.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Matriks ekspresi memiliki 80 sampel dan 500 gen, dengan sampel pada baris. Tentukan bentuk $X^\top$, $X^\top X$, dan $XX^\top$. Apa yang dibandingkan oleh masing-masing matriks hasil perkalian tersebut?
2. Untuk $\mathbf{x}=(1,2,2)^\top$ dan $\mathbf{y}=(2,0,1)^\top$, hitung hasil kali titik, norma kedua vektor, dan jarak Euclidean.
3. Selesaikan sistem $2x_1+x_2=5$ dan $x_1+2x_2=4$ menggunakan `numpy.linalg.solve`. Verifikasi solusi dengan perkalian matriks.
4. Sebuah matriks memiliki kolom kedua tepat tiga kali kolom pertama. Jelaskan konsekuensinya terhadap independensi kolom dan keunikan koefisien dalam regresi.
5. Pada contoh PCA, hitung skor komponen pertama menggunakan $\mathbf{v}_1=(1,1)^\top/\sqrt{2}$. Mengapa mempertahankan satu komponen kehilangan sebagian informasi, dan mengapa penskalaan fitur dapat mengubah hasil?

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- Gilbert Strang, *Introduction to Linear Algebra*: dasar vektor, matriks, sistem linear, dan dekomposisi.
- David C. Lay, Steven R. Lay, dan Judi J. McDonald, *Linear Algebra and Its Applications*: konsep aljabar linear beserta penerapannya.
- Ian T. Jolliffe dan Jorge Cadima, “Principal component analysis: a review and recent developments”: tinjauan konsep dan perkembangan PCA.
- Dokumentasi resmi **NumPy**, khususnya `numpy.linalg`, untuk operasi matriks, pemecahan sistem, nilai eigen, dan SVD.
- **NCBI GEO** untuk mengenal data ekspresi publik beserta metadata yang diperlukan dalam analisis matriks biologis.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Mathematics/04-Linear-Algebra/main.py`

<details><summary>Contoh output</summary>

```text
ALJABAR LINEAR & MATRIKS — Mathematics
Seluruh perhitungan memakai standard library, tanpa NumPy.

1. REPRESENTASI DATA DAN OPERASI DASAR
X: tiga sampel (S1–S3), dua fitur (Gen A, Gen B).
x_ij adalah ekspresi gen j pada sampel i.
X — bentuk 3 × 2:
  [   1.0000,    2.0000]
  [   2.0000,    1.0000]
  [   3.0000,    3.0000]
X transpose: baris kini gen, kolom kini sampel — bentuk 2 × 3:
  [   1.0000,    2.0000,    3.0000]
  [   2.0000,    1.0000,    3.0000]
X + X — bentuk 3 × 2:
  [   2.0000,    4.0000]
  [   4.0000,    2.0000]
  [   6.0000,    6.0000]
2X — bentuk 3 × 2:
  [   2.0000,    4.0000]
  [   4.0000,    2.0000]
  [   6.0000,    6.0000]
XᵀX: (2 × 3)(3 × 2) — bentuk 2 × 2:
  [  14.0000,   13.0000]
  [  13.0000,   14.0000]
XXᵀ: (3 × 2)(2 × 3) — bentuk 3 × 3:
  [   5.0000,    4.0000,    9.0000]
  [   4.0000,    5.0000,    9.0000]
  [   9.0000,    9.0000,   18.0000]
Urutan perkalian penting: XᵀX dan XXᵀ bahkan berbeda ukuran.
Dalam NumPy, @ berarti perkalian matriks; * berarti elemen demi elemen.

2. VEKTOR, NORMA, JARAK, DAN KEMIRIPAN
S1 = [1.0, 2.0]; S2 = [2.0, 1.0]
Hasil kali titik S1·S2 = 4.0000
Norma S1 = 2.2361
Jarak Euclidean S1–S2 = 1.4142
Kemiripan kosinus = 0.8000 (mengukur keselarasan arah).
Kosinus tidak terdefinisi jika salah satu vektornya nol.

3. SISTEM LINEAR, INDEPENDENSI, DAN RANK
Sistem: 2u + v = 5 dan u - v = 1.
Solusi: u = 2.0000, v = 1.0000
Rank X = 2: kedua kolomnya independen linear.
D, dengan kolom kedua = 2 × kolom pertama — bentuk 3 × 2:
  [   1.0000,    2.0000]
  [   2.0000,    4.0000]
  [   3.0000,    6.0000]
Rank D = 1: hanya satu kolom independen.
Rank numerik di sini menggunakan toleransi absolut untuk data kecil.

4. KUADRAT TERKECIL: MODEL RESPONS BIOLOGIS
Model: respons ≈ 0.6667 + 0.5000 × ekspresi Gen A
  S1: respons teramati = 1.0000; prediksi = 1.1667
  S2: respons teramati = 2.0000; prediksi = 1.6667
  S3: respons teramati = 2.0000; prediksi = 2.1667
Jumlah kuadrat residual = 0.1667
Persamaan normal hanya dipakai untuk demonstrasi kecil yang terkondisi baik.

5. EIGEN, PCA, DAN SVD
Rerata fitur = [2.0, 2.0]; PCA berikut memusatkan, tanpa standardisasi.
X terpusat — bentuk 3 × 2:
  [  -1.0000,    0.0000]
  [   0.0000,   -1.0000]
  [   1.0000,    1.0000]
Kovarians sampel C = XcᵀXc / (n - 1) — bentuk 2 × 2:
  [   1.0000,    0.5000]
  [   0.5000,    1.0000]
Nilai eigen C = [1.5, 0.5]
V: arah komponen utama sebagai kolom — bentuk 2 × 2:
  [   0.7071,   -0.7071]
  [   0.7071,    0.7071]
Setiap pasangan memenuhi C v = λ v; λ adalah varians sepanjang v.
Skor PCA = Xc V — bentuk 3 × 2:
  [  -0.7071,    0.7071]
  [  -0.7071,   -0.7071]
  [   1.4142,    0.0000]
PC1 menjelaskan 75.00% varians.
PC2 menjelaskan 25.00% varians.
PC1 merangkum variasi bersama kedua gen menjadi satu angka per sampel.
Nilai singular Xc = [1.7321, 1.0]
U pada SVD tipis — bentuk 3 × 2:
  [  -0.4082,    0.7071]
  [  -0.4082,   -0.7071]
  [   0.8165,    0.0000]
Galat maksimum rekonstruksi U Sigma Vᵀ = 1.11e-16
Rekonstruksi ekspresi dari PC1 saja, setelah rerata dikembalikan — bentuk 3 × 2:
  [   1.5000,    1.5000]
  [   1.5000,    1.5000]
  [   3.0000,    3.0000]
Reduksi dimensi menghemat representasi, tetapi membuang variasi PC2.
Tanda vektor eigen boleh terbalik tanpa mengubah makna PCA.

Pemeriksaan rank, ortogonalitas residual, dan rekonstruksi SVD: LULUS.
```

</details>
