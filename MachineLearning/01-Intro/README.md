# Pengenalan Machine Learning untuk Bioinformatika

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

> **Inti materi:** Machine learning membantu mengubah data biologis menjadi prediksi yang dapat diuji, tetapi manfaatnya bergantung pada representasi data, rancangan evaluasi, dan interpretasi biologis yang tepat.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Membedakan supervised learning, unsupervised learning, serta tugas klasifikasi dan regresi dalam bioinformatika.
- Mengubah sekuens atau pengukuran biologis menjadi fitur yang dapat digunakan oleh model.
- Menjelaskan pembagian data, overfitting, kebocoran data, dan pengaruh kekerabatan biologis terhadap evaluasi.
- Memilih metrik evaluasi sesuai tujuan biologis dan karakteristik kelas.
- Menyusun alur analisis sederhana menggunakan Python serta menafsirkan hasilnya secara kritis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Dari algoritme berbasis aturan menuju pembelajaran dari data

Pada analisis sebelumnya, Anda menggunakan alignment untuk membandingkan sekuens dan BLAST untuk menemukan kemiripan terhadap basis data. Metode tersebut memakai aturan penskoran yang telah ditentukan, misalnya skor substitusi dan penalti gap.

**Machine learning (ML)** mempelajari hubungan statistik dari kumpulan contoh. Alih-alih menetapkan seluruh aturan klasifikasi secara manual, kita memberikan data agar algoritme memperkirakan hubungan antara ciri masukan dan keluaran.

Sebagai contoh, model dapat mempelajari hubungan antara komposisi asam amino dan keberadaan segmen transmembran. Hubungan yang ditemukan bersifat prediktif: model yang berhasil memprediksi suatu sifat belum tentu menjelaskan mekanisme penyebabnya.

### 2. Sampel, fitur, label, dan model

Dalam ML, **sampel** adalah objek pengamatan, seperti protein, pasien, atau sel. **Fitur** adalah representasi numeriknya, sedangkan **label** adalah keluaran yang ingin diprediksi pada supervised learning.

Data sering dinyatakan sebagai matriks $X$ berukuran $n \times p$, dengan $n$ sampel dan $p$ fitur. Vektor $y$ memuat label atau nilai target untuk setiap sampel.

Misalnya, satu protein direpresentasikan oleh panjang sekuens dan frekuensi 20 asam amino. Labelnya dapat berupa “memiliki segmen transmembran” atau “tidak memiliki segmen transmembran”.

Model menghasilkan prediksi:

$$
\hat{y} = f_{\theta}(X)
$$

Parameter $\theta$ dipelajari selama pelatihan. **Hyperparameter**, seperti kekuatan regularisasi atau kedalaman pohon keputusan, ditentukan melalui prosedur pemilihan model, bukan dipelajari dengan cara yang sama seperti parameter.

### 3. Jenis pembelajaran dan tugasnya

**Supervised learning** menggunakan contoh yang memiliki target. Pada **klasifikasi**, target berupa kategori, misalnya patogen atau nonpatogen; pada **regresi**, target berupa nilai numerik, misalnya afinitas ikatan.

**Unsupervised learning** mencari struktur tanpa target kelas yang diberikan. Contohnya adalah clustering profil ekspresi gen atau reduksi dimensi dengan principal component analysis (PCA).

Cluster bukan otomatis kelompok biologis yang benar. Pemisahan dapat muncul karena tipe sel, kondisi biologis, kualitas sampel, atau batch eksperimen sehingga perlu diperiksa dengan metadata dan pengetahuan domain.

### 4. Representasi data biologis menentukan apa yang dapat dipelajari

Komputer tidak langsung memahami makna biologis huruf sekuens. Sekuens perlu diubah menjadi representasi, misalnya panjang, komposisi nukleotida atau asam amino, frekuensi *k-mer*, skor motif, atau embedding dari model yang telah dilatih.

Frekuensi *k-mer* menghitung subsekuens sepanjang $k$. Nilai $k$ yang lebih besar menangkap pola lebih panjang, tetapi meningkatkan jumlah fitur yang mungkin dan dapat membuat representasi sangat jarang terisi.

Komposisi asam amino mudah dihitung, tetapi menghilangkan urutan residu. Dua protein dengan komposisi serupa dapat memiliki susunan domain, lokasi motif, dan fungsi yang berbeda.

Untuk data ekspresi gen, fitur biasanya berupa nilai ekspresi setiap gen setelah pemrosesan yang sesuai. Normalisasi, transformasi, penanganan nilai hilang, dan pemeriksaan batch harus dipilih berdasarkan teknologi serta rancangan eksperimen.

### 5. Model dasar, fungsi kerugian, dan regularisasi

Model awal yang berguna antara lain regresi logistik, pohon keputusan, random forest, dan support vector machine. Regresi logistik, meskipun namanya mengandung “regresi”, umum digunakan untuk klasifikasi.

Pelatihan mencari parameter yang memperkecil **fungsi kerugian**, yaitu ukuran ketidaksesuaian prediksi terhadap target. Regularisasi menambahkan penalti terhadap kompleksitas tertentu:

$$
\theta^{*}
=
\arg\min_{\theta}
\left[
\frac{1}{n}\sum_{i=1}^{n}
\mathcal{L}\bigl(y_i,f_{\theta}(x_i)\bigr)
+
\lambda R(\theta)
\right]
$$

Di sini, $\mathcal{L}$ adalah kerugian prediksi, $R(\theta)$ adalah penalti regularisasi, dan $\lambda$ mengendalikan kekuatannya. Regularisasi dapat membantu mengurangi overfitting, tetapi tidak menggantikan data yang representatif atau evaluasi yang benar.

Selalu mulai dari **baseline**, misalnya prediksi kelas mayoritas atau model linear sederhana. Model kompleks baru layak dipilih jika memberikan peningkatan yang konsisten pada evaluasi yang relevan.

### 6. Generalisasi, overfitting, dan pembagian data

**Generalisasi** adalah kemampuan model memprediksi sampel baru yang relevan dengan tujuan penggunaan. **Overfitting** terjadi ketika model terlalu menyesuaikan pola khusus atau derau pada data latih sehingga kinerjanya menurun pada data baru.

Data umumnya dibagi menjadi data latih, validasi, dan uji. Data latih digunakan untuk memperkirakan parameter, validasi untuk memilih model atau hyperparameter, dan data uji untuk penilaian akhir setelah keputusan analisis ditetapkan.

Cross-validation mengulang pelatihan dan validasi pada beberapa pembagian data. Jika hyperparameter dipilih melalui cross-validation, evaluasi akhir tetap memerlukan data uji yang belum digunakan, atau rancangan nested cross-validation.

### 7. Kebocoran data dan ketergantungan biologis

**Kebocoran data** terjadi ketika informasi yang seharusnya tidak tersedia saat prediksi ikut memengaruhi pelatihan atau pemilihan model. Contohnya adalah memilih gen berdasarkan seluruh label sebelum membagi data.

Rata-rata dan simpangan baku untuk standardisasi juga harus dihitung dari data latih. Transformasi tersebut kemudian diterapkan tanpa dipelajari ulang pada data validasi atau uji.

Dalam bioinformatika, sampel sering tidak independen. Protein homolog, beberapa sampel dari pasien yang sama, atau sel dari donor yang sama dapat membuat pembagian acak menghasilkan evaluasi terlalu optimistis.

Pembagian harus mengikuti pertanyaan biologis. Jika targetnya adalah memprediksi keluarga protein baru, pemisahan berdasarkan kelompok homologi lebih sesuai daripada sekadar mengacak protein; jika targetnya pasien baru, seluruh sampel seorang pasien harus berada pada bagian yang sama.

### 8. Evaluasi, ketidakseimbangan kelas, dan miskonsepsi umum

Untuk klasifikasi biner, *true positive* (TP) adalah sampel positif yang diprediksi positif. FP adalah negatif yang diprediksi positif, FN adalah positif yang diprediksi negatif, dan TN adalah negatif yang diprediksi negatif.

$$
\text{Precision}=\frac{TP}{TP+FP},
\qquad
\text{Recall}=\frac{TP}{TP+FN}
$$

Precision menjawab “berapa banyak prediksi positif yang benar?”, sedangkan recall menjawab “berapa banyak sampel positif yang berhasil ditemukan?”. F1 adalah rata-rata harmonik keduanya, sementara specificity mengukur proporsi sampel negatif yang dikenali dengan benar.

Accuracy dapat menyesatkan ketika kelas tidak seimbang. Jika 95% sampel termasuk kelas negatif, model yang selalu memprediksi negatif mendapat accuracy 95% tetapi recall kelas positif nol.

ROC-AUC dan average precision merangkum aspek pemeringkatan skor pada berbagai ambang. Untuk kelas positif yang jarang, kurva precision–recall dan average precision sering lebih informatif, tetapi nilainya tetap dipengaruhi prevalensi kelas.

**Miskonsepsi umum:** “Accuracy tinggi membuktikan model memahami mekanisme biologis.”

**Koreksi:** Kinerja tinggi dapat berasal dari sinyal biologis, tetapi juga dari homologi dekat, batch, atau kebocoran label. Penjelasan mekanistik memerlukan analisis tambahan dan, bila relevan, validasi eksperimental.

<a id="materi-3"></a>

## Tabel dan Diagram

| Tugas biologis | Jenis tugas | Contoh fitur | Perhatian utama |
|---|---|---|---|
| Prediksi protein transmembran | Klasifikasi | Komposisi residu, pola hidrofobisitas | Homologi dan hilangnya informasi posisi |
| Prediksi afinitas ikatan | Regresi | Fitur ligan dan protein | Konsistensi satuan serta kondisi pengukuran |
| Pengelompokan sel | Clustering | Ekspresi gen | Batch, kualitas sel, dan anotasi cluster |
| Prediksi fenotipe pasien | Klasifikasi atau regresi | Varian genom, ekspresi, data klinis | Pemisahan pasien dan faktor perancu |
| Visualisasi transkriptom | Reduksi dimensi | Ekspresi yang diproses | Jarak visual bukan bukti hubungan kausal |

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Data dan label"]
    B --> C["Audit mutu dan kelompok"]
    C --> D["Pisahkan latih dan uji"]
    D --> E["Latih: praproses dan model"]
    E --> F["Validasi berbasis kelompok"]
    F --> G{"Model dipilih?"}
    G -->|Belum| E
    G -->|Sudah| H["Evaluasi uji"]
    H --> I["Interpretasi biologis"]
    I --> J["Validasi independen"]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah; simpul menunjukkan tahap analisis, sedangkan percabangan menunjukkan pengulangan pemilihan model menggunakan data latih dan validasi. Data uji baru digunakan setelah model dipilih. Diagram menyederhanakan pekerjaan nyata: audit label, pengendalian batch, dan validasi eksperimental dapat memerlukan tahap tersendiri.

<a id="materi-4"></a>

## Contoh Konkret

### Input dan pertanyaan biologis

Kita ingin mengklasifikasikan protein berdasarkan ada atau tidaknya segmen transmembran. Contoh ini merupakan rancangan latihan, bukan laporan hasil eksperimen.

Input berupa berkas `protein.csv` dengan kolom `sequence`, `label`, dan `homology_group`. Label `1` menandai protein dengan segmen transmembran dan `0` menandai protein tanpa segmen tersebut; label sebaiknya berasal dari anotasi dengan bukti yang ditinjau, misalnya di UniProt.

Kelompok homologi harus disusun terlebih dahulu menggunakan prosedur pengelompokan sekuens yang terdokumentasi. Kriteria pengelompokan perlu mempertimbangkan kemiripan serta cakupan alignment, bukan hanya satu nilai skor.

### Langkah analisis

Setiap sekuens diubah menjadi 21 fitur: panjang dan frekuensi 20 asam amino standar. Protein dibagi berdasarkan kelompok homologi agar anggota kelompok yang sama tidak masuk ke data latih sekaligus data uji.

Kode berikut menunjukkan satu pembagian kelompok untuk demonstrasi. Diasumsikan data memiliki cukup kelompok dan kedua kelas terwakili pada setiap bagian; analisis sebenarnya memerlukan validasi tambahan di dalam data latih.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report

df = pd.read_csv("protein.csv")
aa = "ACDEFGHIKLMNPQRSTVWY"

def features(sequence):
    s = str(sequence).strip().upper()
    if not s or any(residue not in aa for residue in s):
        raise ValueError("Sekuens harus berisi asam amino standar.")
    return [len(s)] + [s.count(a) / len(s) for a in aa]

X = np.array([features(s) for s in df["sequence"]])
y = df["label"].to_numpy()
groups = df["homology_group"].to_numpy()

splitter = StratifiedGroupKFold(
    n_splits=3, shuffle=True, random_state=42
)
train, test = next(splitter.split(X, y, groups))
assert set(y[train]) == set(y[test]) == {0, 1}

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)
model.fit(X[train], y[train])
pred = model.predict(X[test])

print(confusion_matrix(y[test], pred, labels=[0, 1]))
print(classification_report(y[test], pred, zero_division=0))
```

Pipeline memastikan standardisasi dipelajari hanya dari data latih. Stratifikasi berusaha menjaga proporsi kelas sambil mempertahankan kelompok, tetapi tidak menjamin keseimbangan sempurna, terutama jika kelompok sedikit atau sangat berbeda ukurannya.

### Hasil dan interpretasi biologis

Kode menghasilkan confusion matrix serta precision, recall, dan F1. Sebagai **ilustrasi hipotetis**, bukan keluaran kode di atas, misalkan data uji menghasilkan:

| Kelas sebenarnya | Prediksi positif | Prediksi negatif |
|---|---:|---:|
| Positif | 8 | 2 |
| Negatif | 3 | 7 |

Recall kelas positif adalah $8/(8+2)=0{,}80$, sedangkan precision-nya $8/(8+3)\approx0{,}73$. Artinya, model menemukan delapan dari sepuluh protein positif, tetapi tiga prediksi positifnya keliru.

Secara biologis, komposisi residu dapat menangkap kecenderungan hidrofobisitas protein transmembran. Namun, komposisi global tidak menunjukkan apakah residu hidrofobik membentuk segmen berurutan; daerah hidrofobik juga dapat muncul pada inti protein larut atau peptida sinyal.

Karena itu, hasil ini hanya baseline. Pengembangan berikutnya dapat memakai fitur hidrofobisitas berjendela, informasi posisi, evaluasi per famili, serta pengujian pada dataset independen.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Melanjutkan keterampilan analisis sekuens

BioPython dapat digunakan untuk membaca FASTA sebelum ekstraksi fitur. Keterampilan manipulasi sekuens dengan Python membantu memeriksa karakter tidak standar, panjang sekuens, duplikasi, dan konsistensi identitas sampel.

BLAST dan pairwise alignment membantu menyelidiki hubungan antara protein latih dan protein uji. Multiple sequence alignment dapat menyediakan fitur posisi yang terkonservasi, tetapi prosedur pembentukannya harus sesuai dengan skenario prediksi yang dievaluasi.

### Menggunakan filogeni untuk memahami evaluasi

Analisis filogenetik mengingatkan bahwa organisme dan sekuens memiliki sejarah evolusi bersama. Kinerja pada spesies yang dekat dengan data latih belum tentu mewakili kinerja pada garis keturunan yang jauh.

Evaluasi berdasarkan spesies, famili, atau klad dapat menguji bentuk generalisasi yang berbeda. Tidak ada satu pembagian yang selalu benar: rancangan terbaik bergantung pada apakah model akan digunakan untuk sampel serupa, pasien baru, atau kelompok evolusioner baru.

### Menghubungkan prediksi dengan bukti

Prediksi ML dapat membantu memprioritaskan kandidat gen, protein, atau varian untuk diteliti. Namun, skor model bukan pengganti bukti fungsi, struktur, maupun eksperimen.

Interpretasi perlu mempertimbangkan kualitas anotasi dan konteks pengukuran. Asosiasi fitur dengan prediksi juga tidak otomatis menunjukkan bahwa fitur tersebut menyebabkan fenotipe.

<a id="materi-6"></a>

## Ringkasan

- ML mempelajari pola dari data untuk klasifikasi, regresi, atau eksplorasi struktur.
- Representasi fitur menentukan informasi biologis yang tersedia bagi model.
- Pembagian data harus mempertimbangkan pasien, homologi, batch, dan tujuan penggunaan.
- Praproses serta pemilihan model tidak boleh menggunakan informasi dari data uji.
- Metrik harus sesuai dengan ketidakseimbangan kelas dan konsekuensi kesalahan; prediksi tetap memerlukan interpretasi serta validasi biologis.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Untuk prediksi fungsi protein, tentukan contoh sampel, fitur, dan label. Mengapa sekuens mentah perlu direpresentasikan agar dapat digunakan oleh regresi logistik?
2. Jelaskan mengapa dua protein homolog yang ditempatkan pada data latih dan uji dapat menghasilkan estimasi generalisasi yang terlalu optimistis.
3. Sebuah model menghasilkan TP = 18, FP = 6, FN = 12, dan TN = 64. Hitung precision, recall, dan accuracy, lalu jelaskan informasi yang diberikan masing-masing metrik.
4. Seorang peneliti memilih gen yang paling berbeda ekspresinya menggunakan seluruh sampel, kemudian menjalankan cross-validation. Mengapa prosedur ini bermasalah, dan bagaimana memperbaikinya?
5. Pada contoh protein transmembran, usulkan dua fitur tambahan dan satu rancangan evaluasi independen. Jelaskan alasan biologis serta keterbatasan usulan Anda.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi scikit-learn:** bagian supervised learning, preprocessing, pipelines, cross-validation, dan model evaluation.
- **James, Witten, Hastie, dan Tibshirani — *An Introduction to Statistical Learning*:** pengantar pemodelan, resampling, klasifikasi, dan regularisasi.
- **Hastie, Tibshirani, dan Friedman — *The Elements of Statistical Learning*:** pembahasan lebih matematis mengenai pembelajaran statistik.
- **UniProt:** anotasi protein, bukti anotasi, fungsi, dan fitur sekuens untuk penyusunan dataset.
- **NCBI:** dokumentasi BLAST serta sumber data sekuens untuk mempelajari kemiripan dan hubungan antarsekuens.
- **Biopython Tutorial and Cookbook:** pembacaan berkas biologis dan pengolahan sekuens dengan Python.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python MachineLearning/01-Intro/main.py`

<details><summary>Contoh output</summary>

```text
=== Pengenalan Machine Learning untuk Bioinformatika ===
Kategori: MachineLearning | Model: klasifikasi k-NN

Supervised: klasifikasi memprediksi kategori; regresi memprediksi angka.
Unsupervised: mencari struktur tanpa label, misalnya clustering.
Cluster belum tentu kelompok biologis: pengaruh batch perlu diperiksa.

DATA SINTETIS: label fenotipe A/B ditetapkan untuk demonstrasi.
Fenotipe B sengaja dibuat berkorelasi dengan kandungan GC tinggi.
Ini bukan bukti bahwa GC menyebabkan fenotipe tertentu.
Latih: 12 sekuens; uji: 4 sekuens.
Keluarga uji: G dan H; tidak ada keluarga yang melintasi partisi.
Pembagian per keluarga mengurangi kebocoran akibat kerabat dekat.
Pada data nyata, kelompok homologi perlu ditentukan secara layak.

FITUR DAN PELATIHAN
Matriks X latih: 12 sampel x 3 fitur.
  proporsi GC    : rata-rata latih=0.487, pembagi=0.455
  frekuensi CG   : rata-rata latih=0.167, pembagi=0.168
  panjang DNA    : rata-rata latih=20.000, pembagi=1.000
Skala data uji memakai statistik latih, bukan dihitung ulang.
k=3 adalah hyperparameter yang ditetapkan sebelum melihat hasil uji.
k-NN tidak mengoptimalkan bobot; model menyimpan contoh latih.

PREDIKSI DATA UJI
  G1: GC=0.05, CG=0.00, panjang=20; asli=fenotipe A, prediksi=fenotipe A
  G2: GC=0.05, CG=0.00, panjang=20; asli=fenotipe A, prediksi=fenotipe A
  H1: GC=0.95, CG=0.26, panjang=20; asli=fenotipe B, prediksi=fenotipe B
  H2: GC=0.90, CG=0.26, panjang=20; asli=fenotipe B, prediksi=fenotipe B

EVALUASI: positif = fenotipe B
  TP=2, TN=2, FP=0, FN=0
  Akurasi  : 1.000
  Precision: 1.000
  Recall   : 1.000
  F1       : 1.000
  Baseline kelas mayoritas latih: akurasi=0.500

INTERPRETASI KRITIS
- Precision: dari prediksi B, berapa yang benar-benar B?
- Recall: dari seluruh B, berapa yang berhasil ditemukan?
- Jika melewatkan kasus penting berisiko, perhatikan recall dan FN.
- Akurasi saja dapat menyesatkan ketika kelas tidak seimbang.
- Skor tinggi di data kecil buatan bukan bukti generalisasi biologis.
- Overfitting: cocok pada latih, tetapi gagal pada sampel baru.
- Pilih fitur/k lewat validasi berkelompok di dalam data latih.
- Jangan gunakan data uji untuk memilih model atau normalisasi.
- Komposisi mengabaikan urutan rinci; motif berbeda bisa tampak sama.
- Konfirmasi dengan data independen dan eksperimen biologis.
```

</details>
