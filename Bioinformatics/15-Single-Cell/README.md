# Analisis Single-cell RNA-seq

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

> **Inti materi:** Analisis single-cell RNA-seq memungkinkan kita mempelajari keragaman tipe dan keadaan sel yang dapat tersembunyi ketika ekspresi gen dirata-ratakan pada tingkat jaringan.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menjelaskan prinsip pengukuran ekspresi gen pada sel tunggal, termasuk barcode sel, *unique molecular identifier* (UMI), dan matriks hitungan.
- Menyusun alur analisis dari pemeriksaan kualitas hingga pengelompokan dan anotasi tipe sel.
- Menilai pengaruh *doublet*, RNA lingkungan, kedalaman sekuensing, dan efek batch terhadap interpretasi.
- Memilih pendekatan ekspresi diferensial yang mempertimbangkan replikasi biologis dan pengujian berganda.
- Menafsirkan hasil secara biologis tanpa menyamakan klaster, visualisasi, atau pseudotime dengan bukti yang lebih kuat daripada data.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa yang diukur oleh scRNA-seq?

*Single-cell RNA sequencing* atau scRNA-seq mengukur RNA dari banyak sel secara terpisah. Berbeda dengan *bulk RNA-seq*, yang menghasilkan profil rata-rata suatu sampel, scRNA-seq mempertahankan informasi mengenai sel asal transkrip.

Dua pertanyaan utama biasanya diajukan: “Sel apa saja yang terdapat dalam sampel?” dan “Bagaimana keadaan molekuler setiap kelompok sel berubah?” Pertanyaan pertama berkaitan dengan komposisi tipe sel, sedangkan pertanyaan kedua berkaitan dengan respons, aktivasi, diferensiasi, atau penyakit.

Pada metode berbasis droplet, sel dan reagen berbarcode ditempatkan dalam kompartemen kecil. Barcode sel menghubungkan pembacaan dengan sel asal, sedangkan UMI membantu mengenali pembacaan yang berasal dari molekul RNA yang sama.

UMI memungkinkan deduplikasi molekuler, tetapi bukan penghitungan seluruh RNA yang benar-benar ada di dalam sel. Tidak semua molekul berhasil ditangkap, sehingga hasilnya tetap merupakan pengukuran parsial yang dipengaruhi efisiensi penangkapan dan kedalaman sekuensing.

### 2. Matriks ekspresi dan metadata

Hasil utama prapemrosesan adalah matriks hitungan gen–sel. Dalam notasi berikut, gen menjadi baris dan sel menjadi kolom:

$$
X_{gc} = \text{jumlah UMI yang diamati untuk gen } g \text{ pada sel } c.
$$

Orientasi penyimpanan dapat berbeda menurut perangkat lunak. AnnData yang digunakan Scanpy, misalnya, menyimpan observasi atau sel sebagai baris dan gen sebagai kolom.

Metadata sama pentingnya dengan matriks ekspresi. Informasi donor, kondisi, jaringan, waktu pengambilan, batch preparasi, dan identitas sampel harus dipertahankan agar variasi biologis tidak tertukar dengan variasi teknis.

Matriks biasanya bersifat *sparse*, yaitu sebagian besar elemennya nol. Nilai nol dapat berarti gen tidak diekspresikan atau transkripnya tidak terdeteksi; kedua kemungkinan tersebut tidak selalu dapat dibedakan dari satu pengamatan.

### 3. Rancangan eksperimen dan unit replikasi

Ribuan sel dari satu donor bukan ribuan replikasi biologis independen. Sel dari donor yang sama berbagi latar genetik, paparan, kondisi pengambilan sampel, dan proses preparasi.

Untuk membandingkan kondisi, replikasi umumnya berada pada tingkat donor atau unit eksperimen yang diberi perlakuan secara independen. Menganggap semua sel sebagai replikasi independen dapat menghasilkan *pseudoreplikasi*, galat baku yang terlalu kecil, dan hasil yang tampak terlalu signifikan.

Batch juga perlu direncanakan sejak awal. Jika semua sampel kontrol diproses pada satu batch dan semua sampel perlakuan pada batch lain, efek kondisi dan batch menjadi terkonfounded; koreksi komputasional tidak dapat menjamin pemisahan keduanya.

### 4. Kontrol kualitas: lebih dari membuang sel buruk

Indikator kualitas yang umum adalah jumlah UMI, jumlah gen terdeteksi, dan persentase hitungan yang berasal dari gen mitokondria. Sel dengan sedikit gen terdeteksi dapat merupakan sel rusak atau droplet dengan sedikit materi biologis.

Persentase mitokondria yang tinggi dapat berkaitan dengan kerusakan sel, tetapi juga dipengaruhi tipe sel dan keadaan biologis. Karena itu, ambang penyaringan harus ditentukan berdasarkan distribusi data, jaringan, dan protokol, bukan disalin sebagai aturan universal.

Dua sumber gangguan penting perlu dibedakan:

- **Doublet:** dua sel tertangkap bersama dan terukur sebagai satu profil. Koekspresi penanda dari garis keturunan berbeda dapat menjadi petunjuk, tetapi tidak selalu membuktikan doublet.
- **RNA lingkungan (*ambient RNA*):** RNA bebas dari sel yang pecah ikut terukur dalam droplet lain. Hal ini dapat membuat suatu gen tampak diekspresikan lemah pada banyak tipe sel.

*Cell calling*, deteksi doublet, dan evaluasi RNA lingkungan saling melengkapi. Hasil penyaringan sebaiknya diperiksa per sampel agar satu sampel tidak terbuang secara tidak proporsional tanpa alasan biologis atau teknis yang jelas.

### 5. Normalisasi, pemilihan fitur, dan reduksi dimensi

Jumlah UMI antar sel berbeda karena faktor teknis maupun biologis. Normalisasi berbasis ukuran pustaka menyesuaikan jumlah hitungan per sel ke suatu skala acuan:

$$
\widetilde{X}_{gc}
=
\frac{X_{gc}}{\sum_h X_{hc}}\,s,
$$

dengan $s$ sebagai faktor skala. Transformasi $\log(1+\widetilde{X}_{gc})$ kemudian sering digunakan untuk eksplorasi dan reduksi dimensi.

Normalisasi ini menghasilkan ukuran relatif, bukan jumlah RNA absolut per sel. Perubahan besar pada total RNA seluler dapat sulit dipisahkan dari perubahan efisiensi penangkapan tanpa informasi tambahan.

Gen sangat bervariasi atau *highly variable genes* dipilih untuk menonjolkan struktur biologis yang informatif. PCA merangkum variasi tersebut, lalu graf tetangga terdekat dibangun berdasarkan representasi berdimensi lebih rendah.

Tidak semua variasi perlu dihilangkan. Efek siklus sel, misalnya, dapat menjadi pengganggu pada studi identitas sel, tetapi justru merupakan sinyal utama pada studi proliferasi.

### 6. Clustering, UMAP, dan anotasi

Algoritme seperti Leiden mengelompokkan sel berdasarkan hubungan pada graf tetangga. Parameter resolusi memengaruhi tingkat pemisahan: resolusi lebih tinggi cenderung menghasilkan lebih banyak klaster, tetapi bukan berarti lebih benar secara biologis.

UMAP membantu menampilkan struktur data dalam dua dimensi. Jarak global, ukuran pulau, dan orientasi visual tidak boleh dibaca sebagai ukuran kuantitatif langsung tentang hubungan biologis.

Anotasi tipe sel sebaiknya memakai kombinasi penanda, bukan satu gen. Sebagai contoh, ekspresi **CD3D** dan **CD3E** mendukung identitas sel T, sedangkan **MS4A1** dan **CD79A** mendukung identitas sel B, dengan tetap mempertimbangkan konteks jaringan.

**Miskonsepsi umum:** setiap klaster pasti merupakan satu tipe sel yang berbeda. **Koreksi:** klaster juga dapat merefleksikan aktivasi, siklus sel, batch, kualitas rendah, atau doublet; satu tipe sel pun dapat terbagi menjadi beberapa klaster keadaan.

### 7. Integrasi dan analisis ekspresi diferensial

Integrasi bertujuan memperoleh representasi bersama ketika data berasal dari beberapa sampel atau batch. Integrasi yang terlalu agresif dapat menghapus perbedaan biologis nyata, sedangkan integrasi yang kurang memadai dapat mempertahankan pemisahan teknis.

Evaluasi tidak cukup dilakukan dengan melihat apakah semua sampel bercampur pada UMAP. Tipe sel yang memang hanya terdapat pada kondisi tertentu tidak harus dipaksa bercampur dengan populasi lain.

Untuk membandingkan ekspresi antar kondisi dalam tipe sel yang sama, pendekatan **pseudobulk** sering menjadi pilihan yang kuat. Hitungan mentah dijumlahkan untuk setiap kombinasi donor dan tipe sel:

$$
Y_{gdk}
=
\sum_{c \in C_{dk}} X_{gc},
$$

dengan $C_{dk}$ sebagai kumpulan sel dari donor $d$ dan tipe sel $k$. Matriks agregat kemudian dianalisis menggunakan metode RNA-seq berbasis hitungan, dengan desain yang sesuai.

Data terintegrasi atau nilai yang sudah diskalakan tidak boleh langsung dianggap sebagai hitungan mentah untuk model tersebut. Koreksi FDR tetap diperlukan, dan perubahan ekspresi sebaiknya dinilai bersama ukuran efek, ketidakpastian, serta konsistensi antar donor.

### 8. Komposisi sel, lintasan, dan batas inferensi

Perubahan proporsi tipe sel berbeda dari perubahan ekspresi di dalam tipe sel. Kenaikan sinyal gen inflamasi pada jaringan, misalnya, dapat terjadi karena lebih banyak sel imun, aktivasi sel yang sudah ada, atau keduanya.

Proporsi hasil scRNA-seq juga bukan pengukuran sempurna proporsi jaringan. Disosiasi dan penangkapan dapat lebih efisien untuk sebagian tipe sel daripada tipe lainnya.

Analisis lintasan menyusun sel berdasarkan kontinuitas keadaan transkriptom, sering disebut pseudotime. Pseudotime bukan waktu nyata dan tidak membuktikan hubungan leluhur–keturunan tanpa dukungan eksperimen atau informasi tambahan.

<a id="materi-3"></a>

## Tabel dan Diagram

| Tahap | Input utama | Hasil | Hal yang perlu diwaspadai |
|---|---|---|---|
| Prapemrosesan | FASTQ dan anotasi referensi | Matriks hitungan | Barcode, pemetaan, dan anotasi tidak sesuai |
| Kontrol kualitas | Hitungan dan metadata | Sel yang layak dianalisis | Ambang terlalu ketat atau bias antarsampel |
| Normalisasi | Matriks tersaring | Ekspresi ternormalisasi | Hilangnya informasi perubahan RNA total |
| PCA dan graf tetangga | Fitur terpilih | Representasi dan graf | Variasi teknis mendominasi |
| Clustering dan anotasi | Graf dan penanda | Kelompok berlabel | Klaster dianggap otomatis sebagai tipe sel |
| Pseudobulk | Hitungan mentah dan label sel | Hitungan donor–tipe sel | Replikasi tidak cukup |
| Interpretasi | Gen diferensial dan komposisi | Hipotesis biologis | Asosiasi dianggap sebagai sebab-akibat |

```mermaid
flowchart TD
    A[Desain dan metadata] --> B[FASTQ dan referensi]
    B --> C[Hitungan gen per sel]
    C --> D[Kontrol kualitas]
    D --> E[Normalisasi dan fitur]
    E --> F[PCA dan graf tetangga]
    F --> G[Clustering dan anotasi]
    G --> H[Evaluasi komposisi sel]
    G --> I[Agregasi donor dan tipe sel]
    D --> J[Simpan hitungan mentah]
    J --> I
    I --> K[Ekspresi diferensial]
    K --> L[FDR dan analisis jalur]
    H --> M[Interpretasi biologis]
    L --> M
```

**Cara membaca diagram:** alur bergerak dari atas ke bawah; setiap simpul mewakili tahap analisis atau hasil antara. Cabang hitungan mentah menunjukkan bahwa pseudobulk menggunakan hitungan asli dari sel yang lolos seleksi, bukan nilai hasil normalisasi. Diagram menyederhanakan proses yang sebenarnya iteratif dan tidak menampilkan semua pilihan integrasi, validasi, atau analisis lintasan.

<a id="materi-4"></a>

## Contoh Konkret

### Pertanyaan dan input

Bayangkan studi hipotetis sel mononuklear darah tepi dari empat donor kontrol dan empat donor dengan kondisi inflamasi. Tujuannya adalah membedakan perubahan komposisi sel dari perubahan ekspresi dalam monosit.

Input mencakup matriks UMI, identitas gen dan barcode, serta metadata donor, kondisi, dan batch. Angka donor di sini hanya ilustrasi rancangan, bukan jaminan bahwa ukuran sampel tersebut memiliki daya statistik memadai.

### Langkah analisis

Pertama, periksa kualitas per sampel, lakukan penyaringan yang sesuai, serta evaluasi doublet dan RNA lingkungan. Berikut potongan kode eksplorasi menggunakan Scanpy untuk data manusia dengan simbol gen standar:

```python
import scanpy as sc

adata = sc.read_10x_mtx("data/filtered_feature_bc_matrix/",
                       var_names="gene_symbols")
adata.var_names_make_unique()
adata.var["mt"] = adata.var_names.str.startswith("MT-")

sc.pp.calculate_qc_metrics(
    adata, qc_vars=["mt"], percent_top=None, inplace=True
)

# Ambang berikut hanya ilustrasi; tentukan dari distribusi data.
keep = (
    (adata.obs["n_genes_by_counts"] >= 200)
    & (adata.obs["pct_counts_mt"] < 20)
)
adata = adata[keep].copy()
adata.layers["counts"] = adata.X.copy()

sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
sc.pp.highly_variable_genes(adata, n_top_genes=2000)
sc.pp.pca(adata, n_comps=30, mask_var="highly_variable")
sc.pp.neighbors(adata, n_pcs=30)
sc.tl.umap(adata)
sc.tl.leiden(adata, key_added="cluster")
```

Kode ini mengasumsikan dependensi Scanpy yang diperlukan tersedia dan menunjukkan alur dasar, bukan pipeline produksi lengkap. Identifikasi mitokondria harus disesuaikan jika nama gen berupa ID Ensembl atau organisme yang dianalisis berbeda.

Selanjutnya, anotasi kelompok sel memakai beberapa penanda dan periksa konsistensinya antar donor. Setelah monosit teridentifikasi, jumlahkan hitungan pada `layers["counts"]` per donor, kemudian analisis dengan model pseudobulk yang memasukkan kondisi dan kovariat relevan.

Untuk pengayaan jalur, gunakan daftar gen teruji atau peringkat statistik yang sesuai dengan metode. Pada analisis berbasis daftar, latar belakang sebaiknya gen yang memang memenuhi syarat pengujian, bukan otomatis seluruh gen dalam genom.

### Hasil dan interpretasi

Misalkan analisis hipotetis menunjukkan proporsi monosit meningkat, sementara sejumlah gen respons inflamasi juga meningkat dalam pseudobulk monosit setelah koreksi FDR. Kedua temuan mendukung adanya perubahan komposisi sekaligus perubahan keadaan transkriptom monosit.

Namun, hasil tersebut belum membuktikan bahwa monosit menyebabkan kondisi inflamasi. Validasi dapat mencakup kohort independen, pengukuran protein dengan sitometri alir, atau eksperimen fungsional yang sesuai.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

scRNA-seq menggabungkan pengolahan sekuens, statistika, pembelajaran mesin, dan pengetahuan biologis. PCA dan clustering yang telah dipelajari digunakan kembali, tetapi kini harus mempertimbangkan sparsitas, variasi kedalaman, dan struktur sel yang bersarang dalam donor.

Pengetahuan RNA-seq diferensial menjadi dasar pseudobulk, sedangkan pengujian berganda menentukan bagaimana bukti statistik dilaporkan. Gene Ontology dan analisis jalur membantu merangkum perubahan, tetapi tidak menggantikan pemeriksaan gen penyusunnya.

Kualitas genom referensi dan anotasi memengaruhi pemetaan serta penghitungan gen, menghubungkan topik ini dengan genome assembly. Variant calling dari data scRNA-seq memerlukan kehati-hatian tambahan karena cakupan tidak merata dan bergantung pada ekspresi; matriks ekspresi standar bukan pengganti data genotipe.

Reproduksibilitas memerlukan pencatatan versi referensi, perangkat lunak, parameter, seed acak, serta keputusan penyaringan. Metadata donor dan data manusia juga harus dikelola sesuai persetujuan penggunaan dan perlindungan privasi.

<a id="materi-6"></a>

## Ringkasan

- scRNA-seq memisahkan informasi komposisi tipe sel dan keadaan ekspresi yang bercampur dalam bulk RNA-seq.
- Kontrol kualitas harus mempertimbangkan konteks biologis, doublet, RNA lingkungan, dan perbedaan antarsampel.
- Normalisasi, PCA, graf tetangga, dan clustering membantu eksplorasi, tetapi tidak otomatis menghasilkan identitas biologis.
- Perbandingan kondisi harus memperhitungkan donor sebagai unit replikasi; pseudobulk memanfaatkan kerangka analisis RNA-seq berbasis hitungan.
- Integrasi, UMAP, dan pseudotime memiliki batas interpretasi yang perlu dinyatakan secara eksplisit.
- Kesimpulan kuat memerlukan ukuran efek, FDR, konsistensi antar donor, dan validasi yang sesuai.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan fungsi barcode sel dan UMI. Mengapa jumlah UMI bukan jumlah absolut seluruh molekul RNA dalam sel?
2. Dua sampel memiliki distribusi persentase mitokondria yang berbeda. Informasi apa yang perlu diperiksa sebelum menetapkan ambang penyaringan?
3. Sebuah klaster mengekspresikan penanda sel T dan monosit. Sebutkan beberapa penjelasan yang mungkin dan cara mengevaluasinya.
4. Mengapa membandingkan ribuan sel dari satu donor kontrol dengan ribuan sel dari satu donor kasus tidak setara dengan memiliki ribuan replikasi biologis?
5. UMAP memisahkan kontrol dan perlakuan, tetapi kondisi sepenuhnya berimpit dengan batch. Kesimpulan apa yang belum dapat dibuat, dan bagaimana rancangan eksperimen berikutnya dapat diperbaiki?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi Scanpy:** tutorial pemrosesan data, kontrol kualitas, clustering, dan penggunaan AnnData.
- **Dokumentasi Seurat:** materi pengantar analisis scRNA-seq, integrasi, dan anotasi.
- **Single-Cell Best Practices:** pembahasan praktik analisis, rancangan eksperimen, integrasi, dan inferensi statistik.
- **Orchestrating Single-Cell Analysis with Bioconductor:** buku daring tentang alur analisis scRNA-seq dalam ekosistem Bioconductor.
- **NCBI GEO dan EMBL-EBI Expression Atlas:** sumber dataset dan metadata untuk latihan serta perbandingan hasil.
- **Gene Ontology:** dokumentasi anotasi fungsi dan prinsip interpretasi analisis pengayaan.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/15-Single-Cell/main.py`

<details><summary>Contoh output</summary>

```text
l; penangkapan RNA tidak lengkap.
Deduplikasi nyata juga perlu menangani galat UMI dan collision.

Matriks: 10 sel × 7 gen.
Elemen nol: 15/70.
Nol dapat berarti tidak diekspresikan ATAU tidak terdeteksi.

2. PEMERIKSAAN KUALITAS
Ambang demo: total >= 30 UMI, >= 4 gen, RNA mitokondria <= 20%.
Koekspresi kuat marker T dan B ditandai sebagai dugaan doublet.
Sel     UMI   Gen     MT%  Keputusan
C01      68     6     2.9  lolos
C02      68     5     2.9  lolos
C03      74     6     4.1  lolos
C04      73     5     4.1  lolos
C05      87     6     2.3  lolos
C06      73     6     2.7  lolos
C07      93     6     3.2  lolos
C08      77     5     3.9  lolos
C09      21     3    85.7  UMI rendah; sedikit gen; MT tinggi
C10     182     7     2.2  dugaan doublet
Doublet potensial dikeluarkan hanya untuk ilustrasi alur ini.

3. NORMALISASI, PENGELOMPOKAN, DAN ANOTASI
Ekspresi = log1p(10.000 × UMI gen / total UMI sel).
Dua fitur: rerata ekspresi marker T dan rerata marker B.
K=2 ditetapkan untuk demo; bukan penemuan jumlah tipe sel optimal.
Sel     Skor T   Skor B  Klaster  Anotasi
C01       7.98     2.50        0  T-like
C02       2.50     8.05        1  B-like
C03       7.90     2.46        0  T-like
C04       2.46     8.01        1  B-like
C05       7.81     2.38        0  T-like
C06       2.46     8.03        1  B-like
C07       7.72     2.34        0  T-like
C08       2.44     8.02        1  B-like
Anotasi memakai marker yang juga dipakai untuk clustering:
hasil ini ilustratif, bukan validasi biologis independen.

4. PSEUDOBULK: UNIT REPLIKASI ADALAH DONOR
Hitungan mentah dijumlahkan per donor × tipe sel.
IL7R per 10.000 UMI di bawah hanya ringkasan deskriptif.
Donor  Kondisi     Tipe     Sel   IL7R/10k
D1     kontrol     B-like     1        0.0
D1     kontrol     T-like     1      735.3
D2     kontrol     B-like     1        0.0
D2     kontrol     T-like     1      810.8
D3     perlakuan   B-like     1      137.0
D3     perlakuan   T-like     1     2069.0
D4     perlakuan   B-like     1        0.0
D4     perlakuan   T-like     1     2258.1

Rerata donor untuk IL7R pada T-like:
   kontrol: 773.1; SD=53.4; n=2 donor
   perlakuan: 2163.5; SD=133.7; n=2 donor
Tidak dihitung p-value: data sangat kecil dan sepenuhnya sintetis.
Analisis nyata: model hitungan pseudobulk dengan ukuran pustaka,
replikasi donor, kovariat yang sesuai, dan koreksi FDR lintas gen.

5. BATAS INTERPRETASI
- RNA lingkungan dapat memberi sinyal marker lemah pada tipe lain.
- Kedalaman rendah menin
```

</details>
