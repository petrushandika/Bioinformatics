# Pairwise Sequence Alignment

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

> **Inti materi:** Pairwise sequence alignment membantu kita membandingkan dua sekuens biologis untuk menemukan bagian yang bersesuaian dan menilai kemungkinan hubungan evolusi, struktur, atau fungsi.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Membedakan alignment global, lokal, dan semi-global serta memilihnya berdasarkan pertanyaan biologis.
- Menjelaskan pengaruh skor substitusi dan penalti gap terhadap hasil alignment.
- Menghitung alignment sederhana menggunakan pemrograman dinamis.
- Melakukan pairwise alignment dengan BioPython dan menafsirkan hasilnya secara kritis.
- Membedakan skor alignment, persentase identitas, dan bukti homologi.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa yang Disejajarkan?

**Pairwise sequence alignment** adalah proses menyusun dua sekuens DNA, RNA, atau protein sehingga posisi yang dianggap bersesuaian berada pada kolom yang sama. Algoritma dapat menyisipkan **gap**, biasanya ditulis sebagai `-`, untuk mengakomodasi perbedaan panjang.

Setiap kolom alignment berisi pasangan residu atau satu residu yang berhadapan dengan gap. Kolom dengan dua gap tidak diperlukan karena tidak memberikan informasi tentang hubungan kedua sekuens.

Tiga jenis kejadian dasar dalam alignment adalah:

- **Match:** dua simbol identik.
- **Mismatch:** dua simbol berbeda.
- **Gap:** posisi tanpa residu pada salah satu sekuens.

Pada DNA, mismatch dapat konsisten dengan substitusi nukleotida. Gap dapat konsisten dengan insersi atau delesi, tetapi alignment dua sekuens saja biasanya tidak cukup untuk menentukan kejadian mana yang terjadi dan pada garis keturunan mana.

### 2. Global, Lokal, dan Semi-global

**Alignment global** menyelaraskan kedua sekuens dari awal sampai akhir. Pendekatan ini cocok untuk dua sekuens dengan panjang sebanding yang diperkirakan bersesuaian sepanjang sebagian besar panjangnya, misalnya dua versi gen yang sama.

**Alignment lokal** mencari pasangan subsekuens dengan skor tertinggi. Bagian di luar wilayah tersebut tidak harus disertakan, sehingga metode ini cocok untuk mencari domain protein atau wilayah konservatif di antara sekuens yang berbeda panjang.

**Alignment semi-global** mengubah perlakuan terhadap gap terminal, misalnya dengan tidak mengenakan penalti pada ujung tertentu. Pendekatan ini berguna ketika sebuah fragmen pendek diperkirakan cocok dengan bagian dari sekuens panjang.

Istilah semi-global mencakup beberapa konfigurasi. Karena itu, selalu periksa ujung sekuens mana yang bebas penalti, bukan hanya nama mode alignment.

### 3. Sistem Skor Menentukan Alignment Terbaik

Algoritma tidak mengetahui alignment biologis yang benar secara langsung. Algoritma mencari alignment dengan nilai terbaik menurut **fungsi skor** yang diberikan.

Untuk skor gap linear, bentuk sederhananya adalah:

$$
S(A)=\sum_{\text{kolom tanpa gap}}s(x_i,y_j)-gN_{\text{gap}}
$$

Di sini, $s(x_i,y_j)$ adalah skor pasangan residu, $g>0$ adalah biaya setiap posisi gap, dan $N_{\text{gap}}$ adalah jumlah posisi gap di seluruh alignment.

Untuk DNA, contoh skema sederhana adalah match $+2$, mismatch $-1$, dan gap $-2$ per posisi. Angka ini merupakan pilihan untuk latihan, bukan nilai universal bagi semua analisis.

Untuk protein, substitusi tidak semuanya setara. Matriks seperti **BLOSUM62** memberikan skor berbeda bagi pasangan asam amino berdasarkan pola substitusi pada sekuens yang berkerabat; substitusi konservatif dapat memperoleh skor lebih baik daripada perubahan sifat kimia yang besar.

### 4. Gap Linear dan Gap Affine

Penalti gap linear mengenakan biaya yang sama untuk setiap posisi gap:

$$
G(k)=kg
$$

Namun, satu kejadian insersi atau delesi dapat melibatkan beberapa residu sekaligus. Karena itu, banyak metode menggunakan **penalti gap affine**, yang membedakan biaya membuka gap dari biaya memperpanjangnya:

$$
G(k)=g_o+(k-1)g_e,\qquad k\geq 1
$$

Dengan konvensi ini, $g_o$ adalah biaya membuka gap dan $g_e$ adalah biaya setiap perpanjangan. Biasanya $g_o>g_e$, sehingga satu gap panjang lebih murah daripada beberapa gap pendek dengan total panjang sama.

Sebagian perangkat lunak memakai konvensi rumus yang berbeda. Selain itu, parameter program sering ditulis sebagai skor negatif, sedangkan persamaan di atas menyatakan biaya positif yang dikurangkan dari skor alignment.

### 5. Pemrograman Dinamis: Needleman–Wunsch

Untuk alignment global dengan gap linear, algoritma **Needleman–Wunsch** menyimpan skor alignment terbaik untuk setiap pasangan prefiks sekuens. Misalkan $F(i,j)$ adalah skor terbaik untuk $i$ simbol pertama sekuens $X$ dan $j$ simbol pertama sekuens $Y$.

Inisialisasinya adalah:

$$
F(0,0)=0,\qquad F(i,0)=-ig,\qquad F(0,j)=-jg
$$

Setiap sel kemudian dihitung menggunakan:

$$
F(i,j)=\max
\begin{cases}
F(i-1,j-1)+s(x_i,y_j)\\
F(i-1,j)-g\\
F(i,j-1)-g
\end{cases}
$$

Pilihan diagonal memasangkan dua residu. Pilihan dari atas memasangkan residu $X$ dengan gap, sedangkan pilihan dari kiri memasangkan gap dengan residu $Y$.

Setelah matriks terisi, **traceback** dimulai dari $F(m,n)$ dan menelusuri pilihan yang menghasilkan skor tersebut hingga titik awal. Jika beberapa pilihan memberikan skor sama, dapat terdapat beberapa alignment optimal.

Untuk dua sekuens sepanjang $m$ dan $n$, pengisian matriks membutuhkan waktu $O(mn)$. Penyimpanan matriks penuh juga membutuhkan ruang $O(mn)$, meskipun tersedia pendekatan yang menghemat memori.

### 6. Smith–Waterman dan Gap Affine

Algoritma **Smith–Waterman** melakukan alignment lokal dengan menambahkan pilihan nol:

$$
H(i,j)=\max
\begin{cases}
0\\
H(i-1,j-1)+s(x_i,y_j)\\
H(i-1,j)-g\\
H(i,j-1)-g
\end{cases}
$$

Baris dan kolom awal bernilai nol. Traceback dimulai dari sel bernilai tertinggi dan berhenti saat mencapai nol, sehingga wilayah yang menurunkan skor dapat dikeluarkan dari alignment.

Untuk gap affine, pemrograman dinamis perlu membedakan keadaan pasangan residu, gap pada sekuens pertama, dan gap pada sekuens kedua. Pemisahan keadaan memungkinkan algoritma menghitung biaya membuka dan memperpanjang gap secara berbeda.

### 7. Identitas, Similaritas, dan Homologi

**Persentase identitas** mengukur proporsi posisi dengan simbol identik, tetapi penyebutnya harus dinyatakan. Salah satu definisi adalah:

$$
\%\,\text{identitas}
=
\frac{N_{\text{identik}}}{L_{\text{alignment}}}\times 100\%
$$

Pada definisi ini, $L_{\text{alignment}}$ mencakup kolom gap. Perangkat lunak lain dapat mengecualikan gap atau menggunakan penyebut lain, sehingga hasilnya tidak selalu langsung sebanding.

**Similaritas** protein dapat mencakup substitusi konservatif berdasarkan matriks yang digunakan. **Homologi** berarti memiliki asal evolusioner bersama; ini merupakan hubungan biologis, bukan persentase kemiripan.

**Miskonsepsi umum:** “Identitas tinggi pada alignment pendek membuktikan dua protein homolog.”  
**Koreksi:** kecocokan pendek dapat muncul secara kebetulan, terutama pada wilayah berkompleksitas rendah. Interpretasi harus mempertimbangkan panjang alignment, cakupan, komposisi sekuens, signifikansi statistik, dan konteks biologis.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan Jenis Alignment

| Jenis | Sasaran | Perlakuan ujung | Contoh penggunaan |
|---|---|---|---|
| Global | Menyelaraskan seluruh kedua sekuens | Biasanya dikenai penalti gap | Membandingkan dua gen utuh yang sebanding |
| Lokal | Menemukan pasangan wilayah terbaik | Wilayah luar alignment tidak disertakan | Mencari domain konservatif |
| Semi-global | Menyelaraskan sesuai konfigurasi ujung | Gap terminal tertentu bebas penalti | Membandingkan fragmen dengan sekuens panjang |

### Alur Analisis

```mermaid
flowchart TD
    A["Dua sekuens"] --> B["Periksa kualitas dan orientasi"]
    B --> C{"Tujuan perbandingan"}
    C --> D["Seluruh sekuens: global"]
    C --> E["Wilayah terbaik: lokal"]
    C --> F["Fragmen: semi-global"]
    D --> G["Tentukan skor dan gap"]
    E --> G
    F --> G
    G --> H["Hitung alignment"]
    H --> I["Periksa skor dan cakupan"]
    I --> J["Tafsirkan konteks biologis"]
```

**Cara membaca diagram:** Alur berjalan dari atas ke bawah. Simpul persegi menyatakan langkah analisis, sedangkan simpul bercabang menunjukkan pemilihan pendekatan berdasarkan tujuan. Diagram ini menyederhanakan proses nyata: analis sering perlu mengulang alignment dengan parameter berbeda, dan pilihan semi-global tetap memerlukan pengaturan ujung yang spesifik.

<a id="materi-4"></a>

## Contoh Konkret

### Input dan Pertanyaan

Misalkan kita membandingkan dua fragmen DNA sintetis:

```text
X = ACGT
Y = AGT
```

Pertanyaannya adalah bagaimana menyelaraskan seluruh kedua fragmen dengan skor match $+2$, mismatch $-1$, dan gap linear $-2$. Karena seluruh fragmen dibandingkan, kita memilih alignment global.

### Langkah 1: Mengisi Matriks

Baris matriks mewakili prefiks `ACGT`, sedangkan kolom mewakili prefiks `AGT`. Simbol $\varnothing$ menandai prefiks kosong.

| $X \backslash Y$ | $\varnothing$ | A | G | T |
|---|---:|---:|---:|---:|
| $\varnothing$ | 0 | -2 | -4 | -6 |
| A | -2 | 2 | 0 | -2 |
| C | -4 | 0 | 1 | -1 |
| G | -6 | -2 | 2 | 0 |
| T | -8 | -4 | 0 | 4 |

Sebagai contoh, sel baris `C`, kolom `G` memilih nilai maksimum dari $2-1$, $0-2$, dan $0-2$, sehingga nilainya $1$. Nilai sudut kanan bawah, yaitu $4$, merupakan skor alignment global optimal.

### Langkah 2: Traceback dan Hasil

Traceback menghasilkan susunan berikut:

| Sekuens | Kolom 1 | Kolom 2 | Kolom 3 | Kolom 4 |
|---|---|---|---|---|
| X | A | C | G | T |
| Y | A | - | G | T |

Alignment memiliki tiga match dan satu posisi gap:

$$
S=3(2)-1(2)=4
$$

Jika seluruh kolom digunakan sebagai penyebut, identitasnya adalah $3/4\times100\%=75\%$. Jika hanya kolom tanpa gap yang dihitung, nilainya menjadi $100\%$; perbedaan ini menunjukkan pentingnya menyatakan definisi metrik.

### Langkah 3: Menggunakan BioPython

Kode berikut menggunakan `PairwiseAligner`. Skor pembukaan dan perpanjangan gap disamakan untuk menerapkan penalti linear sebesar $-2$ per posisi.

```python
from Bio import Align

x = "ACGT"
y = "AGT"

aligner = Align.PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -2

alignments = aligner.align(x, y)
best = alignments[0]

print("Skor optimal:", best.score)
print("Koordinat alignment:", best.coordinates.tolist())
```

Hasil yang diharapkan:

```text
Skor optimal: 4.0
Koordinat alignment: [[0, 1, 2, 4], [0, 1, 1, 3]]
```

Koordinat tersebut menggunakan posisi batas berbasis nol. Pada blok antara batas kedua dan ketiga, posisi pada `X` bertambah dari 1 menjadi 2, tetapi posisi pada `Y` tetap 1; bagian ini merepresentasikan gap pada `Y`.

### Interpretasi Biologis dan Batasannya

Alignment ini konsisten dengan perbedaan berupa satu insersi atau delesi pada posisi `C`. Namun, kita belum dapat menyimpulkan apakah `X` mengalami insersi atau `Y` mengalami delesi tanpa informasi tambahan, seperti sekuens kerabat atau rekonstruksi leluhur.

Fragmen ini sengaja sangat pendek agar perhitungannya mudah diperiksa. Hasilnya merupakan demonstrasi algoritma, bukan bukti memadai tentang hubungan evolusioner.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### BLAST dan Pencarian Basis Data

BLAST menggunakan strategi heuristik untuk menemukan kecocokan lokal dengan cepat, bukan menjalankan pemrograman dinamis penuh terhadap setiap sekuens basis data. Pairwise alignment membantu kita memahami hasil BLAST, termasuk mismatch, gap, cakupan, dan skor.

Skor mentah alignment tidak otomatis menyatakan signifikansi statistik. **E-value** pada hasil pencarian juga bergantung pada model statistik dan ukuran ruang pencarian, sehingga tidak boleh diperlakukan sebagai sinonim skor alignment.

### NGS dan Analisis Varian

Dalam NGS, read dibandingkan dengan genom referensi menggunakan metode pemetaan yang dirancang untuk skala besar. Konsep pairwise alignment tetap mendasari interpretasi mismatch dan indel, walaupun pemetaan melibatkan pengindeksan, kandidat lokasi, dan ketidakpastian tambahan.

Sebelum menyimpulkan adanya varian, periksa kualitas basa, kedalaman dukungan, orientasi, dan wilayah berulang. Perbedaan terhadap referensi tidak selalu merupakan perubahan biologis yang nyata.

### Protein dan Anotasi Fungsi

Alignment protein dapat membantu mengidentifikasi residu katalitik, motif, atau domain konservatif. Akan tetapi, kemiripan satu domain tidak cukup untuk memindahkan seluruh anotasi fungsi dari satu protein ke protein lain.

Periksa cakupan alignment dan arsitektur domain. Dua protein dapat berbagi domain yang sama tetapi memiliki fungsi keseluruhan yang berbeda.

<a id="materi-6"></a>

## Ringkasan

- Pairwise alignment mencari korespondensi antara dua sekuens berdasarkan fungsi skor.
- Global membandingkan seluruh sekuens, lokal mencari wilayah terbaik, dan semi-global mengatur penalti pada ujung tertentu.
- Skor substitusi serta penalti gap memengaruhi alignment optimal; optimal secara matematis belum tentu benar secara biologis.
- Needleman–Wunsch dan Smith–Waterman menggunakan pemrograman dinamis untuk sasaran yang berbeda.
- Interpretasi memerlukan identitas, cakupan, kualitas data, dan konteks biologis; skor tinggi saja tidak membuktikan homologi.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Anda memiliki protein sepanjang 800 residu dan domain referensi sepanjang 100 residu. Jenis alignment apa yang paling sesuai untuk mencari domain tersebut, dan mengapa?
2. Gunakan alignment pada contoh `ACGT` dan `AGT`. Hitung skornya jika match bernilai $+3$, mismatch $-2$, dan gap linear $-4$. Apakah perhitungan satu alignment saja membuktikan bahwa alignment tersebut tetap optimal?
3. Dengan biaya affine $g_o=5$ dan $g_e=1$, bandingkan biaya satu gap sepanjang empat posisi dengan empat gap terpisah yang masing-masing sepanjang satu posisi.
4. Jelaskan perbedaan inisialisasi dan traceback antara Needleman–Wunsch dan Smith–Waterman.
5. Dua alignment memiliki identitas 95%, tetapi panjangnya masing-masing 20 dan 400 residu. Informasi tambahan apa yang diperlukan sebelum menyimpulkan adanya hubungan evolusioner?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Biopython Tutorial & Cookbook**, bagian pairwise sequence alignment: penggunaan `PairwiseAligner`, parameter gap, dan pembacaan hasil.
- **NCBI BLAST Help**: penjelasan skor, E-value, matriks substitusi, dan interpretasi alignment lokal.
- **Durbin, Eddy, Krogh, dan Mitchison, *Biological Sequence Analysis***: dasar probabilistik alignment, pemrograman dinamis, dan model sekuens.
- **Mount, *Bioinformatics: Sequence and Genome Analysis***: konteks analisis sekuens dan penerapan alignment dalam bioinformatika.
- **UniProt**: sumber sekuens protein dan anotasi yang dapat digunakan untuk latihan interpretasi alignment.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/04-Pairwise-Alignment/main.py`

<details><summary>Contoh output</summary>

```text
ma: match +2, mismatch -1, gap -2/posisi
Rentang A: (2, 8); rentang B: (0, 6)
A  ACGTAC
   ||||.|
B  ACGTTC
Skor optimal: 9 (terverifikasi dari kolom alignment)
Match: 5; mismatch: 1; posisi gap: 0
Identitas: 5/6 = 83.3%
Penyebut identitas: seluruh kolom yang ditampilkan, termasuk gap.
Bagian di luar rentang lokal tidak ikut dinilai.

3. SEMI-GLOBAL — menempatkan seluruh fragmen B pada A

Mode: semi-global
Skema: match +2, mismatch -1, gap -2/posisi
Rentang A: (2, 8); rentang B: (0, 6)
A  ACGTAC
   ||||.|
B  ACGTTC
Skor optimal: 9 (terverifikasi dari kolom alignment)
Match: 5; mismatch: 1; posisi gap: 0
Identitas: 5/6 = 83.3%
Penyebut identitas: seluruh kolom yang ditampilkan, termasuk gap.
Awalan/akhiran A bebas penalti dan dihilangkan dari tampilan.
Gap terminal pada B tetap dikenai penalti.

4. CONTOH PERHITUNGAN DP GLOBAL
D[i,j] = maksimum dari:
  D[i-1,j-1] + skor substitusi,
  D[i-1,j] - biaya gap,
  D[i,j-1] - biaya gap.

Matriks DP global (∅ = prefiks kosong):
         ∅    A    G
    ∅    0   -2   -4
    A   -2    2    0
    C   -4    0    1
    G   -6   -2    2

Mode: global
Skema: match +2, mismatch -1, gap -2/posisi
Rentang A: (0, 3); rentang B: (0, 2)
A  ACG
   | |
B  A-G
Skor optimal: 2 (terverifikasi dari kolom alignment)
Match: 2; mismatch: 0; posisi gap: 1
Identitas: 2/3 = 66.7%
Penyebut identitas: seluruh kolom yang ditampilkan, termasuk gap.
Global memakai sel kanan bawah; lokal menambahkan pilihan skor 0.
Waktu dan memori implementasi ini: O(len(A) × len(B)).

5. PENGARUH SKEMA SKOR
Pasangan sama: A = GACT, B = GAGT; mode tetap global.
Skema pertama relatif menerima mismatch:

Mode: global
Skema: match +2, mismatch -1, gap -2/posisi
Rentang A: (0, 4); rentang B: (0, 4)
A  GACT
   ||.|
B  GAGT
Skor optimal: 5 (terverifikasi dari kolom alignment)
Match: 3; mismatch: 1; posisi gap: 0
Identitas: 3/4 = 75.0%
Penyebut identitas: seluruh kolom yang ditampilkan, termasuk gap.

Skema kedua: mismatch lebih mahal daripada dua posisi gap:

Mode: global
Skema: match +2, mismatch -5, gap -1/posisi
Rentang A: (0, 4); rentang B: (0, 4)
A  GA-CT
   ||  |
B  GAG-T
Skor optimal: 4 (terverifikasi dari kolom alignment)
Match: 3; mismatch: 0; posisi gap: 2
Identitas: 3/5 = 60.0%
Penyebut identitas: seluruh kolom yang ditampilkan, termasuk gap.
Alignment optimal dapat berubah karena fungsi skor berubah.

6. INTERPRETASI BIOLOGIS
- Skor bukan persentase identitas; keduanya mengukur hal berbeda.
- Identitas lokal tinggi dapat berasal dari wilayah yang sangat pe
```

</details>
