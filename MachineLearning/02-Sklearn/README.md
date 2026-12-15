# Scikit-learn untuk Analisis Biologis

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

> **Inti materi:** Scikit-learn membantu mengubah data biologis menjadi model prediktif yang dapat dievaluasi secara sistematis, asalkan representasi data, pemisahan sampel, dan interpretasinya mengikuti rancangan biologis yang benar.

<a id="materi-1"></a>

## Tujuan Pembelajaran

- Menyusun data biologis menjadi matriks fitur dan target yang sesuai dengan antarmuka scikit-learn.
- Menggunakan prapemrosesan, pemilihan model, dan evaluasi melalui `Pipeline`.
- Mencegah kebocoran data serta memilih strategi validasi berdasarkan hubungan antarsampel.
- Menafsirkan metrik prediksi dan kontribusi fitur tanpa menyamakannya dengan bukti mekanisme biologis.
- Menerapkan alur klasifikasi sederhana pada data pengukuran morfologi sel.

<a id="materi-2"></a>

## Konsep Utama

### 1. Posisi scikit-learn dalam analisis biologis

Scikit-learn adalah pustaka Python untuk pembelajaran mesin, termasuk klasifikasi, regresi, pengelompokan, reduksi dimensi, dan evaluasi model. Pustaka ini terutama bekerja dengan data berbentuk tabel numerik, bukan langsung dengan objek sekuens atau berkas biologis mentah.

Materi sebelumnya membahas bagaimana BioPython membantu membaca dan mengolah sekuens. Dalam alur pembelajaran mesin, hasil pengolahan tersebut perlu diubah menjadi fitur: misalnya panjang sekuens, kandungan GC, frekuensi *k-mer*, atau skor kesamaan terhadap sekuens referensi.

Scikit-learn tidak menggantikan pemrosesan khusus domain. Sebagai contoh, data RNA-seq mentah tetap membutuhkan langkah seperti penghitungan ekspresi dan normalisasi yang sesuai sebelum digunakan untuk pemodelan.

### 2. Matriks fitur, target, dan unit biologis

Masukan utama model biasanya berupa matriks $X$ dengan ukuran $n \times p$, dengan $n$ sebagai jumlah sampel dan $p$ sebagai jumlah fitur. Untuk pembelajaran terawasi, vektor $y$ berisi target setiap sampel.

Contohnya, baris dapat mewakili pasien dan kolom mewakili ekspresi gen. Targetnya mungkin status penyakit untuk klasifikasi, atau respons obat numerik untuk regresi.

Penentuan **unit biologis independen** sangat penting. Sepuluh pengukuran dari satu pasien bukan sepuluh pasien independen; demikian pula, banyak sekuens dari keluarga protein yang sama dapat saling bergantung karena kekerabatan evolusioner.

Sebelum membuat model, tentukan pertanyaan prediksinya secara konkret: apakah model akan digunakan pada pasien baru, laboratorium baru, atau keluarga protein baru? Jawaban ini menentukan cara membagi data dan menilai kemampuan generalisasi.

### 3. Antarmuka estimator yang konsisten

Sebagian besar komponen scikit-learn menggunakan pola antarmuka yang seragam:

- `fit(X, y)` mempelajari parameter dari data pelatihan.
- `transform(X)` mengubah representasi data, misalnya melalui standardisasi.
- `predict(X)` menghasilkan prediksi kelas atau nilai numerik.
- `predict_proba(X)` menghasilkan estimasi probabilitas kelas pada model yang mendukungnya.

Transformasi seperti `StandardScaler` mempelajari rerata dan simpangan baku dari data pelatihan. Salah satu bentuk standardisasinya adalah:

$$
z_{ij} = \frac{x_{ij} - \mu_j}{s_j}
$$

Di sini, $\mu_j$ dan $s_j$ adalah rerata dan simpangan baku fitur $j$ pada data pelatihan. Nilai yang sama kemudian digunakan untuk mentransformasi data validasi atau pengujian, bukan dihitung ulang dari data tersebut.

Standardisasi berguna bagi model yang sensitif terhadap skala, seperti regresi logistik berpenalti, SVM, dan metode berbasis jarak. Model pohon keputusan umumnya tidak memerlukan standardisasi agar dapat membentuk pemisahan fitur.

### 4. Memilih tugas dan model

**Klasifikasi** memprediksi kategori, misalnya jenis jaringan atau status penyakit. **Regresi** memprediksi besaran kontinu, misalnya aktivitas enzim atau konsentrasi metabolit.

**Pengelompokan** mencari kelompok berdasarkan kemiripan tanpa menggunakan label target saat pelatihan. **Reduksi dimensi**, seperti PCA, merangkum variasi data ke sejumlah komponen untuk eksplorasi atau pemodelan lanjutan.

Untuk pemula, regresi logistik merupakan titik awal klasifikasi yang baik karena relatif sederhana dan memiliki regularisasi. Random forest dapat menangkap hubungan nonlinier, tetapi tetap memerlukan evaluasi ketat dan tidak otomatis lebih baik.

Pada data omik, jumlah fitur sering jauh lebih besar daripada jumlah sampel. Kondisi ini meningkatkan risiko *overfitting*, sehingga regularisasi, pembatasan kompleksitas, dan seleksi fitur yang benar menjadi penting.

### 5. Pipeline dan pencegahan kebocoran data

Kebocoran data terjadi ketika informasi yang seharusnya tidak tersedia saat prediksi ikut memengaruhi pelatihan. Contohnya adalah memilih gen menggunakan seluruh data sebelum membagi data menjadi pelatihan dan pengujian.

`Pipeline` merangkai transformasi dan model sebagai satu objek. Ketika pipeline dievaluasi dengan validasi silang, transformasi dipelajari ulang hanya dari bagian pelatihan setiap lipatan.

Urutan umum adalah imputasi nilai hilang, standardisasi, seleksi fitur jika diperlukan, lalu model. Namun, pipeline tidak dapat memperbaiki informasi yang sudah bocor sebelum masuk ke dalamnya, misalnya fitur yang dihitung menggunakan label seluruh sampel.

**Miskonsepsi umum:** “Karena standardisasi tidak menggunakan label, standardisasi boleh dilakukan sebelum pembagian data.”

**Koreksi:** Standardisasi tetap mempelajari distribusi fitur. Untuk evaluasi prediktif yang bersih, parameter transformasi harus berasal dari data pelatihan saja; prinsip serupa berlaku untuk imputasi dan PCA.

### 6. Validasi mengikuti struktur biologis

Pemisahan acak cocok ketika sampel cukup independen dan berasal dari populasi yang relevan dengan penggunaan model. Untuk klasifikasi, stratifikasi membantu mempertahankan proporsi kelas antarsubset.

Jika beberapa sampel berasal dari donor yang sama, gunakan pemisahan berbasis kelompok, misalnya `GroupKFold` atau `StratifiedGroupKFold`. Seluruh sampel dari donor yang sama harus berada pada sisi pemisahan yang sama.

Pada analisis protein, pemisahan acak dapat menempatkan sekuens homolog dekat pada data pelatihan dan pengujian. Jika tujuan akhirnya memprediksi keluarga baru, pemisahan berdasarkan kelompok homologi lebih informatif daripada pemisahan acak.

Validasi silang digunakan untuk pemilihan model dan hiperparameter. Data uji akhir harus tetap terpisah; bila ukuran data terbatas dan banyak keputusan pemodelan dibandingkan, validasi silang tersarang dapat membantu mengurangi bias seleksi.

### 7. Metrik dan interpretasi

Untuk klasifikasi biner, tetapkan terlebih dahulu kelas positif yang relevan secara biologis. Jika kelas positif adalah penyakit, maka *false negative* berarti kasus penyakit yang tidak terdeteksi.

Beberapa metrik penting adalah:

$$
\text{Precision} = \frac{TP}{TP + FP}
$$

$$
\text{Recall} = \frac{TP}{TP + FN}
$$

Precision mengukur proporsi prediksi positif yang benar, sedangkan recall atau sensitivitas mengukur proporsi kasus positif yang terdeteksi. Akurasi dapat tampak tinggi pada data tidak seimbang meskipun model gagal mengenali kelas yang jarang.

ROC-AUC menilai kemampuan pemeringkatan di berbagai ambang keputusan, bukan akurasi pada satu ambang. Pada kelas positif yang jarang, kurva precision–recall dan *average precision* juga penting; interpretasinya bergantung pada prevalensi kelas.

Koefisien atau kepentingan fitur menunjukkan bagaimana model menggunakan data, bukan membuktikan sebab-akibat. Korelasi antarfitur, efek batch, dan variabel perancu dapat membuat fitur tampak prediktif tanpa menjadi penggerak biologis.

<a id="materi-3"></a>

## Tabel dan Diagram

### Komponen analisis dan penggunaannya

| Kebutuhan | Komponen scikit-learn | Contoh biologis | Perhatian utama |
|---|---|---|---|
| Mengisi nilai hilang | `SimpleImputer` | Pengukuran metabolit tidak tersedia | Pahami mekanisme kehilangan data |
| Menyamakan skala | `StandardScaler` | Fitur morfologi dengan satuan berbeda | Pelajari parameter hanya dari data pelatihan |
| Mengurangi dimensi | `PCA` | Eksplorasi profil ekspresi | Variasi terbesar belum tentu sinyal biologis |
| Klasifikasi | `LogisticRegression`, `RandomForestClassifier` | Prediksi status sampel | Ketidakseimbangan kelas dan overfitting |
| Regresi | `Ridge`, `RandomForestRegressor` | Prediksi aktivitas enzim | Satuan target dan rentang prediksi |
| Pengelompokan | `KMeans` | Pengelompokan profil sampel | Kelompok bukan otomatis tipe biologis |
| Validasi kelompok | `GroupKFold` | Beberapa sampel per donor | Kelompok tidak boleh melintasi lipatan |
| Perangkaian proses | `Pipeline` | Prapemrosesan dan klasifikasi | Semua transformasi terpelajari harus tercakup |

### Alur pemodelan yang menjaga data uji

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Fitur dan metadata"]
    B --> C["Pemisahan sesuai unit biologis"]
    C --> D["Data pelatihan"]
    C --> E["Data uji terkunci"]
    D --> F["Validasi silang"]
    F --> G["Fit pipeline per lipatan"]
    G --> H["Pilih hiperparameter"]
    H --> I["Fit ulang pada data pelatihan"]
    I --> J["Evaluasi akhir"]
    E --> J
    J --> K["Interpretasi dan validasi eksternal"]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dimulai dari pertanyaan biologis hingga interpretasi. Simpul menunjukkan keputusan atau tahapan analisis; cabang data uji tetap terpisah sampai evaluasi akhir. Diagram menyederhanakan proses nyata karena pemeriksaan kualitas, penanganan batch, dan validasi biologis dapat memerlukan rancangan tambahan yang spesifik terhadap eksperimen.

<a id="materi-4"></a>

## Contoh Konkret

### Input: fitur morfologi inti sel

Kita menggunakan dataset *Breast Cancer Wisconsin Diagnostic* yang tersedia melalui `load_breast_cancer`. Dataset ini memuat 569 sampel dengan 30 fitur numerik yang diturunkan dari citra inti sel pada aspirasi jarum halus massa payudara.

Fitur mencakup pengukuran seperti radius, tekstur, dan perimeter beserta ringkasannya. Target asli menggunakan kode `0` untuk ganas dan `1` untuk jinak; pada contoh ini, target diubah agar **ganas menjadi kelas positif**.

Dataset ini cocok untuk mempelajari alur klasifikasi, bukan untuk membuktikan kesiapan sistem diagnosis klinis. Pemisahan acak di bawah adalah demonstrasi karena contoh tidak menyediakan metadata lengkap untuk evaluasi lintas donor atau pusat layanan.

### Langkah: pembagian, pipeline, dan pencarian parameter

Kode berikut menggunakan standardisasi dan regresi logistik. Parameter `C` mengendalikan kebalikan kekuatan regularisasi: nilai lebih kecil berarti regularisasi lebih kuat.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import (
    train_test_split, StratifiedKFold, GridSearchCV
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    roc_auc_score, average_precision_score,
    confusion_matrix, classification_report
)

data = load_breast_cancer()
X = data.data
y = (data.target == 0).astype(int)  # 1 = ganas

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

pipeline = Pipeline([
    ("scale", StandardScaler()),
    ("model", LogisticRegression(max_iter=2000))
])

cv = StratifiedKFold(
    n_splits=5, shuffle=True, random_state=42
)

search = GridSearchCV(
    pipeline,
    param_grid={"model__C": [0.01, 0.1, 1, 10]},
    scoring="roc_auc",
    cv=cv
)
search.fit(X_train, y_train)

best_model = search.best_estimator_
positive_column = list(best_model.classes_).index(1)
probability = best_model.predict_proba(X_test)[:, positive_column]
prediction = best_model.predict(X_test)

print("Bentuk data:", X.shape)
print("Parameter terbaik:", search.best_params_)
print("ROC-AUC:", roc_auc_score(y_test, probability))
print("Average precision:", average_precision_score(y_test, probability))
print("Matriks kebingungan:")
print(confusion_matrix(y_test, prediction, labels=[0, 1]))
print(classification_report(
    y_test, prediction,
    labels=[0, 1],
    target_names=["jinak", "ganas"],
    zero_division=0
))
```

`GridSearchCV` membandingkan kandidat `C` melalui validasi silang pada data pelatihan. Karena standardisasi berada dalam pipeline, setiap lipatan memiliki scaler yang dipelajari tanpa melihat data validasinya.

Setelah memilih parameter, `GridSearchCV` secara default melatih ulang pipeline terbaik pada seluruh data pelatihan. Data uji baru digunakan untuk menghitung metrik akhir.

### Hasil: membaca keluaran tanpa mengarang angka

Bentuk data yang dicetak adalah `(569, 30)`. Nilai metrik dan parameter terbaik diperoleh dengan menjalankan kode; angka performa tidak diasumsikan terlebih dahulu.

Dengan urutan label `[0, 1]`, matriks kebingungannya dibaca sebagai berikut:

| Kelas aktual | Prediksi jinak | Prediksi ganas |
|---|---|---|
| Jinak | True negative | False positive |
| Ganas | False negative | True positive |

Perhatikan recall untuk kelas ganas untuk mengetahui berapa banyak sampel ganas yang berhasil terdeteksi. ROC-AUC menambahkan informasi tentang pemeringkatan skor, tetapi tidak menentukan apakah ambang keputusan sudah sesuai dengan kebutuhan klinis.

### Interpretasi biologis

Jika model memisahkan kelas dengan baik pada data uji, hasilnya mendukung bahwa pola morfologi inti sel membawa informasi mengenai label diagnosis dalam dataset ini. Hasil tersebut tidak menunjukkan bahwa satu fitur morfologi menyebabkan keganasan.

Model juga belum tentu bekerja sama baiknya pada citra dari alat, populasi, atau prosedur pengukuran lain. Penggunaan klinis membutuhkan validasi eksternal, penilaian kalibrasi, analisis kesalahan, dan evaluasi konsekuensi keputusan.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Dari sekuens menuju fitur

Keterampilan BioPython dapat digunakan untuk membaca FASTA, memeriksa alfabet sekuens, dan menghitung fitur. Scikit-learn kemudian menggunakan matriks fitur tersebut untuk memprediksi fungsi, kelas protein, atau karakteristik sekuens lainnya.

Representasi menentukan informasi yang tersedia bagi model. Frekuensi *k-mer*, misalnya, merangkum pola lokal tetapi tidak mempertahankan seluruh urutan posisi; model tidak dapat memulihkan informasi yang sudah hilang dari representasi.

### Alignment dan filogeni sebagai dasar validasi

Pairwise alignment dan multiple sequence alignment membantu mengenali kemiripan antarsekuens. Pengetahuan ini penting agar model tidak sekadar mengenali kerabat dekat dari sampel pelatihan.

Analisis filogenetik juga mengingatkan bahwa sampel biologis tidak selalu independen. Evaluasi berdasarkan klad, kelompok homologi, atau spesies dapat lebih sesuai jika tujuan penelitian adalah transfer prediksi ke garis keturunan baru.

### Integrasi dengan eksperimen

Dalam transkriptomik atau proteomik, model dapat membantu memprioritaskan kandidat biomarker. Namun, fitur prediktif harus diperiksa terhadap efek batch, komposisi sel, usia, perlakuan, dan faktor perancu lainnya.

Prediksi yang konsisten adalah awal penyelidikan, bukan akhir pembuktian. Kandidat yang menarik tetap memerlukan pengujian pada kohort independen atau eksperimen fungsional yang relevan.

<a id="materi-6"></a>

## Ringkasan

- Scikit-learn membutuhkan representasi fitur yang sesuai dengan pertanyaan biologis.
- Unit biologis dan hubungan antarsampel menentukan strategi pembagian data.
- `Pipeline` menjaga transformasi terpelajari tetap berada di dalam proses pelatihan dan validasi.
- Metrik harus sesuai dengan kelas positif, ketidakseimbangan data, dan konsekuensi kesalahan.
- Performa prediktif, interpretasi fitur, dan bukti mekanisme biologis merupakan hal berbeda.
- Generalisasi ke populasi, laboratorium, atau keluarga sekuens baru perlu diuji secara khusus.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Anda memiliki ekspresi gen dari tiga biopsi per pasien. Mengapa pembagian acak berdasarkan biopsi dapat memberikan estimasi performa yang terlalu optimistis, dan bagaimana pembagian yang lebih sesuai?
2. Jelaskan mengapa seleksi gen berdasarkan hubungan dengan label harus dilakukan di dalam validasi silang. Apakah masalahnya sama jika seleksi hanya menggunakan variansi fitur?
3. Pada skrining penyakit yang jarang, model memiliki akurasi tinggi tetapi recall kelas penyakit rendah. Jelaskan arti biologis hasil ini dan metrik tambahan yang perlu diperiksa.
4. Modifikasi contoh kode untuk membandingkan dua nilai kekuatan regularisasi tambahan. Jelaskan mengapa data uji tidak boleh digunakan untuk memilih nilai tersebut.
5. Sebuah pengklasifikasi protein berhasil pada pemisahan acak tetapi memburuk ketika diuji pada keluarga protein berbeda. Kaitkan hasil ini dengan homologi, generalisasi, dan rancangan evaluasi.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi resmi scikit-learn:** bagian *User Guide* tentang pipeline, prapemrosesan, validasi silang, evaluasi model, dan *Common pitfalls*.
- **Dokumentasi dataset scikit-learn:** keterangan *Breast Cancer Wisconsin Diagnostic* untuk memahami fitur, target, dan asal data contoh.
- **An Introduction to Statistical Learning**, oleh James, Witten, Hastie, Tibshirani, dan Taylor, edisi dengan aplikasi Python: dasar klasifikasi, regularisasi, dan evaluasi.
- **The Elements of Statistical Learning**, oleh Hastie, Tibshirani, dan Friedman: pembahasan lebih matematis tentang pembelajaran statistik.
- **NCBI GEO:** contoh data ekspresi dan metadata eksperimen untuk melatih kemampuan menilai rancangan studi sebelum pemodelan.
- **UniProt:** anotasi protein yang berguna untuk memahami sumber label, tingkat bukti, dan keterbatasan target prediksi fungsi.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python MachineLearning/02-Sklearn/main.py`

<details><summary>Contoh output</summary>

```text
SCIKIT-LEARN UNTUK ANALISIS BIOLOGIS — simulasi standard library
Tidak mengimpor sklearn; ini implementasi edukatif antarmukanya.
Pertanyaan: dapatkah morfologi sel memprediksi kelas donor baru?
X: 24 sel × 3 fitur; y: kelas 0/1.
Fitur: luas sel (um²), kebulatan (0–1), intensitas (a.u.)
Data sintetis; dua sel per donor, total 12 donor independen.

Latih: D01–D08; uji akhir: D09–D12.
Validasi silang berkelompok: 4 lipatan, 2 donor per validasi.
Setiap lipatan berisi satu donor kontrol dan satu perlakuan.
Scaler di-fit ulang hanya pada data latih setiap lipatan.

alpha=0.01: balanced accuracy CV = 1.000
alpha=0.10: balanced accuracy CV = 1.000
alpha=1.00: balanced accuracy CV = 1.000

Alpha terpilih: 1.0 (skor seri → alpha terbesar).

UJI AKHIR — tidak digunakan untuk memilih alpha
D09: aktual=0, prediksi=0, rata-rata P(kelas 1)=0.327
D10: aktual=1, prediksi=1, rata-rata P(kelas 1)=0.679
D11: aktual=0, prediksi=1, rata-rata P(kelas 1)=0.512
D12: aktual=1, prediksi=0, rata-rata P(kelas 1)=0.472
Akurasi donor: 0.500
Balanced accuracy donor: 0.500
Confusion matrix: baris=aktual, kolom=prediksi; urutan kelas 0, 1
  [1, 1]
  [1, 1]
Baseline selalu kelas 0: balanced accuracy = 0.500.

KOEFISIEN PADA FITUR TERSTANDARDISASI
luas sel (um²): +0.263
kebulatan (0–1): -0.265
intensitas (a.u.): +0.262
Tanda positif menaikkan log-odds kelas 1, fitur lain dianggap tetap.
Koefisien adalah asosiasi prediktif, bukan bukti mekanisme biologis.

BATASAN
- Peluang belum dikalibrasi; rata-rata per donor adalah aturan sederhana.
- Data kecil dan sintetis: metrik bukan estimasi kinerja klinis.
- Validasi ini menguji donor baru, bukan laboratorium baru.
- Studi nyata memerlukan lebih banyak donor dan validasi eksternal.
```

</details>
