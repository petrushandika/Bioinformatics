# BLAST & Sequence Alignment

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

> **Inti materi:** Sequence alignment dan BLAST membantu membandingkan sekuens biologis untuk menemukan kemiripan, menilai hubungan evolusioner, dan menyusun hipotesis tentang fungsi gen atau protein.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan perbedaan alignment global, alignment lokal, dan pencarian kemiripan menggunakan BLAST.
- Menghitung skor alignment sederhana serta menjelaskan pengaruh mismatch, gap, dan matriks substitusi.
- Memilih jenis BLAST sesuai tipe sekuens query dan basis data target.
- Menafsirkan identity, coverage, bit score, dan E-value secara terpadu.
- Melakukan analisis sederhana dengan Python serta mengenali batas interpretasi biologis hasil alignment.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa itu sequence alignment?

**Sequence alignment** adalah penyusunan dua atau lebih sekuens DNA, RNA, atau protein agar posisi yang dianggap bersesuaian dapat dibandingkan. Alignment dapat memasukkan gap, biasanya ditulis `-`, untuk merepresentasikan kemungkinan insersi atau delesi.

Pada alignment berpasangan, setiap kolom dapat berisi **match**, **mismatch**, atau residu yang berhadapan dengan gap. Untuk protein, substitusi antara dua asam amino berbeda juga dapat memperoleh skor positif jika sifat dan pola evolusinya mendukung.

Alignment merupakan model korespondensi antarposisi, bukan rekaman langsung sejarah evolusi. Alignment yang tampak masuk akal belum tentu merupakan satu-satunya penjelasan biologis yang benar, terutama pada daerah berulang atau sangat divergen.

### 2. Alignment global, lokal, dan multipel

**Alignment global** berusaha menyelaraskan dua sekuens sepanjang keseluruhannya. Pendekatan ini cocok ketika kedua sekuens memiliki panjang serupa dan diperkirakan berkorespondensi hampir di seluruh panjangnya, misalnya dua versi gen yang sama.

**Alignment lokal** mencari pasangan subsekuens dengan skor terbaik. Pendekatan ini berguna jika dua protein hanya berbagi satu domain, atau jika query pendek dicari di dalam sekuens panjang.

**Multiple sequence alignment**, atau MSA, menyelaraskan lebih dari dua sekuens. MSA digunakan untuk menemukan posisi konservatif, membandingkan keluarga protein, dan menyiapkan analisis filogenetik; pencarian hit dengan BLAST tidak dengan sendirinya menghasilkan MSA yang sesuai untuk semua tujuan tersebut.

### 3. Skor alignment: match, mismatch, dan gap

Alignment dinilai menggunakan fungsi skor. Untuk contoh DNA sederhana, kita dapat memberi match $+2$, mismatch $-1$, dan penalti $-2$ untuk setiap posisi gap.

Dengan skema tersebut:

$$
S = 2M-X-2G
$$

$M$ adalah jumlah match, $X$ jumlah mismatch, dan $G$ jumlah posisi gap. Skema ini cocok untuk latihan, tetapi tidak mewakili semua konfigurasi perangkat lunak alignment.

Dalam analisis nyata, **membuka gap** sering diberi penalti lebih besar daripada **memperpanjang gap**. Model ini disebut *affine gap penalty*, dengan salah satu konvensi:

$$
P_{\text{gap}}(k)=g_o+(k-1)g_e
$$

Di sini $k$ adalah panjang gap, $g_o$ penalti pembukaan, dan $g_e$ penalti perpanjangan. Penalti dikurangkan dari skor; beberapa perangkat lunak memakai konvensi berbeda, sehingga dokumentasi parameter harus diperiksa.

### 4. Matriks substitusi protein

Untuk protein, memperlakukan semua mismatch secara identik sering kurang tepat. Substitusi leusin menjadi isoleusin, misalnya, biasanya lebih konservatif secara kimia daripada substitusi leusin menjadi aspartat.

Matriks seperti **BLOSUM62** dan keluarga **PAM** memberi skor untuk setiap pasangan asam amino berdasarkan pola substitusi. Secara umum, skor *log-odds* membandingkan peluang pasangan residu pada sekuens yang berhubungan dengan peluang pasangan tersebut pada model latar belakang.

Pilihan matriks dan penalti gap memengaruhi alignment yang ditemukan. Karena itu, skor mentah dari analisis dengan parameter berbeda tidak sebaiknya dibandingkan begitu saja.

### 5. Dynamic programming dan alignment optimal

Algoritma **Needleman–Wunsch** menyelesaikan alignment global, sedangkan **Smith–Waterman** menyelesaikan alignment lokal. Keduanya menggunakan *dynamic programming*: solusi masalah besar dibangun dari solusi submasalah dalam sebuah matriks.

Untuk model gap linear, salah satu bentuk rekurensi alignment lokal adalah:

$$
H_{i,j}=\max
\begin{cases}
0\\
H_{i-1,j-1}+s(x_i,y_j)\\
H_{i-1,j}-g\\
H_{i,j-1}-g
\end{cases}
$$

$H_{i,j}$ adalah skor lokal terbaik yang berakhir pada posisi tersebut, $s$ skor substitusi, dan $g$ penalti gap positif. Nilai nol memungkinkan alignment lokal dimulai kembali ketika kelanjutan alignment tidak menguntungkan.

Setelah matriks dihitung, proses *traceback* merekonstruksi alignment. Pada alignment lokal, penelusuran dimulai dari sel berskor tertinggi dan berhenti ketika mencapai nol; alignment global menggunakan inisialisasi serta penelusuran yang mempertimbangkan kedua sekuens secara penuh.

Untuk panjang sekuens $m$ dan $n$, pendekatan dasar membutuhkan waktu berorde $O(mn)$. “Optimal” berarti terbaik menurut fungsi skor yang dipilih, bukan pasti paling benar secara biologis.

### 6. Bagaimana BLAST bekerja?

**BLAST**, singkatan dari *Basic Local Alignment Search Tool*, mencari kemiripan lokal antara **query** dan sekuens dalam basis data. Sekuens basis data yang cocok disebut *subject*, sedangkan entri hasil yang ditemukan sering disebut *hit*.

Secara sederhana, BLAST mencari kecocokan kata pendek atau *seed*, lalu memperluas kecocokan yang menjanjikan. Kandidat kemudian disaring dan dievaluasi menggunakan skor serta statistik; tahap rinci dapat berbeda antarprogram dan pengaturan.

Strategi heuristik ini membuat pencarian basis data jauh lebih cepat daripada menghitung alignment optimal terhadap semua entri dengan dynamic programming penuh. Konsekuensinya, BLAST dapat melewatkan kemiripan tertentu, terutama jika sinyalnya lemah atau parameter tidak sesuai.

Pemilihan ukuran kata, penyaringan kompleksitas rendah, dan basis data memengaruhi sensitivitas hasil. Sekuens berulang atau berkomposisi bias dapat menghasilkan kemiripan yang tidak mencerminkan hubungan biologis yang dicari.

### 7. Membaca identity, coverage, bit score, dan E-value

**Percent identity** menyatakan persentase posisi identik dalam bagian yang disejajarkan. Untuk keluaran BLAST, nilai ini perlu dibaca bersama panjang alignment dan jumlah gap, bukan sebagai persentase kesamaan seluruh query secara otomatis.

**Query coverage** menyatakan seberapa banyak query tercakup oleh alignment. Coverage satu segmen lokal dapat berbeda dari coverage gabungan beberapa segmen; periksa definisi kolom keluaran yang digunakan.

**Bit score** adalah skor yang dinormalisasi berdasarkan model statistik. Nilai lebih tinggi menunjukkan kecocokan lebih kuat menurut model dan parameter yang digunakan.

**E-value** memperkirakan jumlah kecocokan dengan skor setidaknya sebaik skor yang diamati yang diharapkan muncul secara kebetulan dalam pencarian tersebut. Secara skematis:

$$
E \approx Kmn e^{-\lambda S}
$$

$S$ adalah skor mentah, $m$ dan $n$ merepresentasikan ukuran efektif ruang pencarian, sedangkan $K$ dan $\lambda$ adalah parameter statistik. Karena itu, E-value bergantung bukan hanya pada alignment, tetapi juga pada ukuran basis data.

E-value bukan probabilitas bahwa suatu hit “salah”. Tampilan E-value `0.0` juga bukan bukti peluang kebetulan tepat nol; nilainya terlalu kecil untuk ditampilkan pada ketelitian keluaran tersebut.

### 8. Miskonsepsi umum: identity sama dengan homologi

**Miskonsepsi:** “Identity 80% berarti kedua protein memiliki homologi 80% dan fungsi yang pasti sama.”

**Koreksi:** Identity adalah ukuran kemiripan yang dapat dinyatakan sebagai persentase. Homologi menyatakan hubungan karena leluhur bersama, sehingga istilah “persentase homologi” tidak tepat.

Kemiripan yang kuat dan mencakup wilayah relevan dapat mendukung inferensi homologi. Namun, protein homolog dapat memiliki fungsi berbeda; anotasi fungsi tetap perlu mempertimbangkan domain, residu penting, panjang protein, serta mutu anotasi referensi.

<a id="materi-3"></a>

## Tabel dan Diagram

### Pemilihan program BLAST

| Program | Query | Basis data yang dibandingkan | Penggunaan umum |
|---|---|---|---|
| `blastn` | Nukleotida | Nukleotida | Mencari kemiripan DNA atau RNA |
| `blastp` | Protein | Protein | Mencari protein serupa |
| `blastx` | Nukleotida yang diterjemahkan | Protein | Menelusuri potensi pengode protein pada sekuens nukleotida |
| `tblastn` | Protein | Nukleotida yang diterjemahkan | Mencari daerah pengode protein dalam data nukleotida |
| `tblastx` | Nukleotida yang diterjemahkan | Nukleotida yang diterjemahkan | Membandingkan potensi kemiripan pada tingkat protein |

Penerjemahan pada program tersebut memeriksa enam kerangka baca. Untuk `blastn`, tugas **megablast** dioptimalkan bagi sekuens yang sangat mirip; tugas `blastn` standar dapat lebih sesuai untuk pencarian yang memerlukan sensitivitas lebih tinggi terhadap perbedaan.

### Alur pencarian dan interpretasi

```mermaid
flowchart TD
    A[Siapkan query] --> B[Periksa mutu dan tipe]
    B --> C[Pilih program dan basis data]
    C --> D[Temukan seed]
    D --> E[Perluas alignment lokal]
    E --> F[Hitung skor dan statistik]
    F --> G[Tinjau coverage dan anotasi]
    G --> H[Susun hipotesis biologis]
    H --> I[Validasi lanjutan]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dari persiapan input sampai validasi. Setiap simpul mewakili tahap utama, sedangkan panah menunjukkan urutan kerja. Diagram menyederhanakan detail algoritma dan tidak menunjukkan pengulangan analisis ketika parameter atau basis data perlu diganti.

<a id="materi-4"></a>

## Contoh Konkret

### Contoh 1: Menghitung alignment DNA sederhana

**Input:** Dua sekuens pendek berikut digunakan sebagai contoh buatan untuk latihan.

```text
Sekuens A: ACGTACGT
Sekuens B: ACGTCGT
```

**Langkah:** Kita menyusun satu kandidat alignment global dengan memasukkan gap pada sekuens B. Gunakan match $+2$, mismatch $-1$, dan gap $-2$ per posisi.

```text
A: ACGTACGT
B: ACGT-CGT
```

**Hasil:** Alignment tersebut memiliki tujuh match, tidak memiliki mismatch, dan memiliki satu posisi gap. Skornya:

$$
S=7(2)-0(1)-1(2)=12
$$

Jika semua delapan kolom alignment digunakan sebagai penyebut, identity adalah $7/8 \times 100\%=87{,}5\%$. Penyebut perlu disebutkan karena cara pelaporan dapat berbeda antarkonteks.

Kode Python berikut menghitung skor **alignment yang sudah disusun**, bukan mencari alignment optimal:

```python
a = "ACGTACGT"
b = "ACGT-CGT"

assert len(a) == len(b)
assert all(not (x == y == "-") for x, y in zip(a, b))

scores = [
    -2 if "-" in (x, y) else 2 if x == y else -1
    for x, y in zip(a, b)
]
print(sum(scores))  # 12
```

**Interpretasi biologis:** Pola ini konsisten dengan perbedaan satu nukleotida berupa insersi atau delesi relatif antara kedua sekuens. Dari dua sekuens saja, kita tidak dapat memastikan arah perubahannya; kesalahan sekuensing juga perlu dipertimbangkan.

Jika perbedaan satu nukleotida tersebut benar-benar terjadi di bagian pengode protein, perubahan itu dapat menggeser kerangka baca. Namun, sekuens pendek ini tidak menyediakan bukti bahwa wilayah tersebut merupakan daerah pengode.

### Contoh 2: Menjalankan pencarian protein dengan BLAST+

**Input:** Sebuah protein query dalam berkas FASTA dan kumpulan protein referensi lokal. Dengan NCBI BLAST+ yang sudah terpasang, basis data dapat dibuat dan dicari menggunakan:

```bash
makeblastdb -in referensi.faa -dbtype prot -out db_protein

blastp -query query.faa -db db_protein \
  -out hasil.tsv \
  -outfmt "6 qseqid sseqid pident length qlen qstart qend evalue bitscore"
```

**Langkah:** Periksa format FASTA, asal referensi, dan panjang query. Setelah pencarian, tinjau beberapa hit teratas serta lokasi alignment, bukan hanya nama hit pertama.

**Hasil:** Perintah menghasilkan tabel berisi identitas query dan subject, identity, panjang alignment, panjang query, koordinat query, E-value, dan bit score. Tidak ada angka hasil yang ditampilkan di sini karena hasil aktual bergantung pada berkas input dan konfigurasi pencarian.

**Interpretasi biologis:** Hit yang mencakup hampir seluruh query dapat mendukung hubungan pada tingkat protein utuh. Sebaliknya, hit kuat yang hanya mencakup satu domain mendukung kemiripan wilayah tersebut, bukan otomatis kesamaan fungsi seluruh protein.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Anotasi dan pemeriksaan hasil sekuensing

BLAST membantu mengidentifikasi kandidat asal atau fungsi sekuens hasil perakitan. Pada data NGS, alignment juga digunakan untuk memetakan read, tetapi pekerjaan berskala besar biasanya memakai pemeta khusus yang dirancang untuk karakteristik read dan kebutuhan analisis tersebut.

Alignment dapat membantu meninjau perbedaan antara sekuens sampel dan referensi. Namun, pemanggilan varian memerlukan pertimbangan kualitas basa, kedalaman, pemetaan ambigu, dan bukti dari banyak read—bukan satu alignment saja.

### Evolusi, domain, dan anotasi fungsi

Pencarian kemiripan dapat menyediakan kandidat sekuens untuk MSA dan analisis evolusi. Sebelum membangun pohon, peneliti perlu memeriksa apakah wilayah yang dibandingkan benar-benar bersesuaian serta apakah paralog dan ortolog telah dibedakan dengan memadai.

Dalam anotasi fungsi, bukti alignment sebaiknya digabungkan dengan domain protein, residu katalitik, dan informasi eksperimen. UniProt, NCBI, Ensembl, dan PDB menyediakan konteks berbeda yang dapat membantu evaluasi tersebut.

### Kaitan dengan materi sebelumnya

Matriks dynamic programming menghubungkan topik ini dengan aljabar linear dan representasi data. Probabilitas membantu memahami skor substitusi dan E-value, sedangkan statistika deskriptif berguna untuk merangkum distribusi identity atau coverage.

List comprehension memudahkan pengolahan alignment dan tabel hasil di Python. Pengetahuan sekuensing juga penting karena kualitas input membatasi keandalan kesimpulan, sekalipun skor pencarian tampak meyakinkan.

<a id="materi-6"></a>

## Ringkasan

- Alignment global membandingkan keseluruhan sekuens, sedangkan alignment lokal mencari wilayah yang paling sesuai.
- Fungsi skor, matriks substitusi, dan penalti gap menentukan alignment yang dianggap terbaik.
- BLAST menggunakan pencarian heuristik untuk menemukan kemiripan lokal secara efisien.
- Identity, coverage, bit score, dan E-value harus dibaca bersama serta dalam konteks basis data.
- Kemiripan sekuens mendukung hipotesis biologis, tetapi tidak otomatis membuktikan fungsi yang sama.
- Analisis yang dapat ditelusuri perlu mencatat input, versi perangkat lunak, parameter, basis data, dan waktu pengambilannya.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Anda membandingkan dua gen dengan panjang hampir sama, lalu membandingkan satu domain protein dengan protein multidomain. Jenis alignment apa yang sesuai untuk masing-masing kasus? Jelaskan alasannya.
2. Sebuah alignment memiliki 18 match, tiga mismatch, dan dua posisi gap. Hitung skornya jika match bernilai $+2$, mismatch $-1$, dan setiap posisi gap $-2$.
3. Anda memperoleh sekuens nukleotida dan ingin mencari kemiripannya terhadap basis data protein. Program BLAST apa yang dipilih, dan mengapa penerjemahan diperlukan?
4. Hit A memiliki identity lebih tinggi tetapi coverage rendah, sedangkan hit B memiliki identity lebih rendah tetapi hampir mencakup seluruh query. Informasi tambahan apa yang diperlukan sebelum memilih kandidat anotasi?
5. Mengapa alignment yang sama dapat memiliki E-value berbeda ketika dicari terhadap basis data berbeda ukuran? Jelaskan pula mengapa E-value bukan probabilitas bahwa hit tersebut salah.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **NCBI BLAST dan BLAST Help:** penjelasan program, parameter, format keluaran, dan interpretasi hasil.
- **NCBI BLAST Command Line Applications User Manual:** penggunaan BLAST+, pembuatan basis data lokal, dan pelaporan hasil.
- **Biological Sequence Analysis**, oleh Durbin, Eddy, Krogh, dan Mitchison: dasar probabilistik alignment dan model sekuens.
- **Bioinformatics: Sequence and Genome Analysis**, oleh David W. Mount: konsep analisis sekuens dan pencarian basis data.
- **UniProt Help:** interpretasi anotasi protein, bukti fungsi, dan informasi domain.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/01-BLAST/main.py`

<details><summary>Contoh output</summary>

```text
domain atau fragmen di dalam sekuens lebih panjang.

=== 3. Pencarian mini: filter word identik sepanjang 3 ===
Hanya untai maju; bukan BLAST asli dan tidak mencari reverse complement.
kompleksitas_rendah: dilewati karena tidak memiliki exact seed.
Peringkat 1: query_utuh_dengan_flank; pasangan seed=6; skor=16
Peringkat 2: fragmen_dengan_insersi; pasangan seed=5; skor=14
Peringkat 3: mirip_satu_substitusi; pasangan seed=3; skor=13

Alignment kandidat terbaik: query_utuh_dengan_flank
Query  ACGTCGAT
       ||||||||
Target ACGTCGAT
Koordinat 1-based inklusif: query 1–8; target 4–11
Match=8, mismatch=0, kolom gap=0; skor=2×8-0-2×0=16
Identity = match / semua kolom alignment = 100.0%
Query coverage = rentang query teralign / panjang query = 100.0%
Word lebih panjang dapat mempercepat filter, tetapi melewatkan kemiripan.
BLAST memakai seed-and-extend serta statistik yang jauh lebih lengkap.

=== 4. Bit score dan E-value: ilustrasi rumus saja ===
Contoh HIPOTETIS: S=24, lambda=0.5, K=0.1, m=20, n=10000.
Bit score = (lambda×S - ln K) / ln 2 = 20.63 bit
E ≈ Kmn exp(-lambda×S) = mn×2^(-bit score) = 0.1229
Jika basis data 10× lebih besar, E menjadi sekitar 1.229.
Lambda dan K di sini dipilih untuk ilustrasi, BUKAN hasil kalibrasi.
Jangan gunakan angka ini untuk menilai signifikansi hit demonstrasi.
BLAST nyata memakai parameter statistik dan panjang efektif yang sesuai.
E-value: perkiraan jumlah hit kebetulan dengan skor setara atau lebih baik;
bukan probabilitas bahwa dua sekuens tidak berkerabat.

=== 5. Gap affine dan substitusi protein ===
Kode memakai gap linear: gap panjang 3 memberi penalti 3×2 = 6.
Contoh affine: go=4, ge=1; P(3)=4+(3-1)×1=6; P(1)=4.
Tiga gap terpisah panjang 1 berpenalti 12 pada contoh affine tersebut.
Affine membedakan membuka dan memperpanjang gap; konvensi alat bervariasi.
Protein lazim memakai matriks seperti BLOSUM62, bukan mismatch seragam.
Contoh entri BLOSUM62: L→I = +2, sedangkan L→D = -4.
Substitusi konservatif dapat bernilai positif walaupun bukan identity.

=== 6. Memilih keluarga BLAST ===
blastn  : query nukleotida → basis data nukleotida
blastp  : query protein → basis data protein
blastx  : query nukleotida diterjemahkan → basis data protein
tblastn : query protein → basis data nukleotida diterjemahkan
tblastx : query dan basis data nukleotida sama-sama diterjemahkan
Pencarian terjemahan umumnya mempertimbangkan enam reading frame.

=== 7. Batas interpretasi biologis ===
- Identity tinggi pada fragmen pendek belum berarti co
```

</details>
