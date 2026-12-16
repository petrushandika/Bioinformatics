# Deep Learning untuk Genomik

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

> **Inti materi:** Deep learning membantu mempelajari pola kompleks pada sekuens dan data genomik, tetapi manfaat biologisnya bergantung pada kualitas data, rancangan evaluasi, dan interpretasi yang hati-hati.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menjelaskan representasi sekuens genom sebagai masukan jaringan saraf.
- Membandingkan CNN, RNN, dan Transformer untuk tugas genomik.
- Menyusun alur pelatihan dan evaluasi yang mengurangi kebocoran data biologis.
- Mengimplementasikan model sederhana untuk klasifikasi sekuens DNA.
- Menafsirkan prediksi dan keterbatasan model dalam konteks regulasi gen serta variasi genom.

<a id="materi-2"></a>

## Konsep Utama

### 1. Dari fitur buatan menuju pembelajaran representasi

Pada machine learning klasik, kita sering mengubah sekuens menjadi fitur terlebih dahulu, misalnya frekuensi *k-mer*, kandungan GC, atau skor motif. Model seperti regresi logistik dan random forest kemudian mempelajari hubungan antara fitur tersebut dan target biologis.

Deep learning menggunakan jaringan saraf berlapis untuk mempelajari representasi dari data. Untuk sekuens DNA, lapisan awal dapat mengenali pola lokal menyerupai motif, sedangkan lapisan berikutnya menggabungkan informasi pola dan konteksnya.

Namun, fitur yang dipelajari tidak otomatis merupakan mekanisme biologis. Model juga dapat memanfaatkan artefak eksperimen, komposisi basa, atau perbedaan pemrosesan data yang kebetulan berkorelasi dengan label.

### 2. Jenis tugas dan bentuk target

Tugas genomik dapat dirumuskan sebagai klasifikasi, regresi, atau prediksi terstruktur. Bentuk keluaran menentukan lapisan akhir, fungsi kerugian, dan metrik evaluasi.

Contoh tugas meliputi:

- **Klasifikasi biner:** memprediksi apakah suatu wilayah memiliki sinyal aksesibilitas kromatin.
- **Klasifikasi multilabel:** memprediksi aktivitas satu sekuens pada beberapa jenis sel sekaligus.
- **Regresi:** memprediksi tingkat ekspresi atau intensitas sinyal eksperimen.
- **Prediksi per posisi:** memprediksi profil sinyal sepanjang wilayah genom.

Label biasanya berasal dari eksperimen, bukan langsung dari sekuens. Sebagai contoh, ATAC-seq mengukur aksesibilitas kromatin, sedangkan ChIP-seq menghasilkan informasi pengayaan yang berkaitan dengan protein atau modifikasi histon tertentu.

Label ini mengandung ketidakpastian teknis dan biologis. Wilayah tanpa puncak eksperimen tidak selalu berarti benar-benar tidak aktif; sinyalnya mungkin berada di bawah ambang deteksi atau tidak muncul pada kondisi yang diuji.

### 3. Representasi sekuens DNA

Representasi dasar yang umum adalah **one-hot encoding**. Setiap basa diubah menjadi vektor empat elemen:

| Basa | A | C | G | T |
|---|---:|---:|---:|---:|
| A | 1 | 0 | 0 | 0 |
| C | 0 | 1 | 0 | 0 |
| G | 0 | 0 | 1 | 0 |
| T | 0 | 0 | 0 | 1 |

Sekuens sepanjang $L$ dapat direpresentasikan sebagai matriks berukuran $L \times 4$. Beberapa pustaka menggunakan urutan dimensi berbeda; `Conv1d` pada PyTorch umumnya menerima bentuk `(batch, kanal, panjang)`.

Basa ambigu seperti `N` memerlukan kebijakan eksplisit, misalnya vektor nol atau representasi probabilistik. Jika padding juga menggunakan nol, model tidak dapat membedakannya dari `N` tanpa informasi tambahan.

Representasi lain mencakup token *k-mer* dan *embedding* yang dipelajari. Embedding dapat dilatih melalui prediksi token yang disembunyikan pada banyak sekuens, kemudian disesuaikan untuk tugas berlabel melalui *fine-tuning*.

### 4. Arsitektur utama

#### CNN: mendeteksi pola lokal

**Convolutional neural network** atau CNN menggunakan filter yang bergerak sepanjang sekuens. Secara sederhana, aktivasi satu filter pada posisi $i$ adalah:

$$
h_i = \operatorname{ReLU}\left(
b + \sum_{j=0}^{k-1}\sum_{c=1}^{4}W_{j,c}X_{i+j,c}
\right)
$$

Di sini, $k$ adalah panjang filter, $W$ adalah bobot yang dipelajari, dan $X$ adalah masukan one-hot. Filter dapat belajar memberikan aktivasi tinggi pada pola tertentu, tetapi tidak setiap filter memiliki interpretasi motif yang jelas.

*Max pooling* merangkum aktivasi tertinggi, sehingga membantu mendeteksi keberadaan pola di berbagai posisi. Sebaliknya, pooling dapat menghilangkan informasi posisi dan jumlah kemunculan motif.

#### RNN: memproses urutan bertahap

**Recurrent neural network**, termasuk LSTM dan GRU, memproses urutan melalui keadaan internal yang diperbarui pada setiap posisi. Pendekatan ini dapat menangkap konteks berurutan, tetapi pemrosesan sekuens panjang lebih sulit diparalelkan.

RNN tetap berguna untuk memahami pemodelan urutan, meskipun CNN dan Transformer banyak digunakan dalam aplikasi genomik modern.

#### Transformer: menghubungkan posisi dalam konteks

Transformer menggunakan *self-attention* untuk menggabungkan informasi dari berbagai posisi. Informasi posisi juga diperlukan agar model dapat membedakan susunan token.

Mekanisme ini mendukung pemodelan hubungan antardaerah yang berjauhan dalam masukan. Namun, self-attention penuh memiliki biaya komputasi yang meningkat secara kuadratik terhadap panjang urutan; berbagai pendekatan efisien digunakan untuk konteks panjang.

### 5. Pelatihan dan fungsi kerugian

Pada klasifikasi biner, keluaran logit $z$ diubah menjadi probabilitas melalui sigmoid:

$$
\hat{p} = \frac{1}{1+e^{-z}}
$$

Fungsi kerugian yang umum adalah *binary cross-entropy*:

$$
\mathcal{L}
=
-\frac{1}{N}\sum_{i=1}^{N}
\left[
y_i\log \hat{p}_i
+
(1-y_i)\log(1-\hat{p}_i)
\right]
$$

Bobot diperbarui menggunakan *backpropagation* dan optimizer, misalnya Adam. Implementasi seperti `BCEWithLogitsLoss` menggabungkan sigmoid dan perhitungan kerugian secara numerik lebih stabil.

*Dropout*, pembatasan kompleksitas model, dan *early stopping* dapat mengurangi overfitting. Akan tetapi, regularisasi tidak dapat memperbaiki label yang salah atau pembagian data yang bocor.

### 6. Pembagian data harus mengikuti struktur biologis

Pemisahan acak per baris sering terlalu optimistis untuk genomik. Dua jendela yang bertumpang tindih, sekuens homolog, atau pengukuran dari individu yang sama dapat muncul pada subset berbeda sehingga model diuji pada contoh yang sangat mirip dengan data latih.

Strategi pemisahan harus disesuaikan dengan pertanyaan:

- **Generalisasi ke wilayah genom baru:** gunakan pemisahan berdasarkan kromosom atau blok genom.
- **Generalisasi ke individu baru:** kelompokkan berdasarkan individu.
- **Generalisasi ke keluarga sekuens baru:** pertimbangkan pengelompokan berdasarkan kemiripan.
- **Generalisasi lintas laboratorium atau kondisi:** gunakan evaluasi eksternal yang sesuai.

Pemisahan kromosom mengurangi kebocoran akibat kedekatan posisi, tetapi tidak menjamin bebas kemiripan karena elemen berulang dan homologi dapat melintasi kromosom. Data validasi dipakai untuk pemilihan model; data uji disimpan untuk evaluasi akhir.

Augmentasi, misalnya komplemen balik, dilakukan setelah pembagian data. Transformasi ini hanya layak jika target memang tidak berubah terhadap orientasi; untuk target spesifik untai, label atau kanal keluaran juga harus ditransformasikan dengan benar.

### 7. Evaluasi, interpretasi, dan miskonsepsi

Akurasi dapat menyesatkan ketika kelas positif jarang. Gunakan metrik yang sesuai:

- **AUROC:** kemampuan mengurutkan positif di atas negatif.
- **Kurva precision–recall dan average precision:** membantu mengevaluasi kelas positif yang jarang.
- **Precision dan recall pada ambang tertentu:** relevan untuk memilih kandidat eksperimen.
- **Kalibrasi:** kesesuaian probabilitas prediksi dengan frekuensi kejadian sebenarnya.

*Average precision* dan luas kurva precision–recall dengan integrasi trapezoidal berkaitan, tetapi tidak identik. Interpretasinya juga dipengaruhi prevalensi kelas positif, sehingga perbandingan antardataset perlu hati-hati.

Untuk interpretasi, kita dapat menggunakan mutagenesis *in silico*, gradien, atau metode atribusi lain. Pada mutagenesis *in silico*, basa diganti satu per satu dan perubahan prediksi dicatat.

**Miskonsepsi umum:** “Basa dengan skor atribusi tinggi pasti menyebabkan perubahan fungsi biologis.”

**Koreksi:** atribusi menjelaskan sensitivitas model, bukan membuktikan kausalitas biologis. Hipotesis tersebut tetap memerlukan pembandingan dengan anotasi, analisis tambahan, dan bila memungkinkan eksperimen perturbasi.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan pendekatan

| Pendekatan | Masukan umum | Kekuatan | Keterbatasan utama |
|---|---|---|---|
| Regresi logistik berbasis *k-mer* | Frekuensi *k-mer* | Baseline sederhana dan mudah diperiksa | Interaksi kompleks memerlukan fitur tambahan |
| CNN | DNA one-hot | Efisien untuk pola lokal | Konteks terbatas oleh rancangan jaringan |
| LSTM/GRU | Urutan vektor | Memodelkan konteks berurutan | Pemrosesan panjang relatif sulit diparalelkan |
| Transformer | Token atau embedding | Menggabungkan informasi lintas posisi | Kebutuhan komputasi dan data dapat besar |
| Model pralatih | Token sesuai model | Transfer representasi ke tugas baru | Transfer tidak selalu cocok dengan domain target |

### Alur analisis yang menghindari kebocoran

```mermaid
flowchart TD
    A[Sekuens dan label] --> B[QC dan deduplikasi]
    B --> C[Split biologis]
    C --> D[Data latih]
    C --> E[Data validasi]
    C --> F[Data uji terkunci]
    D --> G[Encoding dan augmentasi]
    G --> H[Pelatihan model]
    H --> I[Evaluasi validasi]
    E --> I
    I --> J[Pilih model]
    J --> K[Evaluasi akhir]
    F --> K
    K --> L[Interpretasi biologis]
    L --> M[Validasi independen]
```

**Cara membaca diagram:** alur bergerak dari atas ke bawah. Simpul menunjukkan tahap pengolahan atau subset data; cabang setelah pembagian menegaskan perbedaan peran data latih, validasi, dan uji. Diagram menyederhanakan proses iteratif penyetelan model dan tidak menampilkan seluruh pemeriksaan kualitas maupun kemungkinan sumber kebocoran.

<a id="materi-4"></a>

## Contoh Konkret

### Pertanyaan dan input

Kita ingin menguji apakah CNN sederhana dapat mengenali keberadaan pola DNA pendek. Untuk latihan terkontrol, digunakan **data sintetis**, bukan data eksperimen: sekuens sepanjang 100 basa, dengan motif `CACGTG` disisipkan pada contoh berlabel positif.

Motif ini berkaitan dengan pola E-box yang dikenali sejumlah faktor transkripsi. Namun, label simulasi hanya menyatakan penyisipan motif, bukan pengikatan protein atau aktivitas enhancer.

### Langkah implementasi

Kode berikut membuat data, melakukan one-hot encoding, melatih CNN, memilih model berdasarkan validasi, lalu mengevaluasi data uji.

```python
import copy
import numpy as np
import torch
from torch import nn
from sklearn.metrics import average_precision_score, roc_auc_score

rng = np.random.default_rng(7)
torch.manual_seed(7)

n, length = 1000, 100
dna = rng.integers(0, 4, size=(n, length))  # A=0, C=1, G=2, T=3
labels = np.tile([0, 1], n // 2)
rng.shuffle(labels)
motif = np.array([1, 0, 1, 2, 3, 2])  # CACGTG

for i in np.flatnonzero(labels):
    start = rng.integers(0, length - len(motif) + 1)
    dna[i, start:start + len(motif)] = motif

X = torch.tensor(np.eye(4, dtype=np.float32)[dna]).transpose(1, 2)
y = torch.tensor(labels, dtype=torch.float32)

idx = rng.permutation(n)
train, valid, test = map(torch.as_tensor,
                         (idx[:600], idx[600:800], idx[800:]))

model = nn.Sequential(
    nn.Conv1d(4, 32, kernel_size=6),
    nn.ReLU(),
    nn.AdaptiveMaxPool1d(1),
    nn.Flatten(),
    nn.Linear(32, 1)
)
loss_fn = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.003)
best_loss, best_state = float("inf"), None

for epoch in range(20):
    model.train()
    for batch in train[torch.randperm(len(train))].split(64):
        loss = loss_fn(model(X[batch]).squeeze(1), y[batch])
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.no_grad():
        val_loss = loss_fn(model(X[valid]).squeeze(1), y[valid]).item()
    if val_loss < best_loss:
        best_loss = val_loss
        best_state = copy.deepcopy(model.state_dict())

model.load_state_dict(best_state)
model.eval()
with torch.no_grad():
    probabilities = model(X[test]).squeeze(1).sigmoid().numpy()

truth = y[test].numpy()
print("AUROC:", roc_auc_score(truth, probabilities))
print("Average precision:", average_precision_score(truth, probabilities))
```

Pembagian acak digunakan karena sekuens sintetis dihasilkan secara independen, bukan berasal dari jendela genom bertumpang tindih. Untuk data nyata, gantilah strategi ini dengan pembagian biologis yang sesuai.

### Hasil dan interpretasi biologis

Hasil eksekusi berupa AUROC dan average precision pada data uji. Nilainya harus diperoleh dengan menjalankan kode; tidak ada skor numerik yang diasumsikan di sini.

Jika model berhasil, hasilnya menunjukkan bahwa arsitektur dan prosedur pelatihan dapat menangkap sinyal yang disisipkan. Beberapa sekuens negatif mungkin mengandung motif secara kebetulan, sehingga label “negatif” tidak menjamin ketiadaan motif.

Lakukan pemeriksaan tambahan dengan mengganti motif pada sekuens positif, lalu mengukur perubahan prediksi. Bandingkan pula dengan baseline pencarian motif eksak dan regresi logistik berbasis *k-mer*; tugas sederhana belum tentu memerlukan deep learning.

Secara biologis, keberadaan motif tidak cukup untuk menyimpulkan pengikatan faktor transkripsi. Aksesibilitas kromatin, faktor pendamping, konteks sekuens, dan kondisi sel turut memengaruhi fungsi.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Melengkapi analisis sekuens dan alignment

Keterampilan Python digunakan untuk membaca FASTA, mengekstraksi sekuens dari koordinat genom, dan memeriksa kualitas input. Pairwise alignment dan multiple sequence alignment membantu mendeteksi homologi serta menilai apakah kemiripan antarsubset berpotensi menyebabkan kebocoran.

Filogenetik membantu memahami ketidakmandirian sampel lintas spesies. Kinerja pada spesies yang sangat berkerabat tidak otomatis mencerminkan generalisasi ke kelompok evolusioner yang jauh.

### Menghubungkan prediksi dengan variasi genom

Untuk menilai varian, model dapat dijalankan pada sekuens referensi dan alternatif dalam konteks yang sama:

$$
\Delta f = f(x_{\mathrm{alternatif}})-f(x_{\mathrm{referensi}})
$$

Nilai tersebut merupakan perubahan prediksi model, bukan otomatis ukuran patogenisitas. Penafsiran membutuhkan informasi jaringan, target gen, frekuensi populasi, dan bukti fungsional yang relevan.

Praktik scikit-learn tetap penting untuk baseline, metrik, dan validasi. Selalu catat versi rakitan genom, sumber anotasi, koordinat, dan pemrosesan data agar analisis dapat direproduksi.

<a id="materi-6"></a>

## Ringkasan

- Deep learning mempelajari representasi sekuens untuk klasifikasi, regresi, dan prediksi per posisi.
- CNN cocok untuk pola lokal; RNN dan Transformer menawarkan cara berbeda untuk memodelkan konteks.
- Label eksperimen dan rancangan pembagian data sama pentingnya dengan arsitektur.
- Evaluasi harus mempertimbangkan ketidakseimbangan kelas, kalibrasi, dan tujuan penggunaan.
- Atribusi serta prediksi efek varian menghasilkan hipotesis, bukan bukti kausal.
- Baseline sederhana dan validasi independen diperlukan untuk menilai manfaat nyata model.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Bagaimana bentuk tensor one-hot untuk 32 sekuens sepanjang 200 basa jika digunakan sebagai masukan `Conv1d` PyTorch? Jelaskan arti setiap dimensinya.
2. Mengapa pemisahan acak terhadap jendela genom bertumpang tindih dapat menghasilkan evaluasi terlalu optimistis? Usulkan strategi pembagian yang lebih tepat.
3. Apa konsekuensi penggunaan global max pooling jika label dipengaruhi oleh jumlah motif atau jarak antarmotif?
4. Modifikasi contoh sintetis agar kelas positif lebih jarang. Bandingkan akurasi, AUROC, dan average precision, lalu jelaskan perbedaannya.
5. Sebuah varian menurunkan prediksi aktivitas sekuens. Bukti tambahan apa yang diperlukan sebelum menyimpulkan bahwa varian tersebut mengganggu fungsi regulasi dan relevan terhadap penyakit?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Goodfellow, Bengio, dan Courville, *Deep Learning*.** Dasar jaringan saraf, optimisasi, CNN, dan regularisasi.
- **Dokumentasi resmi PyTorch.** Tensor, `Conv1d`, fungsi kerugian, serta penyimpanan model.
- **Dokumentasi scikit-learn.** Evaluasi klasifikasi, kurva precision–recall, kalibrasi, dan pemisahan berbasis kelompok.
- **ENCODE Project.** Data serta penjelasan eksperimen genomik fungsional.
- **NCBI GEO.** Repositori data eksperimen genomik untuk menelaah label dan metadata.
- **Ensembl dan UCSC Genome Browser.** Konteks genom, anotasi gen, serta pemeriksaan wilayah dan varian.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python MachineLearning/03-Deep-Learning/main.py`

<details><summary>Contoh output</summary>

```text
=== Deep Learning untuk Genomik | MachineLearning ===
Demo sintetis: mengenali motif ACG, bukan aktivitas gen nyata.
Negatif memakai AGC: pasangan memiliki kandungan GC yang sama.

One-hot ACGTN, bentuk 5 x 4; kanal=ACGT:
  A: [1.0, 0.0, 0.0, 0.0]
  C: [0.0, 1.0, 0.0, 0.0]
  G: [0.0, 0.0, 1.0, 0.0]
  T: [0.0, 0.0, 0.0, 1.0]
  N: [0.0, 0.0, 0.0, 0.0]
N = vektor nol; demo tidak memakai padding dan model dilatih pada A/C/G/T.

Evaluasi berbasis kelompok latar, bukan acak per sekuens turunan.
Jumlah contoh: latih=36, validasi=18, uji=18.
Semua partisi seimbang; baseline kelas konstan = akurasi 50%.
Arsitektur: 6 filter lebar 3 -> ReLU -> max pooling -> sigmoid.
Awal latih: loss=0.7031; akurasi=50.0%; presisi=50.0%; recall=100.0%
             TP=18, TN=0, FP=18, FN=0

Pelatihan berhenti pada epoch 160; checkpoint validasi terbaik: epoch 160.
Latih     : loss=0.0015; akurasi=100.0%; presisi=100.0%; recall=100.0%
             TP=18, TN=18, FP=0, FN=0
Validasi  : loss=0.0018; akurasi=100.0%; presisi=100.0%; recall=100.0%
             TP=9, TN=9, FP=0, FN=0
Uji       : loss=0.0019; akurasi=100.0%; presisi=100.0%; recall=100.0%
             TP=9, TN=9, FP=0, FN=0

Interpretasi: tiga substitusi dengan penurunan skor terbesar
Sekuens: ATACGGAACCTTAATTGGCC; P(positif)=0.998
  Posisi  3, A>C: P=0.471; perubahan=-0.526
  Posisi  3, A>G: P=0.471; perubahan=-0.526
  Posisi  3, A>T: P=0.471; perubahan=-0.526
Ini sensitivitas model, bukan bukti efek biologis atau patogenisitas.

Perbandingan arsitektur:
- CNN: efisien untuk motif lokal; pooling mengurangi informasi posisi.
- RNN: membaca urutan bertahap; konteks panjang bisa sulit dipelajari.
- Transformer: attention menangkap relasi jauh, tetapi lebih mahal.

Batasan dan praktik genomik nyata:
- Label demo berasal dari aturan motif, bukan ATAC-seq atau ChIP-seq.
- Pisahkan lokus, donor, kromosom, dan kelompok homolog sesuai tujuan.
- Pembagian kelompok ini tidak menjamin bebas kemiripan biologis.
- Fit prapemrosesan hanya pada latih; pilih model memakai validasi.
- Evaluasi nyata perlu ketidakpastian, kalibrasi, dan data eksternal.
- Pola yang dipelajari bisa berupa artefak; validasi eksperimen tetap perlu.
```

</details>
