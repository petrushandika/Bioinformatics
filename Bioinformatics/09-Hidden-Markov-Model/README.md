# Hidden Markov Model untuk Analisis Sekuens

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

> **Inti materi:** Hidden Markov Model membantu menghubungkan sekuens biologis yang dapat diamati dengan keadaan biologis tersembunyi, seperti wilayah genom atau posisi dalam keluarga protein.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan komponen Hidden Markov Model (HMM), termasuk keadaan tersembunyi, observasi, transisi, dan emisi.
- Membedakan masalah evaluasi probabilitas, penentuan jalur keadaan, dan pembelajaran parameter.
- Menggunakan algoritma Viterbi sederhana untuk memberi label pada sekuens DNA.
- Menjelaskan penggunaan HMM dan *profile HMM* dalam analisis genom dan protein.
- Menilai hasil prediksi HMM dengan mempertimbangkan asumsi model, ketidakpastian, dan bukti biologis pendukung.

<a id="materi-2"></a>

## Konsep Utama

### Dari sekuens teramati menuju keadaan tersembunyi

Sekuens DNA memberikan urutan basa, tetapi tidak secara langsung memberi tahu fungsi setiap bagiannya. Misalnya, suatu wilayah mungkin memiliki komposisi basa berbeda dari wilayah di sekitarnya, atau merupakan bagian dari ekson, intron, maupun daerah antargen.

HMM memisahkan dua hal: **observasi**, yaitu data yang terlihat, dan **keadaan tersembunyi**, yaitu kategori yang ingin disimpulkan. Dalam model DNA sederhana, observasinya adalah A, C, G, dan T, sedangkan keadaan tersembunyinya dapat berupa wilayah kaya AT dan wilayah kaya GC.

Model tersebut bersifat probabilistik: satu basa tidak menentukan keadaan secara pasti. Basa G masih dapat muncul di wilayah kaya AT, hanya dengan probabilitas yang lebih kecil menurut model.

### Komponen matematis HMM

Misalkan sekuens observasi adalah $X=(x_1,\ldots,x_T)$ dan sekuens keadaan tersembunyi adalah $Z=(z_1,\ldots,z_T)$. Di sini, $T$ merupakan panjang sekuens dan terdapat $K$ kemungkinan keadaan.

Parameter utama HMM ditulis sebagai $\lambda=(\pi,A,B)$:

- $\pi_i=P(z_1=i)$: probabilitas awal keadaan $i$.
- $a_{ij}=P(z_t=j\mid z_{t-1}=i)$: probabilitas transisi dari keadaan $i$ ke keadaan $j$.
- $b_i(x)=P(x_t=x\mid z_t=i)$: probabilitas keadaan $i$ menghasilkan observasi $x$, disebut probabilitas emisi.

Setiap distribusi harus ternormalisasi. Jumlah seluruh probabilitas awal adalah satu, jumlah setiap baris matriks transisi adalah satu, dan jumlah probabilitas emisi suatu keadaan atas seluruh simbol yang mungkin juga satu.

Untuk HMM standar tanpa keadaan akhir eksplisit, probabilitas gabungan observasi dan jalur keadaan adalah:

$$
P(X,Z\mid\lambda)
=
\pi_{z_1}b_{z_1}(x_1)
\prod_{t=2}^{T}
a_{z_{t-1},z_t}b_{z_t}(x_t).
$$

Persamaan ini menyatakan bahwa peluang suatu penjelasan bergantung pada keadaan awal, perpindahan antarkeadaan, serta kecocokan setiap observasi dengan keadaan yang menghasilkannya.

### Asumsi Markov dan independensi emisi

Pada HMM orde pertama, keadaan saat ini hanya bergantung pada keadaan sebelumnya:

$$
P(z_t\mid z_1,\ldots,z_{t-1})
=
P(z_t\mid z_{t-1}).
$$

Selain itu, observasi pada posisi $t$ dianggap hanya bergantung pada keadaan di posisi tersebut. Setelah keadaan diketahui, model tidak menambahkan ketergantungan langsung antara observasi saat ini dengan observasi sebelumnya.

Asumsi tersebut membuat perhitungan efisien, tetapi merupakan penyederhanaan biologi. Contohnya, struktur kodon, ketergantungan antarbasa, dan pola panjang ekson mungkin memerlukan beberapa keadaan tambahan atau model yang lebih kaya.

Dalam HMM homogen, probabilitas transisi juga tidak berubah menurut posisi. Keadaan yang dapat bertransisi ke dirinya sendiri menghasilkan distribusi panjang tinggal yang geometrik, sehingga tidak semua pola panjang wilayah biologis dapat dimodelkan dengan baik.

### Tiga persoalan utama dalam HMM

**Evaluasi:** seberapa besar probabilitas model menghasilkan sekuens observasi? Besaran yang dicari adalah $P(X\mid\lambda)$, yaitu penjumlahan probabilitas gabungan atas semua jalur keadaan yang mungkin.

**Dekode:** jalur keadaan mana yang paling mungkin menjelaskan observasi? Algoritma Viterbi mencari satu jalur terbaik:

$$
Z^*=\arg\max_Z P(Z\mid X,\lambda)
=\arg\max_Z P(X,Z\mid\lambda).
$$

Kesetaraan tersebut berlaku karena $P(X\mid\lambda)$ tidak berubah ketika jalur $Z$ dibandingkan untuk observasi dan model yang sama.

**Pembelajaran:** parameter apa yang paling sesuai dengan data? Jika label keadaan tersedia, parameter dapat diperkirakan dari hitungan transisi dan emisi; jika tidak tersedia, pendekatan seperti Baum–Welch dapat digunakan.

### Forward, Viterbi, dan forward–backward

Algoritma **forward** menjumlahkan kontribusi semua jalur secara efisien. Definisikan $\alpha_t(j)$ sebagai probabilitas observasi hingga posisi $t$ sekaligus berada di keadaan $j$:

$$
\alpha_1(j)=\pi_j b_j(x_1),
$$

$$
\alpha_t(j)
=
b_j(x_t)\sum_i \alpha_{t-1}(i)a_{ij}.
$$

Probabilitas seluruh sekuens diperoleh melalui $P(X\mid\lambda)=\sum_j\alpha_T(j)$. Penjumlahan ini menghindari pemeriksaan setiap jalur secara terpisah.

Algoritma **Viterbi** menggunakan struktur serupa, tetapi mengganti penjumlahan dengan maksimum:

$$
\delta_t(j)
=
b_j(x_t)\max_i\left[\delta_{t-1}(i)a_{ij}\right].
$$

Predecessor yang menghasilkan maksimum disimpan agar jalur terbaik dapat direkonstruksi. Untuk transisi yang menghubungkan semua pasangan keadaan, kompleksitas waktunya adalah $O(TK^2)$.

Sementara itu, **forward–backward** menghitung probabilitas posterior keadaan pada setiap posisi, seperti $P(z_t=i\mid X,\lambda)$. Informasi ini berguna untuk menilai ketidakpastian: sebuah posisi mungkin mendukung dua keadaan dengan probabilitas hampir sama.

Memilih keadaan berposterior terbesar pada setiap posisi tidak selalu menghasilkan jalur Viterbi. Bahkan, jika ada transisi yang dilarang, pilihan per posisi tersebut dapat membentuk jalur yang tidak diizinkan model.

### Pembelajaran parameter dan stabilitas numerik

Dalam pembelajaran terawasi, transisi dan emisi dapat diperkirakan dari data berlabel. *Pseudocount* dapat ditambahkan agar peristiwa yang belum terlihat dalam data pelatihan tidak otomatis memperoleh probabilitas nol.

Baum–Welch merupakan bentuk algoritma *expectation–maximization*. Algoritma ini memperbarui parameter berdasarkan ekspektasi jumlah transisi dan emisi, tetapi tidak menjamin menemukan optimum global; hasilnya dipengaruhi inisialisasi.

Perkalian banyak probabilitas kecil dapat mengalami *underflow*. Karena itu, implementasi biasanya menggunakan skala ulang atau ruang log; pada Viterbi, perkalian menjadi penjumlahan, sedangkan penjumlahan probabilitas dalam forward memerlukan teknik seperti *log-sum-exp*.

### Miskonsepsi umum: jalur terbaik berarti pasti benar

**Miskonsepsi:** jika Viterbi memberi label suatu bagian sebagai ekson atau domain protein, label tersebut pasti benar secara biologis.

**Koreksi:** Viterbi hanya memberikan jalur paling mungkin menurut model dan parameter yang digunakan. Model yang tidak sesuai, data pelatihan yang bias, atau sekuens yang berbeda dari data pelatihan dapat menghasilkan prediksi keliru; bukti tambahan tetap diperlukan.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan persoalan komputasi

| Persoalan | Pertanyaan | Metode umum | Hasil |
|---|---|---|---|
| Evaluasi | Seberapa mungkin sekuens di bawah model? | Forward | $P(X\mid\lambda)$ |
| Dekode jalur | Jalur keadaan mana yang paling mungkin? | Viterbi | Satu jalur keadaan |
| Inferensi per posisi | Seberapa kuat dukungan untuk tiap keadaan? | Forward–backward | Posterior per posisi |
| Pembelajaran | Parameter apa yang sesuai dengan data? | Hitungan berlabel atau Baum–Welch | Parameter model |

Probabilitas observasi saja tidak otomatis menjadi ukuran signifikansi biologis. Dalam pencarian keluarga sekuens, skor sering dibandingkan dengan model latar dan dikalibrasi oleh perangkat lunak.

### Alur analisis sekuens menggunakan HMM

```mermaid
flowchart TD
    A["Sekuens dan metadata"] --> B["Validasi input"]
    B --> C["Model HMM"]
    D["Data pelatihan"] --> E["Estimasi parameter"]
    E --> C
    C --> F["Forward"]
    C --> G["Viterbi"]
    C --> H["Forward-backward"]
    F --> I["Probabilitas sekuens"]
    G --> J["Jalur keadaan"]
    H --> K["Posterior posisi"]
    I --> L["Evaluasi biologis"]
    J --> L
    K --> L
```

**Cara membaca diagram:** alur dibaca dari atas ke bawah. Simpul awal mewakili input dan penyiapan model, cabang tengah menunjukkan tiga jenis inferensi, dan simpul akhir menunjukkan evaluasi hasil dengan konteks biologis. Diagram menyederhanakan proses: ketiga algoritma tidak selalu harus dijalankan, dan pemisahan data pelatihan serta pengujian tidak ditampilkan.

<a id="materi-4"></a>

## Contoh Konkret

### Input: DNA pendek dan dua keadaan

Gunakan sekuens ilustratif `AAGCGC` dengan dua keadaan: **L**, untuk wilayah dengan peluang emisi GC rendah, dan **H**, untuk wilayah dengan peluang emisi GC tinggi. Semua angka berikut adalah parameter contoh, bukan estimasi dari organisme tertentu.

Probabilitas awal adalah $\pi_L=\pi_H=0{,}5$.

| Keadaan asal | Ke L | Ke H |
|---|---:|---:|
| L | 0,8 | 0,2 |
| H | 0,2 | 0,8 |

| Keadaan | A | C | G | T |
|---|---:|---:|---:|---:|
| L | 0,4 | 0,1 | 0,1 | 0,4 |
| H | 0,1 | 0,4 | 0,4 | 0,1 |

Probabilitas bertahan sebesar 0,8 membuat model cenderung membentuk wilayah berurutan, bukan berganti keadaan pada setiap basa. Namun, kecenderungan tersebut tetap dapat dikalahkan oleh bukti emisi.

### Langkah: menghitung jalur dengan Viterbi

Pada basa pertama, A, skor awal untuk L adalah $0{,}5\times0{,}4=0{,}2$, sedangkan untuk H adalah $0{,}5\times0{,}1=0{,}05$. Posisi berikutnya dihitung dengan membandingkan semua kemungkinan keadaan pendahulu.

Kode Python berikut bekerja dalam ruang log dan menyimpan pendahulu terbaik untuk rekonstruksi jalur.

```python
from math import log, exp

seq = "AAGCGC"
states = ["L", "H"]
initial = {"L": 0.5, "H": 0.5}
trans = {
    "L": {"L": 0.8, "H": 0.2},
    "H": {"L": 0.2, "H": 0.8},
}
emit = {
    "L": {"A": 0.4, "C": 0.1, "G": 0.1, "T": 0.4},
    "H": {"A": 0.1, "C": 0.4, "G": 0.4, "T": 0.1},
}

score = {
    s: log(initial[s]) + log(emit[s][seq[0]])
    for s in states
}
back = []

for base in seq[1:]:
    new_score, previous = {}, {}
    for s in states:
        best = max(states, key=lambda p: score[p] + log(trans[p][s]))
        new_score[s] = (
            score[best] + log(trans[best][s]) + log(emit[s][base])
        )
        previous[s] = best
    score = new_score
    back.append(previous)

last = max(states, key=score.get)
path = [last]
for previous in reversed(back):
    path.append(previous[path[-1]])
path.reverse()

print(" ".join(path))
print(f"{exp(score[last]):.10f}")
```

Kode ini mengasumsikan sekuens tidak kosong, hanya berisi A/C/G/T, dan semua probabilitas positif. Data nyata perlu divalidasi terlebih dahulu, termasuk penanganan simbol ambigu seperti `N`.

### Hasil dan interpretasi biologis

Hasilnya adalah:

```text
L L H H H H
0.0001677722
```

| Posisi | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Basa | A | A | G | C | G | C |
| Keadaan Viterbi | L | L | H | H | H | H |

Model menempatkan dua basa awal pada keadaan L dan empat basa terakhir pada keadaan H. Dengan demikian, model mendeteksi perubahan komposisi yang konsisten dengan parameter contoh.

Angka yang dicetak adalah probabilitas gabungan jalur terbaik dan observasi, $P(X,Z^*\mid\lambda)$, bukan probabilitas posterior jalur tersebut. Angka itu juga bukan $P(X\mid\lambda)$, karena probabilitas observasi harus menjumlahkan kontribusi semua jalur.

Secara biologis, hasil ini hanya mendukung segmentasi komposisi basa. Sekuens enam basa dan model dua keadaan tidak cukup untuk menyimpulkan keberadaan gen, promoter, atau pulau CpG.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Anotasi gen dan segmentasi genom

HMM dapat menggunakan keadaan yang merepresentasikan bagian gen, seperti ekson, intron, atau daerah antargen. Model yang lebih realistis dapat membedakan fase kodon dan memasukkan pola di sekitar situs penyambungan.

Namun, komposisi basa saja tidak cukup untuk anotasi yang andal. Bukti transkrip, kesamaan protein, dan informasi biologis lain dapat digunakan untuk mendukung atau mengevaluasi prediksi.

### Profile HMM untuk keluarga protein

*Profile HMM* merepresentasikan pola konservasi pada suatu keluarga sekuens, biasanya berdasarkan *multiple sequence alignment*. Keadaan *match* memodelkan posisi alignment, *insert* memodelkan residu tambahan, dan *delete* melewati posisi model tanpa menghasilkan residu.

Distribusi emisi pada posisi *match* menangkap kecenderungan asam amino yang berbeda antarkolom. Berbeda dari model komposisi dua keadaan, struktur ini mempertahankan informasi urutan posisi dalam keluarga protein.

HMMER merupakan perangkat lunak yang umum digunakan untuk membangun dan menelusuri *profile HMM*. Hasil pencarian perlu dibaca bersama skor, nilai E, cakupan alignment, serta kemungkinan keberadaan beberapa domain dalam satu protein.

### Menghubungkan dengan keterampilan sebelumnya

FASTA dapat menjadi input sekuens, sedangkan anotasi pada GenBank dapat membantu menyiapkan contoh berlabel. Basis data seperti UniProt dan Ensembl menyediakan sekuens serta anotasi yang dapat mendukung pelatihan dan evaluasi, dengan tetap memperhatikan kualitas anotasinya.

Linux dan shell membantu menjalankan analisis berulang, SQL membantu mengelola hasil, dan R dapat digunakan untuk visualisasi serta evaluasi. Untuk menghindari kebocoran informasi, sekuens yang sangat mirip sebaiknya tidak tersebar sembarangan antara data pelatihan dan pengujian.

Evaluasi harus sesuai tugas: prediksi keadaan dapat dinilai menggunakan precision dan recall per basa atau per segmen. Nilai E pada pencarian basis data bukan probabilitas bahwa anotasi biologis salah dan tidak boleh ditafsirkan begitu saja sebagai p-value.

<a id="materi-6"></a>

## Ringkasan

- HMM menghubungkan observasi sekuens dengan keadaan tersembunyi melalui probabilitas awal, transisi, dan emisi.
- Forward menghitung probabilitas observasi; Viterbi mencari jalur terbaik; forward–backward menghitung posterior keadaan.
- Parameter dapat dipelajari dari data berlabel atau dengan pendekatan seperti Baum–Welch.
- Ruang log dan skala ulang membantu mencegah masalah numerik pada sekuens panjang.
- Interpretasi hasil harus mempertimbangkan asumsi model, kualitas data, ketidakpastian, dan bukti biologis tambahan.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Pada model DNA dua keadaan di atas, jelaskan perbedaan antara observasi, keadaan tersembunyi, probabilitas transisi, dan probabilitas emisi.
2. Hitung skor Viterbi untuk keadaan L dan H setelah membaca dua basa pertama `AA`. Tunjukkan keadaan pendahulu terbaik untuk masing-masing skor.
3. Jika probabilitas bertahan dalam keadaan dinaikkan dari 0,8 menjadi 0,95 dan probabilitas berpindah diturunkan menjadi 0,05, bagaimana kecenderungan panjang segmen prediksi berubah? Jelaskan alasannya.
4. Mengapa probabilitas gabungan jalur Viterbi tidak sama dengan probabilitas observasi? Jelaskan bagaimana algoritma forward memperhitungkan jalur alternatif.
5. Anda ingin mencari anggota keluarga protein menggunakan *profile HMM*. Jelaskan input yang dibutuhkan, fungsi keadaan *match*, *insert*, dan *delete*, serta dua pemeriksaan untuk menilai hasil pencarian.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Durbin, Eddy, Krogh, dan Mitchison — *Biological Sequence Analysis*.** Buku teks utama untuk HMM, *profile HMM*, dan analisis sekuens probabilistik.
- **Rabiner — “A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition.”** Pengantar klasik mengenai persoalan evaluasi, dekode, dan pembelajaran HMM.
- **Dokumentasi HMMER.** Rujukan untuk penggunaan *profile HMM*, penelusuran sekuens, dan interpretasi keluaran.
- **UniProt dan InterPro.** Sumber untuk mempelajari anotasi protein, keluarga protein, domain, dan konteks biologis hasil analisis.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/09-Hidden-Markov-Model/main.py`

<details><summary>Contoh output</summary>

```text
mlah 1.
  Peluang bertahan 0.95 mendorong segmen yang berkesinambungan.

Tiga masalah utama HMM:
  Evaluasi: Forward menjumlahkan peluang semua jalur keadaan.
  Decoding: Viterbi memilih satu jalur paling mungkin.
  Pembelajaran: Baum–Welch dapat mengestimasi parameter dari data;
               tidak dijalankan dalam demo ini.

Hasil evaluasi (ln adalah logaritma natural):
  ln P(X)                         = -40.281233
  P(X)                            = 3.206881e-18
  ln P(X, jalur Viterbi)           = -41.363757
  P(jalur Viterbi | X)            = 33.87%
  P(X) bukan nilai kepercayaan: nilainya bergantung pada panjang DNA.

Label Viterbi: a = kaya_AT, g = kaya_GC
  DNA   : ATATTAATATTAGCGGCCGCGGCCTTAATATTAATA
  Label : aaaaaaaaaaaaggggggggggggaaaaaaaaaaaa

Segmen hasil Viterbi, koordinat 1-based inklusif:
   1–12: kaya_AT | ATATTAATATTA | GC teramati 0.0%
  13–24: kaya_GC | GCGGCCGCGGCC | GC teramati 100.0%
  25–36: kaya_AT | TTAATATTAATA | GC teramati 0.0%

Ketidakpastian per posisi, memakai seluruh sekuens:
  Pos  Basa  Viterbi  P(kaya_GC | X)
    1    A   kaya_AT       1.7%
    2    T   kaya_AT       0.5%
    3    A   kaya_AT       0.2%
    4    T   kaya_AT       0.1%
    5    T   kaya_AT       0.1%
    6    A   kaya_AT       0.1%
    7    A   kaya_AT       0.1%
    8    T   kaya_AT       0.2%
    9    A   kaya_AT       0.4%
   10    T   kaya_AT       1.4%
   11    T   kaya_AT       5.1%
   12    A   kaya_AT      20.0%
   13    G   kaya_GC      80.0%
   14    C   kaya_GC      94.9%
   15    G   kaya_GC      98.6%
   16    G   kaya_GC      99.6%
   17    C   kaya_GC      99.8%
   18    C   kaya_GC      99.9%
   19    G   kaya_GC      99.9%
   20    C   kaya_GC      99.8%
   21    G   kaya_GC      99.6%
   22    G   kaya_GC      98.6%
   23    C   kaya_GC      94.9%
   24    C   kaya_GC      80.0%
   25    T   kaya_AT      20.0%
   26    T   kaya_AT       5.1%
   27    A   kaya_AT       1.4%
   28    A   kaya_AT       0.4%
   29    T   kaya_AT       0.2%
   30    A   kaya_AT       0.1%
   31    T   kaya_AT       0.1%
   32    T   kaya_AT       0.1%
   33    A   kaya_AT       0.1%
   34    A   kaya_AT       0.2%
   35    T   kaya_AT       0.5%
   36    A   kaya_AT       1.7%

Interpretasi dan batasan:
  Posterior mendekati 50% menunjukkan label lokal yang ambigu.
  Posterior per posisi berbeda dari peluang satu jalur lengkap.
  HMM orde pertama: keadaan hanya bergantung pada keadaan sebelumnya;
  emisi hanya bergantung pada keadaan saat ini, dan transisi
```

</details>
