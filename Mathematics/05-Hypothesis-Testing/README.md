# Uji Hipotesis & p-value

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

> **Inti materi:** Uji hipotesis membantu menilai apakah pola dalam data biologis cukup tidak sesuai dengan model acuan, sehingga kesimpulan tidak hanya bergantung pada perbedaan yang terlihat.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:

- Merumuskan hipotesis nol dan hipotesis alternatif berdasarkan pertanyaan biologis.
- Menjelaskan p-value, taraf signifikansi, serta kesalahan tipe I dan tipe II.
- Memilih pendekatan uji berdasarkan rancangan eksperimen, jenis data, dan asumsi statistik.
- Menginterpretasikan hasil uji bersama ukuran efek, interval kepercayaan, dan konteks biologis.
- Mengenali masalah pengujian berganda, pseudoreplikasi, dan kebocoran data dalam bioinformatika.

<a id="materi-2"></a>

## Konsep Utama

### 1. Dari pertanyaan biologis menjadi hipotesis statistik

Misalkan peneliti ingin mengetahui apakah perlakuan meningkatkan ekspresi suatu gen. Pertanyaan biologis ini harus diterjemahkan menjadi pernyataan tentang parameter populasi, bukan hanya tentang sampel yang kebetulan diamati.

Untuk pengukuran sebelum dan sesudah perlakuan pada donor yang sama, definisikan $\mu_d$ sebagai rerata populasi dari selisih ekspresi sesudah dikurangi sebelum. Hipotesis dua arah dapat ditulis:

$$
H_0:\mu_d=0
$$

$$
H_1:\mu_d\neq 0
$$

$H_0$ disebut **hipotesis nol**, sedangkan $H_1$ disebut **hipotesis alternatif**. Uji dua arah mencari perubahan ke arah mana pun; uji satu arah, misalnya $H_1:\mu_d>0$, hanya tepat jika arah tersebut ditentukan sebelum melihat hasil dan perubahan berlawanan tidak akan dihitung sebagai dukungan terhadap hipotesis itu.

Hipotesis statistik tidak identik dengan seluruh hipotesis biologis. Menemukan perubahan ekspresi, misalnya, belum membuktikan bahwa gen tersebut menyebabkan perubahan fenotipe.

### 2. Distribusi nol dan statistik uji

**Statistik uji** merangkum seberapa jauh data menyimpang dari keadaan yang diharapkan menurut $H_0$. Nilainya biasanya mempertimbangkan besar efek sekaligus ketidakpastian pengukuran.

Pada uji $t$ berpasangan, setiap pasangan menghasilkan selisih $d_i$. Statistik ujinya adalah:

$$
t=\frac{\bar d-0}{s_d/\sqrt n}
$$

Di sini, $\bar d$ adalah rerata selisih, $s_d$ adalah simpangan baku selisih, dan $n$ adalah jumlah pasangan independen. Penyebutnya merupakan estimasi *standard error* rerata selisih.

Di bawah $H_0$ dan asumsi uji yang sesuai, statistik tersebut mengikuti distribusi $t$ dengan derajat kebebasan $n-1$. Distribusi acuan inilah yang memungkinkan kita menilai apakah statistik yang diamati tergolong ekstrem.

### 3. Apa sebenarnya p-value?

**P-value** adalah probabilitas, dengan mengasumsikan $H_0$ dan model statistik yang digunakan berlaku, untuk memperoleh statistik uji yang setidaknya se-ekstrem statistik hasil pengamatan.

Untuk uji $t$ dua arah:

$$
p=P\left(|T|\geq |t_{\text{observasi}}|\mid H_0\right)
$$

P-value kecil menunjukkan bahwa data relatif tidak sesuai dengan model nol. Namun, ketidaksesuaian itu dapat muncul karena efek biologis, pelanggaran asumsi, bias, kesalahan pengukuran, atau kombinasi faktor-faktor tersebut.

**Miskonsepsi umum:** “Jika $p=0{,}03$, probabilitas bahwa $H_0$ benar adalah 3%.”

**Koreksi:** P-value menghitung probabilitas hasil data di bawah asumsi $H_0$, bukan probabilitas $H_0$ setelah data diamati. Menentukan probabilitas suatu hipotesis memerlukan kerangka tambahan, seperti model Bayesian dengan prior yang dinyatakan.

### 4. Taraf signifikansi dan keputusan

**Taraf signifikansi**, dilambangkan $\alpha$, adalah ambang keputusan yang ditetapkan sebelum analisis. Jika $\alpha=0{,}05$, aturan sederhana adalah menolak $H_0$ ketika $p\leq 0{,}05$.

Dalam pengulangan eksperimen yang memenuhi asumsi, prosedur yang terkalibrasi pada taraf tersebut mengendalikan peluang menolak $H_0$ yang benar hingga paling besar sekitar 5%. Ini bukan berarti setiap hasil signifikan memiliki peluang 5% untuk salah.

Jika $p>\alpha$, kesimpulannya adalah **gagal menolak $H_0$**, bukan “membuktikan $H_0$ benar”. Data mungkin memang menunjukkan efek kecil, tetapi mungkin pula belum cukup informatif untuk mendeteksi efek yang penting.

Nilai $p=0{,}049$ dan $p=0{,}051$ juga tidak mewakili dua keadaan biologis yang sangat berbeda. Karena itu, laporkan nilai p beserta estimasi efek dan ketidakpastiannya, bukan hanya label “signifikan” atau “tidak signifikan”.

### 5. Kesalahan tipe I, tipe II, dan power

**Kesalahan tipe I** terjadi ketika $H_0$ yang benar ditolak. **Kesalahan tipe II** terjadi ketika $H_0$ yang salah tidak ditolak.

Probabilitas kesalahan tipe II dilambangkan $\beta$, sedangkan **power** atau daya uji adalah $1-\beta$. Power harus dibicarakan terhadap besar efek tertentu: sebuah penelitian dapat memiliki power tinggi untuk efek besar tetapi rendah untuk efek kecil.

Power dipengaruhi oleh ukuran sampel, variasi data, besar efek, taraf signifikansi, dan rancangan penelitian. Menambah replikasi biologis biasanya memberikan informasi yang lebih relevan tentang variasi populasi daripada sekadar mengulang pengukuran teknis pada sampel yang sama.

### 6. Ukuran efek dan interval kepercayaan

P-value tidak mengukur besarnya efek. Perubahan ekspresi yang sangat kecil bisa menghasilkan p-value kecil jika sampelnya sangat besar, sementara perubahan besar dapat tidak signifikan jika ketidakpastiannya tinggi.

**Ukuran efek** menjelaskan besar perubahan, misalnya selisih rerata, *log2 fold change*, atau *odds ratio*. **Interval kepercayaan** menjelaskan ketelitian estimasi berdasarkan model dan prosedur yang digunakan.

Dalam interpretasi frequentist, prosedur interval kepercayaan 95% akan mencakup parameter sebenarnya pada 95% pengulangan penelitian dalam jangka panjang, jika asumsi terpenuhi. Untuk data yang sudah diamati, jangan langsung menafsirkannya sebagai probabilitas 95% bahwa parameter tetap berada di interval tersebut.

### 7. Rancangan dan asumsi menentukan uji

Pemilihan uji dimulai dari unit eksperimen, hubungan antarobservasi, dan jenis variabel. Data dari donor yang sama sebelum dan sesudah perlakuan adalah berpasangan; data dari dua kelompok donor yang berbeda biasanya tidak berpasangan.

Untuk uji $t$ berpasangan, normalitas yang relevan adalah distribusi **selisih**, bukan kewajiban agar kedua kelompok masing-masing normal. Independensi antarpasangan juga penting, terutama ketika ukuran sampel kecil.

Uji nonparametrik bukan berarti bebas asumsi. Misalnya, Wilcoxon signed-rank memiliki asumsi tentang distribusi selisih untuk interpretasi pergeseran lokasi yang lazim; uji permutasi pun memerlukan skema pertukaran label yang sesuai dengan rancangan.

### 8. Pengujian berganda

Dalam analisis genomik, ribuan gen sering diuji sekaligus. Jika 10.000 hipotesis nol semuanya benar dan setiap pengujian memiliki peluang positif palsu 0,05, jumlah positif palsu yang diharapkan adalah 500.

**Bonferroni** menggunakan ambang $\alpha/m$, dengan $m$ jumlah pengujian, untuk mengendalikan peluang membuat setidaknya satu kesalahan tipe I dalam satu keluarga pengujian. Pendekatan ini berguna ketika kesalahan positif palsu individual sangat mahal.

**Benjamini–Hochberg atau BH** mengendalikan *false discovery rate* atau FDR, yaitu nilai harapan proporsi penemuan palsu di antara seluruh penemuan, dengan syarat ketergantungan tertentu. FDR 5% tidak berarti setiap gen yang terpilih memiliki probabilitas 5% sebagai temuan palsu.

<a id="materi-3"></a>

## Tabel dan Diagram

### Ringkasan pemilihan pendekatan

| Pertanyaan dan rancangan | Pendekatan yang lazim | Hal penting |
|---|---|---|
| Rerata dua kelompok independen | Uji $t$ Welch | Independensi dan distribusi data perlu diperhatikan |
| Rerata sebelum–sesudah pada subjek sama | Uji $t$ berpasangan | Analisis selisih setiap pasangan |
| Hubungan dua variabel kontinu | Korelasi Pearson atau Spearman | Linearitas untuk Pearson; hubungan monoton untuk Spearman |
| Hubungan dua variabel kategori | Uji chi-kuadrat atau Fisher | Frekuensi harapan dan struktur tabel menentukan pilihan |
| Ekspresi diferensial dari hitungan RNA-seq | Model hitungan, misalnya binomial negatif | Perlu normalisasi dan pemodelan variasi biologis |

Tabel ini adalah titik awal, bukan aturan otomatis. Pengelompokan sampel, batch, kovariat, atau pengukuran berulang dapat memerlukan model yang lebih lengkap.

### Alur analisis

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Tentukan unit dan rancangan"]
    B --> C["Tetapkan H0, H1, dan alfa"]
    C --> D["Pilih model dan cek asumsi"]
    D --> E["Hitung efek, interval, dan p"]
    E --> F{"Banyak pengujian?"}
    F -->|Ya| G["Lakukan koreksi"]
    F -->|Tidak| H["Evaluasi bukti"]
    G --> H
    H --> I["Interpretasi biologis"]
    I --> J["Laporkan dan validasi"]
```

**Cara membaca diagram:** Alur dibaca dari atas ke bawah. Simpul persegi panjang menunjukkan tahap analisis, sedangkan simpul belah ketupat menunjukkan keputusan tentang pengujian berganda. Diagram ini menyederhanakan proses nyata: pemeriksaan kualitas dan diagnostik dapat mengharuskan peninjauan model, tetapi tidak boleh menjadi alasan mencoba berbagai analisis hanya untuk mendapatkan p-value kecil.

<a id="materi-4"></a>

## Contoh Konkret

### Input: ekspresi gen pada enam donor

Bayangkan enam donor independen diukur sebelum dan sesudah perlakuan. Untuk latihan, tersedia nilai ekspresi ternormalisasi pada skala log2 berikut; ini bukan hitungan mentah RNA-seq.

| Donor | Sebelum | Sesudah | Selisih |
|---|---:|---:|---:|
| D1 | 10 | 12 | 2 |
| D2 | 12 | 13 | 1 |
| D3 | 9 | 11 | 2 |
| D4 | 11 | 12 | 1 |
| D5 | 13 | 15 | 2 |
| D6 | 10 | 11 | 1 |

### Langkah analisis

Pertama, tetapkan $H_0:\mu_d=0$ dan $H_1:\mu_d\neq0$, dengan $\alpha=0{,}05$. Karena pengukuran berasal dari donor yang sama, gunakan uji berpasangan.

Kedua, periksa kualitas data, kesalahan pencatatan, pencilan, dan kewajaran model selisih. Sampel enam donor sangat kecil untuk menilai bentuk distribusi, sehingga hasil harus dipandang sebagai ilustrasi bersyarat pada asumsi uji.

Ketiga, hitung rerata selisih, statistik uji, p-value, dan interval kepercayaan:

```python
import numpy as np
from scipy import stats

sebelum = np.array([10, 12, 9, 11, 13, 10], dtype=float)
sesudah = np.array([12, 13, 11, 12, 15, 11], dtype=float)

selisih = sesudah - sebelum
hasil = stats.ttest_rel(sesudah, sebelum)

se = stats.sem(selisih)
batas = stats.t.ppf(0.975, df=len(selisih) - 1) * se
ci = (selisih.mean() - batas, selisih.mean() + batas)

print(f"Rerata selisih: {selisih.mean():.3f}")
print(f"t: {hasil.statistic:.3f}, p: {hasil.pvalue:.4f}")
print(f"CI 95%: ({ci[0]:.3f}, {ci[1]:.3f})")
```

### Hasil dan interpretasi biologis

Hasilnya adalah rerata selisih $1{,}5$ unit log2, statistik $t\approx6{,}708$, dan $p\approx0{,}0011$. Interval kepercayaan 95% untuk rerata selisih sekitar $[0{,}925;\ 2{,}075]$.

Dengan asumsi uji terpenuhi, hasil ini memberikan bukti terhadap hipotesis tidak adanya perubahan rerata. Selisih log2 sebesar $1{,}5$ berpadanan dengan faktor $2^{1{,}5}\approx2{,}83$, yang dapat dibaca sebagai estimasi rerata geometrik rasio sesudah terhadap sebelum jika nilai log2 berasal dari besaran positif yang sebanding.

Namun, hasil tersebut belum membuktikan mekanisme kerja perlakuan atau dampak fungsional gen. Jika gen ini dipilih setelah menyaring ribuan gen, analisis juga harus mempertimbangkan pengujian berganda dan proses seleksinya.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Ekspresi diferensial dan pengayaan fungsi

Pada RNA-seq, pengujian dilakukan setelah langkah seperti pemetaan, kuantifikasi, pemeriksaan kualitas, dan normalisasi. Hitungan mentah memiliki karakteristik yang tidak cocok diperlakukan begitu saja sebagai data kontinu untuk uji $t$ sederhana.

Analisis pengayaan fungsi juga menguji banyak kategori sekaligus. Hasilnya dipengaruhi oleh pilihan latar belakang gen, ketergantungan antarkategori, dan koreksi pengujian berganda.

### Replikasi biologis dan pseudoreplikasi

Banyak read dari satu sampel bukan berarti banyak individu independen. Demikian pula, ribuan sel dari satu donor tidak otomatis menjadi ribuan replikasi biologis untuk membandingkan populasi donor.

Memperlakukan observasi yang saling bergantung sebagai independen disebut **pseudoreplikasi**. Akibatnya, ketidakpastian dapat diremehkan dan p-value menjadi terlalu kecil.

### Pembelajaran mesin dan kebocoran data

Dalam analisis menggunakan scikit-learn atau deep learning, seleksi gen berdasarkan p-value harus dilakukan hanya pada data pelatihan dalam setiap pembagian validasi. Menyeleksi fitur menggunakan seluruh dataset sebelum validasi menyebabkan kebocoran informasi.

P-value juga tidak menggantikan evaluasi kemampuan prediksi. Model tetap perlu dinilai dengan metrik yang sesuai, validasi yang benar, dan bila memungkinkan dataset independen.

<a id="materi-6"></a>

## Ringkasan

- Uji hipotesis mengevaluasi data terhadap model nol, bukan membuktikan sebuah teori biologis.
- P-value adalah probabilitas hasil yang setidaknya se-ekstrem pengamatan dengan mengasumsikan model nol berlaku.
- Keputusan statistik harus disertai ukuran efek, interval kepercayaan, dan pemeriksaan asumsi.
- Gagal menolak $H_0$ tidak sama dengan membuktikan tidak ada efek.
- Rancangan eksperimen, unit biologis, dan pengujian berganda sangat menentukan validitas kesimpulan.
- Signifikansi statistik tidak otomatis berarti relevansi biologis atau hubungan sebab-akibat.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Peneliti mengukur ekspresi gen sebelum dan sesudah perlakuan pada delapan donor. Tuliskan $H_0$ dan $H_1$ dua arah serta jelaskan mengapa pengukuran tersebut berpasangan.
2. Sebuah analisis menghasilkan $p=0{,}08$ pada $\alpha=0{,}05$. Apa keputusan statistiknya, dan mengapa hasil ini tidak membuktikan bahwa efek biologis tidak ada?
3. Dua penelitian memperoleh ukuran efek yang sama, tetapi penelitian pertama memiliki interval kepercayaan jauh lebih sempit. Jelaskan apa yang berbeda tentang ketelitian estimasinya.
4. Jika 2.000 hipotesis nol semuanya benar dan setiap uji memiliki peluang positif palsu 0,05, berapa jumlah positif palsu yang diharapkan? Mengapa koreksi pengujian berganda diperlukan?
5. Seorang analis memilih gen dengan p-value terkecil menggunakan seluruh dataset, lalu menjalankan validasi silang model klasifikasi. Jelaskan masalah prosedurnya dan bagaimana memperbaikinya.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **OpenIntro Statistics** — pengantar inferensi statistik, uji hipotesis, dan interval kepercayaan.
- **Biostatistical Analysis**, Jerrold H. Zar — dasar biostatistika dan pemilihan metode analisis.
- **Dokumentasi SciPy, modul `scipy.stats`** — fungsi uji statistik, asumsi, dan contoh penggunaan Python.
- **Dokumentasi statsmodels, modul `statsmodels.stats.multitest`** — prosedur koreksi pengujian berganda.
- **Bioconductor: dokumentasi dan vignette DESeq2 serta edgeR** — penerapan model statistik untuk analisis ekspresi diferensial RNA-seq.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Mathematics/05-Hypothesis-Testing/main.py`

<details><summary>Contoh output</summary>

```text
1      4.20      5.40     +1.20
    2      5.10      5.90     +0.80
    3      3.80      5.30     +1.50
    4      6.00      5.70     -0.30
    5      4.70      5.80     +1.10
    6      5.50      6.10     +0.60
    7      4.00      5.40     +1.40
    8      4.90      5.80     +0.90

1. HIPOTESIS DAN ASUMSI
Pertanyaan: apakah ekspresi berubah setelah perlakuan?
Target: rerata perubahan populasi, mu_d.
H0 model simetris: distribusi selisih berpusat pada 0 (mu_d = 0).
H1: pusat distribusi selisih berbeda dari 0; uji dua arah.
Asumsi: donor independen dan selisih simetris di bawah H0.
Asumsi ini tidak otomatis benar hanya karena data berpasangan.
Taraf signifikansi ditetapkan sebelum analisis: alfa = 0.05.

2. UKURAN EFEK DAN KETIDAKPASTIAN
Jumlah pasangan independen : 8
Rerata perubahan           : +0.900 log2
Simpangan baku selisih     : 0.571
Standard error rerata      : 0.202
Rasio geometrik sesudah/sebelum: 1.866 kali
Interval bootstrap 95% untuk rerata perubahan: [0.500, 1.225] log2
Bootstrap: 8.000 resampling donor; seed tetap agar dapat diulang.
Interval ini perkiraan, bukan jaminan; n = 8 masih kecil.

3. STATISTIK UJI DAN DISTRIBUSI NOL
Statistik t berpasangan = rerata / SE = 4.460.
Jika selisih normal, acuan uji t adalah distribusi t(df=7).
Namun, p-value di bawah TIDAK dihitung dari distribusi t.
Di sini digunakan enumerasi eksak pembalikan tanda.
Statistiknya adalah nilai absolut jumlah selisih.
Jumlah pola tanda: 2^8 = 256; pola ekstrem: 4.
p-value dua arah = 4/256 = 0.015625.
Tidak ada galat Monte Carlo: semua pola tanda diperiksa.
Keeksakan tetap bergantung pada kebenaran model nol.

4. KEPUTUSAN DAN INTERPRETASI
Keputusan satu uji: tolak H0 pada alfa = 0,05.
Jika H0 dan asumsi berlaku, p-value adalah peluang statistik
setidaknya se-ekstrem hasil observasi, termasuk kedua arah.
p-value BUKAN probabilitas bahwa H0 benar.
Gagal menolak H0 juga bukan bukti bahwa tidak ada perubahan.
Signifikansi statistik tidak menjamin kepentingan biologis
atau membuktikan bahwa perlakuan menyebabkan perubahan.

5. PENGUJIAN BERGANDA
Andaikan gen ini termasuk 5 uji gen yang direncanakan.
p terkoreksi Bonferroni = min(1, 5 x p) = 0.078125.
Keputusan setelah koreksi: gagal menolak H0.
Koreksi ini tidak berarti lima gen benar-benar diuji di contoh ini.

6. BATASAN DAN PRAKTIK BAIK
- Tipe I: menolak H0 yang benar; alfa mengontrol risikonya
  dalam pengulangan prosedur, bila model dan rancangan sesuai.
- Tipe II: gagal menolak H0 yang salah; risikonya bergantung
  pa
```

</details>
