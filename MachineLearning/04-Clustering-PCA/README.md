# Clustering & PCA untuk Data Ekspresi Gen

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

> **Inti materi:** Clustering dan PCA membantu menemukan pola utama dalam data ekspresi gen, menilai kualitas sampel, serta membangun hipotesis biologis tanpa harus menentukan kelompok sejak awal.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menyiapkan matriks ekspresi gen untuk analisis eksploratif menggunakan transformasi, penyaringan, dan penskalaan yang sesuai.
- Menjelaskan prinsip PCA, skor komponen, loading, dan proporsi varians yang dijelaskan.
- Membandingkan hierarchical clustering, k-means, serta pilihan ukuran jarak untuk sampel maupun gen.
- Menginterpretasikan pola pengelompokan dengan mempertimbangkan variasi biologis, kualitas data, dan efek batch.
- Menjalankan analisis sederhana di Python serta mengevaluasi keterbatasan kesimpulannya.

<a id="materi-2"></a>

## Konsep Utama

### 1. Dari Matriks Ekspresi menuju Analisis Eksploratif

Data ekspresi gen biasanya disajikan sebagai matriks: baris mewakili gen dan kolom mewakili sampel. Untuk banyak pustaka machine learning, orientasi ini perlu dibalik sehingga **baris merupakan sampel dan kolom merupakan fitur**, yaitu gen.

Jika terdapat $n$ sampel dan $p$ gen, matriks yang digunakan dapat ditulis sebagai:

$$
X \in \mathbb{R}^{n \times p}
$$

Dalam RNA-seq, jumlah gen umumnya jauh lebih besar daripada jumlah sampel. Karena itu, melihat setiap gen secara terpisah tidak cukup untuk memahami hubungan global antarsampel.

PCA dan clustering merupakan pendekatan **unsupervised learning**: keduanya menemukan struktur tanpa menggunakan label kondisi sebagai target pelatihan. Metadata seperti kondisi penyakit, jenis jaringan, atau batch tetap penting untuk menafsirkan struktur tersebut setelah analisis.

### 2. Prapemrosesan Menentukan Makna Hasil

Count RNA-seq mentah tidak ideal untuk langsung dianalisis menggunakan jarak Euclidean atau PCA. Besarnya count dipengaruhi kedalaman sekuensing, komposisi pustaka, serta hubungan antara rata-rata dan varians.

Alur yang umum meliputi:

1. Memeriksa kualitas sampel dan kecocokan metadata.
2. Menyaring gen dengan ekspresi sangat rendah menggunakan aturan yang mempertimbangkan jumlah sampel dan desain penelitian.
3. Menormalisasi perbedaan ukuran atau komposisi pustaka.
4. Menggunakan transformasi yang sesuai, seperti variance-stabilizing transformation atau log-CPM setelah normalisasi.
5. Memilih seluruh gen yang lolos penyaringan atau subset gen paling bervariasi.

Transformasi $\log_2(x+1)$ dapat membantu pembelajaran konsep, tetapi bukan pengganti universal untuk normalisasi dan pemodelan hubungan rata-rata–varians pada RNA-seq. Pada analisis nyata, pilihan transformasi harus disesuaikan dengan metode dan karakter data.

**Centering** berarti mengurangi nilai setiap gen dengan rata-rata gen tersebut di seluruh sampel:

$$
X^{c}_{ij}=X_{ij}-\bar{X}_{j}
$$

**Scaling** membagi nilai yang sudah dipusatkan dengan simpangan baku setiap gen. Scaling memberi setiap gen varians yang sama, tetapi dapat memperbesar pengaruh gen bervariasi rendah yang didominasi noise; karena itu, scaling bukan langkah wajib untuk semua analisis ekspresi.

### 3. PCA: Merangkum Variasi dalam Beberapa Sumbu

**Principal Component Analysis**, atau PCA, membentuk sumbu baru berupa kombinasi linear dari fitur asal. Komponen pertama menangkap varians terbesar, sedangkan komponen berikutnya menangkap varians terbesar yang tersisa dengan arah yang ortogonal terhadap komponen sebelumnya.

Secara matematis, PCA dapat dihitung melalui singular value decomposition pada matriks yang telah dipusatkan:

$$
X^{c}=U\Sigma V^\top
$$

Kolom $V$ berisi arah komponen atau **loading**. Matriks $U\Sigma$ berisi **skor sampel**, yaitu koordinat setiap sampel pada komponen-komponen tersebut.

Untuk sampel $i$ dan komponen $k$:

$$
t_{ik}=\sum_{j=1}^{p}X^{c}_{ij}v_{jk}
$$

Loading dengan nilai absolut besar menunjukkan gen yang berkontribusi kuat terhadap suatu komponen. Tanda loading menunjukkan arah kontribusi relatif, tetapi tanda seluruh komponen dapat dibalik tanpa mengubah makna geometrinya.

Proporsi varians yang dijelaskan oleh komponen $k$ adalah:

$$
\operatorname{PVE}_k=
\frac{\lambda_k}{\sum_{\ell=1}^{r}\lambda_\ell}
$$

Di sini, $\lambda_k$ adalah varians pada komponen tersebut dan $r$ adalah jumlah komponen dengan varians tidak nol. Setelah centering, jumlah komponen nonnol paling banyak adalah $\min(n-1,p)$.

PCA mencari **variasi terbesar**, bukan variasi yang pasti paling relevan secara biologis. Komponen utama dapat mencerminkan kondisi penyakit, tetapi juga dapat didominasi kualitas RNA, komposisi sel, atau batch eksperimen.

### 4. Clustering: Mengelompokkan Berdasarkan Kemiripan

Clustering membentuk kelompok objek yang relatif mirip. Pada data ekspresi, objeknya dapat berupa **sampel** untuk menemukan subkelompok atau **gen** untuk menemukan pola ko-ekspresi.

Hierarchical clustering membangun pengelompokan bertingkat. Pendekatan agglomerative dimulai dari setiap objek sebagai kelompok tersendiri, lalu menggabungkan kelompok secara berulang berdasarkan jarak dan aturan *linkage*.

K-means membagi data menjadi $K$ kelompok dengan meminimalkan jumlah kuadrat jarak objek terhadap pusat kelompoknya:

$$
\sum_{k=1}^{K}\sum_{i\in C_k}
\lVert x_i-\mu_k\rVert_2^2
$$

K-means memerlukan nilai $K$ dan inisialisasi pusat kelompok. Metode ini cocok untuk kelompok yang relatif kompak menurut jarak Euclidean, tetapi dapat memberikan hasil kurang baik untuk bentuk kelompok yang kompleks atau ukuran kelompok yang sangat tidak seimbang.

DBSCAN merupakan alternatif berbasis kepadatan yang dapat menandai sebagian objek sebagai noise. Namun, pemilihan parameternya menjadi lebih sulit pada data berdimensi tinggi dengan kepadatan yang berbeda-beda.

### 5. Ukuran Jarak dan Linkage

Jarak Euclidean mengukur perbedaan absolut posisi dalam ruang fitur:

$$
d(x,y)=\sqrt{\sum_j(x_j-y_j)^2}
$$

Sebaliknya, jarak berbasis korelasi, misalnya $1-r$, menekankan kemiripan pola naik-turun. Dua gen dapat memiliki tingkat ekspresi berbeda tetapi tetap berkorelasi tinggi apabila perubahan relatifnya sejalan.

Average linkage menggunakan rata-rata jarak antarpasangan objek dari dua kelompok. Complete linkage menggunakan jarak pasangan terjauh, sedangkan Ward menggabungkan kelompok berdasarkan peningkatan variasi dalam kelompok dan digunakan dengan geometri Euclidean, bukan matriks jarak korelasi secara sembarang.

Pilihan jarak harus mengikuti pertanyaan penelitian. Kemiripan tingkat ekspresi dan kemiripan pola respons bukanlah hal yang identik.

### 6. Validasi, Efek Batch, dan Miskonsepsi Umum

Jumlah kelompok tidak selalu diketahui. Silhouette score, stabilitas terhadap pengambilan ulang sampel, dan konsistensi pada data independen dapat membantu mengevaluasi hasil, tetapi tidak menggantikan penalaran biologis.

Efek batch perlu diperiksa menggunakan metadata, misalnya tanggal preparasi pustaka atau perangkat sekuensing. Jika semua kasus diproses pada satu batch dan semua kontrol pada batch lain, pengaruh kondisi dan batch tidak dapat dipisahkan secara meyakinkan hanya dari pola PCA.

**Miskonsepsi umum:** “Dua kelompok yang terpisah pada PCA membuktikan adanya perbedaan ekspresi yang signifikan.”

**Koreksi:** PCA merupakan alat eksplorasi, bukan uji hipotesis diferensial. Kesimpulan tentang gen yang berbeda ekspresi tetap memerlukan model statistik, kovariat yang relevan, dan pengendalian false discovery rate.

<a id="materi-3"></a>

## Tabel dan Diagram

| Aspek | PCA | Hierarchical clustering | K-means |
|---|---|---|---|
| Tujuan utama | Mereduksi dimensi | Menemukan struktur pengelompokan bertingkat | Membagi objek menjadi $K$ kelompok |
| Keluaran | Skor, loading, varians terjelaskan | Hierarki penggabungan | Label kelompok dan pusat kelompok |
| Perlu jumlah kelompok di awal? | Tidak | Tidak saat membangun hierarki | Ya |
| Sensitif terhadap | Skala fitur, outlier, batch | Jarak, linkage, outlier | Skala, inisialisasi, outlier |
| Penggunaan pada ekspresi | Eksplorasi variasi antarsampel | Pengelompokan sampel atau gen | Pengelompokan pola atau sampel |

```mermaid
flowchart TD
    A[Count dan metadata] --> B[QC dan filter gen]
    B --> C[Normalisasi]
    C --> D[Transformasi]
    D --> E[Matriks analisis]
    E --> F[PCA]
    E --> G[Clustering]
    F --> H[Periksa metadata]
    G --> H
    H --> I[Evaluasi stabilitas]
    I --> J[Hipotesis biologis]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dimulai dari count dan metadata hingga penyusunan hipotesis biologis. Simpul PCA dan clustering merupakan dua cabang analisis yang dapat memakai matriks hasil prapemrosesan yang sama, bukan tahapan yang wajib berurutan. Diagram menyederhanakan proses nyata: temuan kualitas buruk dapat mengharuskan peneliti kembali memeriksa data dan mengulang analisis.

<a id="materi-4"></a>

## Contoh Konkret

### Input: Enam Sampel dan Empat Gen

Misalkan tersedia tiga sampel kontrol dan tiga sampel perlakuan. Tabel berikut berisi **nilai ekspresi sintetis yang diasumsikan sudah dinormalisasi dan ditransformasi**, bukan count mentah.

| Sampel | Kondisi | Gen A | Gen B | Gen C | Gen D |
|---|---|---:|---:|---:|---:|
| K1 | Kontrol | 5,0 | 5,2 | 8,0 | 7,9 |
| K2 | Kontrol | 5,2 | 5,0 | 8,2 | 8,0 |
| K3 | Kontrol | 4,8 | 5,1 | 7,8 | 8,1 |
| P1 | Perlakuan | 8,0 | 8,1 | 5,0 | 5,1 |
| P2 | Perlakuan | 8,2 | 7,9 | 5,2 | 4,9 |
| P3 | Perlakuan | 7,8 | 8,2 | 4,8 | 5,0 |

Gen A dan B lebih tinggi pada perlakuan, sedangkan Gen C dan D lebih tinggi pada kontrol. Contoh sengaja dibuat sederhana agar hubungan antara pola ekspresi dan hasil analisis mudah dipahami.

### Langkah Analisis dengan Python

Kode berikut menjalankan PCA serta k-means langsung pada matriks ekspresi yang telah ditransformasi. Label kondisi tidak diberikan kepada kedua algoritme.

```python
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X = pd.DataFrame(
    [
        [5.0, 5.2, 8.0, 7.9],
        [5.2, 5.0, 8.2, 8.0],
        [4.8, 5.1, 7.8, 8.1],
        [8.0, 8.1, 5.0, 5.1],
        [8.2, 7.9, 5.2, 4.9],
        [7.8, 8.2, 4.8, 5.0],
    ],
    index=["K1", "K2", "K3", "P1", "P2", "P3"],
    columns=["Gen_A", "Gen_B", "Gen_C", "Gen_D"],
)

# PCA melakukan centering, tetapi tidak scaling otomatis.
pca = PCA(n_components=2)
scores = pca.fit_transform(X)

# Centering tidak mengubah jarak Euclidean antarsampel.
X_centered = X - X.mean(axis=0)
model = KMeans(n_clusters=2, n_init=20, random_state=42)
labels = model.fit_predict(X_centered)

hasil = pd.DataFrame(scores, index=X.index, columns=["PC1", "PC2"])
hasil["cluster"] = labels
hasil["kondisi"] = ["Kontrol"] * 3 + ["Perlakuan"] * 3

print(hasil.round(3))
print("Proporsi varians:", np.round(pca.explained_variance_ratio_, 3))
print("Silhouette:", round(silhouette_score(X_centered, labels), 3))
```

Scaling tidak digunakan karena fitur contoh berada pada skala yang sebanding dan perbedaan amplitudo ekspresi ingin dipertahankan. Pada dataset nyata, keputusan ini perlu diperiksa, bukan disalin secara otomatis.

### Hasil dan Interpretasi Biologis

Pada data sintetis ini, pemisahan kontrol dan perlakuan mendominasi variasi sehingga PC1 akan menangkap pola tersebut. K-means dengan $K=2$ juga mengelompokkan tiga kontrol terpisah dari tiga perlakuan; nomor label kelompok tidak memiliki arti biologis.

Loading Gen A dan B akan memiliki arah yang berlawanan dengan Gen C dan D pada komponen pemisah utama. Hal itu menunjukkan dua pola ekspresi yang saling berlawanan, tetapi tidak membuktikan bahwa gen-gen tersebut saling menghambat secara langsung.

Secara biologis, pola ini mendukung hipotesis adanya respons transkripsi terhadap perlakuan. Namun, karena gen dipilih secara sintetis dan jumlah sampelnya kecil, hasil tersebut bukan bukti performa metode pada data nyata maupun bukti signifikansi statistik.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Melengkapi Analisis Ekspresi Diferensial

Dari materi RNA-seq, mahasiswa telah mengenal pengujian ekspresi diferensial. PCA dan clustering melengkapinya dengan memberikan gambaran global, misalnya mendeteksi satu sampel yang berbeda jauh sebelum pemodelan statistik dilakukan.

Outlier tidak boleh langsung dihapus hanya karena posisinya terpisah. Periksa kualitas sekuensing, pemetaan, identitas sampel, dan kemungkinan heterogenitas biologis sebelum memutuskan tindakan.

### Menghubungkan Kelompok Gen dengan Fungsi

Kelompok gen yang menunjukkan pola serupa dapat dianalisis menggunakan Gene Ontology atau pathway enrichment. Gunakan latar belakang gen yang sesuai dengan gen yang benar-benar dapat dianalisis, serta kendalikan multiple testing.

Ko-ekspresi mendukung hipotesis fungsi bersama, tetapi tidak membuktikan interaksi fisik protein atau regulasi langsung. Bukti dari anotasi, eksperimen fungsional, dan data lain tetap diperlukan.

### Mengintegrasikan Data dan Mencegah Kebocoran Informasi

Pola ekspresi dapat dibandingkan dengan varian genom, anotasi protein, atau informasi struktur. Hubungan tersebut tetap bersifat asosiasi sampai didukung desain eksperimen dan validasi yang sesuai.

Jika PCA dipakai sebelum klasifikasi, seluruh langkah yang belajar dari data—termasuk pemilihan fitur, scaling, dan PCA—harus dipasang hanya pada data pelatihan. Memasukkan data uji pada tahap tersebut menyebabkan kebocoran informasi dan evaluasi yang terlalu optimistis.

<a id="materi-6"></a>

## Ringkasan

- PCA merangkum variasi menjadi sumbu baru, sedangkan clustering membentuk kelompok berdasarkan kemiripan.
- Normalisasi, transformasi, penyaringan, dan orientasi matriks menentukan makna hasil.
- Jarak, linkage, scaling, dan jumlah kelompok harus dipilih berdasarkan tujuan analisis.
- Pemisahan sampel dapat mencerminkan biologi maupun faktor teknis; metadata wajib diperiksa.
- Hasil eksploratif perlu ditindaklanjuti dengan validasi, pengujian statistik, dan interpretasi fungsional yang hati-hati.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Mengapa count RNA-seq mentah kurang tepat digunakan langsung untuk PCA? Jelaskan perbedaan normalisasi, transformasi, dan scaling.
2. Apa perbedaan skor PCA dan loading? Bagaimana Anda menafsirkan dua gen dengan loading berlawanan tanda pada PC1?
3. Dua gen memiliki tingkat ekspresi berbeda tetapi pola respons yang serupa. Kapan jarak berbasis korelasi lebih sesuai daripada Euclidean?
4. PCA memisahkan kasus dan kontrol, tetapi kedua kondisi diproses pada batch berbeda. Kesimpulan apa yang boleh dan tidak boleh dibuat?
5. Pada contoh sintetis, ubah satu sampel kontrol agar menyerupai perlakuan. Jalankan kembali analisis dan jelaskan pemeriksaan lanjutan yang diperlukan sebelum menyebutnya salah label.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi Bioconductor DESeq2:** transformasi data, PCA sampel, dan eksplorasi data RNA-seq.
- **Dokumentasi Bioconductor edgeR dan limma:** normalisasi, log-CPM, serta analisis data ekspresi.
- **Dokumentasi scikit-learn:** PCA, k-means, hierarchical clustering, dan evaluasi clustering.
- **An Introduction to Statistical Learning:** dasar pembelajaran tanpa supervisi, PCA, dan clustering.
- **The Elements of Statistical Learning:** pembahasan matematis metode statistik dan machine learning.
- **Gene Ontology dan NCBI Gene Expression Omnibus:** sumber anotasi fungsional dan dataset ekspresi untuk latihan.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python MachineLearning/04-Clustering-PCA/main.py`

<details><summary>Contoh output</summary>

```text
asi: log2(1 + CPM), kemudian centering per gen.
Scaling tidak digunakan; gen tidak dipaksa memiliki varians sama.
Orientasi analisis: 6 sampel × 6 fitur.

2. PCA
Varians dijelaskan: PC1=98.57%; PC2=1.37%
Total dua PC pertama: 99.94%
Skor = koordinat sampel pada sumbu PC; bukan probabilitas.
Sampel   Kondisi   Batch         PC1       PC2
S1       A         X           3.091    -0.188
S2       A         Y           2.977     0.413
S3       A         X           3.060    -0.202
S4       B         Y          -3.034     0.273
S5       B         X          -2.935    -0.598
S6       B         Y          -3.158     0.303
Loading terbesar |nilai| pada PC1:
  Marker_A1         +0.5133
  Marker_B1         -0.5079
  Marker_B2         -0.4938
Loading terbesar |nilai| pada PC2:
  Sensitif_batch    +0.9572
  Marker_B1         -0.1582
  Marker_B2         -0.1504
Loading adalah bobot gen; tanda seluruh sumbu PC dapat dibalik.

3. K-means pada semua fitur hasil prapemrosesan, bukan hanya PC1–PC2
Cluster 1: S1(kondisi=A, batch=X), S2(kondisi=A, batch=Y), S3(kondisi=A, batch=X)
Cluster 2: S4(kondisi=B, batch=Y), S5(kondisi=B, batch=X), S6(kondisi=B, batch=Y)
Inertia / jumlah kuadrat jarak ke centroid: 0.8358
k=2 ditentukan sebelumnya; nomor cluster tidak bermakna biologis.

4. Hierarchical clustering sampel: average linkage

Euclidean pada data centered:
  {S1} + {S3}; jarak penggabungan=0.1076
  {S4} + {S6}; jarak penggabungan=0.2112
  {S2} + {S1, S3}; jarak penggabungan=0.6300
  {S5} + {S4, S6}; jarak penggabungan=0.9099
  {S1, S2, S3} + {S4, S5, S6}; jarak penggabungan=6.1070

1 - Pearson pada profil log-CPM sebelum centering:
  {S1} + {S3}; jarak penggabungan=0.0004
  {S4} + {S6}; jarak penggabungan=0.0014
  {S2} + {S1, S3}; jarak penggabungan=0.0169
  {S5} + {S4, S6}; jarak penggabungan=0.0423
  {S1, S2, S3} + {S4, S5, S6}; jarak penggabungan=1.8363
Hierarki tidak memerlukan k di awal; jumlah kelompok dipilih saat dipotong.
Dua ukuran jarak di atas berbeda makna dan tidak harus memberi pohon sama.

5. Contoh clustering gen: kemiripan profil lintas sampel
  {Marker_B1} + {Marker_B2}; jarak 1 - Pearson=0.0004
  {Marker_A1} + {Marker_A2}; jarak 1 - Pearson=0.0009
  {Sensitif_batch} + {Marker_B1, Marker_B2}; jarak 1 - Pearson=0.6725

6. Interpretasi dan keterbatasan
- Bandingkan kelompok dan skor PC dengan kondisi serta batch pada tabel.
- Kedekatan sampel menunjukkan kemiripan, bukan bukti sebab-akibat.
- Sampel menyendiri perlu diperiksa QC-nya; jangan otomatis dibuang.
- 
```

</details>
