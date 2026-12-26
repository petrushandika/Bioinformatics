# RNA-seq & Analisis Ekspresi Gen Diferensial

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

> **Inti materi:** RNA-seq memungkinkan kita mengukur kelimpahan RNA dan mengidentifikasi perubahan ekspresi gen antarkondisi dengan mempertimbangkan variasi biologis serta ketidakpastian statistik.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menjelaskan alur RNA-seq dari perancangan eksperimen hingga interpretasi biologis.
- Membedakan hitungan baca, normalisasi, dan ukuran ekspresi seperti TPM.
- Menjelaskan model statistik untuk analisis ekspresi gen diferensial.
- Menafsirkan log2 fold change, *p-value*, dan *adjusted p-value* secara tepat.
- Menyusun analisis sederhana yang memperhatikan kualitas data, replikasi, dan faktor perancu.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa yang diukur oleh RNA-seq?

RNA sequencing atau RNA-seq adalah metode untuk mempelajari RNA melalui pembacaan sekuens. Dalam RNA-seq konvensional, RNA umumnya diubah menjadi DNA komplementer atau cDNA sebelum dibaca oleh instrumen sekuensing.

Materi ini berfokus pada **bulk RNA-seq**, yaitu pengukuran gabungan RNA dari banyak sel dalam satu sampel. Hasilnya mencerminkan campuran ekspresi berbagai jenis dan keadaan sel, bukan ekspresi setiap sel secara terpisah.

Jumlah fragmen yang berasal dari suatu gen memberikan informasi mengenai kelimpahan transkrip gen tersebut. Namun, hitungan juga dipengaruhi kedalaman sekuensing, panjang transkrip, komposisi pustaka, serta bias teknis.

Karena itu, RNA-seq standar terutama menghasilkan pengukuran **relatif**, bukan jumlah molekul absolut per sel. Analisis ekspresi gen diferensial menguji apakah kelimpahan relatif suatu gen berbeda antarkondisi setelah penyesuaian yang relevan.

### 2. Desain eksperimen menentukan kekuatan kesimpulan

**Replikasi biologis** berasal dari unit biologis independen, misalnya individu berbeda atau kultur yang dipersiapkan secara independen. Replikasi ini diperlukan untuk memperkirakan variasi biologis dan mendukung generalisasi hasil.

**Replikasi teknis** adalah pengukuran berulang terhadap bahan biologis yang sama. Menambah pembacaan dari sampel yang sama dapat meningkatkan ketelitian pengukuran, tetapi tidak menggantikan sampel biologis independen.

Metadata minimal mencakup identitas sampel, kondisi, dan faktor teknis penting seperti *batch*. Jika relevan, catat pula donor, jenis kelamin, waktu pengambilan, serta variabel klinis.

Randomisasi dan keseimbangan desain membantu mencegah perancuan. Apabila semua kontrol diproses pada batch pertama dan semua perlakuan pada batch kedua, pengaruh kondisi tidak dapat dipisahkan secara meyakinkan dari pengaruh batch.

Untuk desain berpasangan, misalnya jaringan sebelum dan sesudah perlakuan dari donor yang sama, identitas donor perlu masuk model. Jumlah sampel sebaiknya direncanakan berdasarkan variasi, besar efek yang diharapkan, dan kebutuhan daya statistik, bukan mengikuti satu angka universal.

### 3. Dari FASTQ menuju matriks ekspresi

Berkas **FASTQ** memuat sekuens hasil pembacaan beserta skor kualitas setiap basa. Pemeriksaan awal mencakup kualitas basa, sisa adaptor, distribusi panjang baca, dan indikasi kontaminasi.

Pembacaan kemudian dapat disejajarkan ke genom, misalnya menggunakan STAR atau HISAT2, lalu dihitung terhadap anotasi gen menggunakan featureCounts. Alternatifnya, Salmon dapat mengestimasi kelimpahan transkrip tanpa alur penyelarasan genom konvensional.

Referensi dan anotasi harus kompatibel: spesies, versi rakitan genom, serta versi anotasi perlu dicatat. Pengaturan *strandedness* juga harus sesuai dengan protokol pustaka karena kesalahan pengaturan dapat mengubah hitungan gen.

Hasil umum analisis tingkat gen adalah matriks dengan gen sebagai baris dan sampel sebagai kolom. Pembacaan yang cocok ke beberapa lokasi memerlukan penanganan khusus; jangan menganggap setiap pembacaan selalu dapat diberikan secara unik kepada satu gen.

### 4. Hitungan mentah, TPM, dan normalisasi

Hitungan mentah tidak langsung sebanding antarsampel. Sampel dengan lebih banyak fragmen yang dibaca cenderung menghasilkan hitungan lebih besar, meskipun keadaan biologisnya sama.

DESeq2 memperkirakan *size factor*, sedangkan edgeR menyediakan normalisasi seperti TMM. Keduanya mempertimbangkan bahwa perbedaan komposisi RNA dapat membuat penskalaan berdasarkan jumlah baca total saja menjadi tidak memadai.

TPM menyesuaikan panjang transkrip dan skala total kelimpahan. TPM berguna untuk pelaporan dan eksplorasi tertentu, tetapi tetap bersifat komposisional dan tidak menghilangkan seluruh bias perbandingan antarsampel.

**Miskonsepsi umum:** “TPM sudah dinormalisasi, sehingga dapat langsung digunakan sebagai input standar DESeq2.”  
**Koreksi:** alur standar DESeq2 menggunakan hitungan yang sesuai dengan modelnya, bukan TPM. Estimasi dari Salmon sebaiknya diimpor melalui alur yang didukung, misalnya menggunakan tximport, bukan dibulatkan sembarangan.

Untuk membandingkan gen yang sama antarkondisi, panjang gen biasanya tidak memerlukan koreksi langsung karena relatif tetap. Namun, perubahan penggunaan isoform dapat mengubah panjang efektif, sehingga pendekatan kuantifikasi dan impor data tetap penting.

### 5. Model statistik ekspresi gen diferensial

Hitungan RNA-seq biasanya menunjukkan **overdispersi**: variansnya lebih besar daripada rata-ratanya. Oleh sebab itu, DESeq2 dan edgeR menggunakan pendekatan berbasis distribusi binomial negatif.

Untuk gen $g$ pada sampel $j$, model sederhana dapat ditulis:

$$
K_{gj} \sim \operatorname{NB}(\mu_{gj}, \alpha_g)
$$

$$
\operatorname{Var}(K_{gj})=\mu_{gj}+\alpha_g\mu_{gj}^{2}
$$

Di sini, $\mu_{gj}$ adalah rata-rata hitungan yang diharapkan dan $\alpha_g$ adalah parameter dispersi. Dispersi merepresentasikan variasi tambahan di luar variasi Poisson.

Hubungan dengan kondisi dan kovariat dapat dinyatakan sebagai:

$$
\log(\mu_{gj})=\log(s_j)+\beta_{g0}
+\beta_{g1}x_j+\beta_{g2}b_j
$$

$s_j$ adalah faktor ukuran sampel, $x_j$ menunjukkan kondisi, dan $b_j$ mewakili batch dalam contoh dua batch. Suku $\log(s_j)$ merupakan *offset*, sedangkan koefisien lainnya memperkirakan hubungan ekspresi dengan variabel desain.

Perangkat lunak meminjam informasi lintas gen untuk menstabilkan estimasi dispersi. Ini berguna ketika replikasi terbatas, tetapi tidak menghapus kebutuhan replikasi atau memperbaiki desain yang terkonfounded sempurna.

### 6. Besar efek, signifikansi, dan multiple testing

Ukuran perubahan yang lazim adalah **log2 fold change**:

$$
\operatorname{log2FC}
=\log_2\left(\frac{\text{ekspresi kondisi perlakuan}}
{\text{ekspresi kondisi kontrol}}\right)
$$

Nilai $+1$ berarti sekitar dua kali lebih tinggi, sedangkan $-1$ berarti sekitar setengahnya. Arah perubahan selalu bergantung pada urutan kontras; pada model statistik, estimasinya tidak harus identik dengan rasio sederhana dua rata-rata.

Ribuan gen diuji secara bersamaan, sehingga *p-value* perlu dikoreksi untuk multiple testing. Prosedur Benjamini–Hochberg lazim digunakan untuk mengendalikan *false discovery rate* atau FDR.

Ambang `padj < 0.05` tidak berarti setiap gen terpilih memiliki peluang 95% untuk benar. Dalam kondisi asumsi prosedurnya terpenuhi, pengendalian FDR menargetkan proporsi penemuan palsu yang diharapkan di antara penemuan yang dilaporkan.

Besar efek dan signifikansi harus dibaca bersama. *Shrinkage* log2FC membantu menstabilkan estimasi efek yang tidak pasti, terutama pada gen dengan informasi rendah; ini berguna untuk pemeringkatan dan visualisasi.

### 7. Kontrol kualitas setelah kuantifikasi

PCA dan pengelompokan sampel membantu mendeteksi pola batch, sampel menyimpang, atau kemungkinan pertukaran label. Untuk eksplorasi tersebut, gunakan transformasi yang sesuai seperti VST, bukan langsung hitungan mentah.

Gen dengan hitungan sangat rendah membawa sedikit informasi dan dapat disaring menggunakan aturan yang ditetapkan secara transparan. Penyaringan ini berbeda dari *independent filtering* yang dapat dilakukan DESeq2 berdasarkan kelimpahan rata-rata.

Nilai `padj` yang tidak tersedia perlu diperiksa penyebabnya, misalnya penyaringan atau penanganan pencilan. Jangan menggantinya dengan nol atau menganggapnya sebagai bukti signifikansi.

<a id="materi-3"></a>

## Tabel dan Diagram

### Ringkasan objek analisis

| Objek | Isi | Kegunaan utama | Catatan |
|---|---|---|---|
| FASTQ | Sekuens dan kualitas basa | QC dan kuantifikasi | Belum berupa ekspresi gen |
| BAM | Pembacaan yang disejajarkan | Pemeriksaan pemetaan dan penghitungan | Harus sesuai referensi |
| Matriks hitungan | Gen × sampel | Analisis berbasis hitungan | Perlu metadata yang cocok |
| TPM | Kelimpahan relatif terskala | Pelaporan dan eksplorasi tertentu | Bukan input standar DESeq2 |
| Matriks VST | Data yang ditransformasi | PCA dan pengelompokan | Bukan pengganti hitungan untuk pengujian |
| Tabel diferensial | Efek dan statistik uji | Seleksi serta interpretasi gen | Baca efek dan ketidakpastian bersama |

### Alur kerja utama

```mermaid
flowchart TD
    A[Desain dan metadata] --> B[RNA dan pustaka]
    B --> C[Sekuensing FASTQ]
    C --> D[QC pembacaan]
    D --> E[Pemetaan atau kuantifikasi]
    E --> F[Matriks tingkat gen]
    F --> G[QC sampel dan penyaringan]
    A --> H[Model desain]
    G --> I[Normalisasi dan estimasi dispersi]
    H --> J[Uji kontras]
    I --> J
    J --> K[Koreksi multiple testing]
    K --> L[Efek dan interpretasi biologis]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dari perencanaan menuju interpretasi. Simpul menunjukkan tahapan atau objek analisis, sedangkan cabang metadata menegaskan bahwa desain menentukan pengujian statistik. Diagram menyederhanakan proses: dalam praktik, temuan QC dapat mengharuskan pemeriksaan ulang sampel, anotasi, atau kuantifikasi.

<a id="materi-4"></a>

## Contoh Konkret

### Input dan pertanyaan biologis

Misalkan kita meneliti respons sel terhadap perlakuan yang diduga memicu stres oksidatif. Tersedia delapan kultur independen: empat kontrol dan empat perlakuan, dengan setiap kondisi terwakili pada kedua batch.

Input analisis adalah `counts.csv`, berisi hitungan gen dari featureCounts, dan `metadata.csv`, berisi kolom `sample`, `batch`, serta `condition`. Angka dan hasil di bawah merupakan **ilustrasi pembelajaran**, bukan hasil eksperimen nyata.

### Langkah 1: Memeriksa kesesuaian data

Python dapat digunakan untuk pemeriksaan awal sebelum analisis statistik:

```python
import pandas as pd

counts = pd.read_csv("counts.csv", index_col=0)
meta = pd.read_csv("metadata.csv").set_index("sample")

assert counts.index.is_unique
assert counts.columns.is_unique and meta.index.is_unique
assert set(counts.columns) == set(meta.index)
meta = meta.loc[counts.columns]

assert not counts.isna().any().any()
assert not meta[["batch", "condition"]].isna().any().any()
assert (counts >= 0).all().all()
assert (counts % 1 == 0).all().all()

print(meta.groupby(["batch", "condition"]).size())
```

Pemeriksaan ini mencegah ketidakcocokan urutan sampel dan mendeteksi input yang tidak sesuai untuk contoh berbasis hitungan bulat. Ini belum menggantikan QC sekuens, pemetaan, atau pemeriksaan identitas sampel.

### Langkah 2: Memodelkan kondisi sambil menyesuaikan batch

Berikut potongan R menggunakan DESeq2:

```r
library(DESeq2)

cts <- as.matrix(read.csv("counts.csv", row.names = 1,
                          check.names = FALSE))
meta <- read.csv("metadata.csv", row.names = 1)
meta <- meta[colnames(cts), , drop = FALSE]

meta$batch <- factor(meta$batch)
meta$condition <- factor(meta$condition,
                         levels = c("kontrol", "perlakuan"))

dds <- DESeqDataSetFromMatrix(
  countData = cts,
  colData = meta,
  design = ~ batch + condition
)

keep <- rowSums(counts(dds) >= 10) >= 4
dds <- dds[keep, ]
dds <- DESeq(dds)

res <- results(
  dds,
  contrast = c("condition", "perlakuan", "kontrol"),
  alpha = 0.05
)

res <- res[order(res$padj), ]
head(res)
```

Aturan minimal 10 hitungan pada empat sampel hanyalah pilihan ilustratif untuk desain ini, bukan standar universal. PCA, pemeriksaan pencilan, dan diagnostik model tetap perlu dilakukan sebelum menarik kesimpulan.

### Langkah 3: Membaca hasil

Contoh tabel berikut menunjukkan cara interpretasi; nilainya tidak dihitung dari kode di atas.

| Gen | log2FC | `padj` | Interpretasi awal |
|---|---:|---:|---|
| HMOX1 | 1,8 | 0,002 | Kelimpahan relatif meningkat |
| NQO1 | 1,1 | 0,014 | Kelimpahan relatif meningkat |
| ACTB | 0,1 | 0,740 | Belum ada bukti perbedaan pada analisis ini |

Peningkatan HMOX1 dan NQO1 konsisten dengan kemungkinan respons terhadap stres oksidatif. Namun, dua gen saja belum cukup untuk menyimpulkan aktivasi seluruh jalur atau mekanisme kausal tertentu.

Tidak signifikannya ACTB juga bukan bukti bahwa ekspresinya pasti identik. Kesimpulan perlu mempertimbangkan ketidakpastian, daya statistik, serta validasi biologis; ACTB tidak otomatis menjadi gen referensi yang stabil.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

RNA-seq menghubungkan database biologis, pengolahan sekuens, dan inferensi statistik. NCBI serta Ensembl menyediakan referensi dan anotasi; versi sumber perlu dicatat agar hasil dapat direproduksi.

Pemetaan ID gen ke simbol atau protein membantu interpretasi melalui UniProt. Hubungannya tidak selalu satu-ke-satu karena isoform, perubahan anotasi, dan simbol yang tidak unik.

Analisis pengayaan dapat menilai apakah kelompok gen tertentu lebih banyak muncul daripada yang diharapkan. Untuk analisis *over-representation*, latar belakang sebaiknya berasal dari gen yang relevan dan dapat diuji, bukan otomatis seluruh gen dalam genom.

Data RNA juga tidak langsung mengukur protein, aktivitas enzim, atau struktur protein. Integrasi dengan proteomik, informasi PDB, atau prediksi struktur dapat memperluas interpretasi, tetapi memerlukan bukti tambahan.

Dalam jaringan campuran, perubahan ekspresi bulk dapat disebabkan perubahan komposisi sel. Karena itu, perubahan sinyal tidak selalu berarti regulasi gen berubah di dalam jenis sel yang sama.

<a id="materi-6"></a>

## Ringkasan

- RNA-seq mengukur kelimpahan RNA secara relatif melalui pembacaan sekuens.
- Replikasi biologis dan desain yang tidak terkonfounded merupakan dasar analisis yang dapat dipercaya.
- Model binomial negatif mengakomodasi overdispersi pada hitungan.
- Normalisasi, penyesuaian kovariat, dan koreksi multiple testing menangani persoalan yang berbeda.
- Interpretasi harus menggabungkan besar efek, ketidakpastian, kualitas data, dan konteks biologis.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Mengapa pengurutan lebih dalam pada satu sampel tidak dapat menggantikan replikasi biologis?
2. Apa masalah desain jika semua kontrol berada pada batch pertama dan semua perlakuan pada batch kedua?
3. Mengapa TPM tidak digunakan sebagai input standar DESeq2, dan apa fungsi *size factor*?
4. Sebuah gen memiliki log2FC sebesar $-2$ dan `padj = 0.01`. Bagaimana interpretasinya jika kontrasnya adalah perlakuan terhadap kontrol?
5. Dua gen terkait stres oksidatif meningkat signifikan. Analisis dan bukti tambahan apa yang diperlukan sebelum menyimpulkan perubahan proses biologis?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi dan vignette DESeq2 di Bioconductor:** desain eksperimen, estimasi dispersi, kontras, dan interpretasi hasil.
- **edgeR User’s Guide:** normalisasi TMM dan analisis diferensial berbasis hitungan.
- **Dokumentasi Salmon dan tximport:** kuantifikasi transkrip serta impor untuk analisis tingkat gen.
- **Dokumentasi FastQC dan MultiQC:** pemeriksaan serta peringkasan kualitas data.
- **NCBI GEO dan SRA:** data ekspresi, metadata eksperimen, dan pembacaan sekuensing untuk latihan.
- **Ensembl:** anotasi gen, transkrip, pengenal stabil, dan versi referensi.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/11-RNA-Seq-Differential-Expression/main.py`

<details><summary>Contoh output</summary>

```text
0.897
P2       Perlakuan   A          2712     12    1.036
P3       Perlakuan   A          2266     13    0.872
P4       Perlakuan   B          2931     12    1.121
P5       Perlakuan   B          2656     13    1.019
P6       Perlakuan   B          2821     12    1.077
*Total hanya untuk panel gen sintetis, bukan seluruh pustaka.
Setiap batch seimbang; replikasi teknis tidak mengganti replikasi biologis.
QC nyata juga memeriksa kualitas basa, adaptor, dan kontaminasi.

2. Hitungan, normalisasi, dan TPM: contoh sampel K1
Gen               Mentah    Normal         TPM
Stabil_1             101    106.69    60615.99
Stabil_2             205    216.56    68351.36
Respons_A             42     44.37    19389.73
Jumlah TPM K1: 1,000,000
TPM menyesuaikan panjang dan komposisi; bukan input uji pada demo ini.
Normalisasi median-rasio menyesuaikan skala, bukan panjang gen.

3. Ekspresi diferensial
Filter: >=10 fragmen pada >=6 sampel; 12 gen diuji.
Uji dua sisi: 400 permutasi label di dalam batch.
Statistik uji: selisih rerata log2(hitungan normal + 0,5).
log2FC tabel: log2 rasio rerata hitungan normal dengan pseudocount.
Gen                log2FC    p-value   BH adj.p    Ringkasan
Respons_A           2.098     0.0050     0.0150         Naik
Represi_A          -2.002     0.0050     0.0150        Turun
Respons_B           1.742     0.0050     0.0150         Naik
Represi_B          -1.644     0.0050     0.0150        Turun
Stabil_6            0.005     0.2200     0.5280            -
Stabil_7           -0.003     0.2650     0.5300            -
Stabil_1            0.007     0.6450     0.8945            -
Stabil_3            0.003     0.7550     0.8945            -
Stabil_8            0.003     0.6400     0.8945            -
Stabil_5            0.002     0.8200     0.8945            -
Stabil_2            0.002     0.7850     0.8945            -
Stabil_4           -0.001     0.9150     0.9150            -

4. Interpretasi dan batasan
- Naik/turun: BH adjusted p <=0,05 DAN |log2FC| >=1.
- log2FC +1 berarti sekitar 2 kali; -1 berarti sekitar setengah.
- p-value bukan peluang bahwa hipotesis nol benar.
- BH mengendalikan FDR di antara penolakan, dengan asumsi yang sesuai;
  adjusted p bukan peluang bahwa satu gen tertentu adalah positif palsu.
- Uji permutasi memerlukan pertukaran label yang sah dalam tiap batch.
  Faktor normalisasi dianggap tetap; demo ini bukan model lengkap RNA-seq.
- Analisis baku memodelkan hitungan dengan binomial negatif:
  Var(Y) = mu + alpha * mu^2,
```

</details>
