# Multiple Sequence Alignment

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

> **Inti materi:** Multiple Sequence Alignment membantu menemukan posisi-posisi yang bersesuaian pada beberapa sekuens sehingga pola konservasi, variasi, dan hubungan evolusionernya dapat dipelajari.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan prinsip Multiple Sequence Alignment (MSA), makna kolom alignment, serta hubungan antara homologi dan konservasi.
- Membandingkan pendekatan progresif, perbaikan iteratif, dan pendekatan berbasis konsistensi.
- Menilai kualitas MSA menggunakan skor, pola gap, cakupan sekuens, dan konteks biologis.
- Membaca serta menganalisis MSA sederhana menggunakan Python dan Biopython.
- Menentukan penggunaan MSA yang tepat untuk analisis protein, variasi, dan filogenetika.

<a id="materi-2"></a>

## Konsep Utama

### 1. Dari pairwise alignment menuju MSA

**Multiple Sequence Alignment** adalah penyelarasan tiga atau lebih sekuens DNA, RNA, atau protein. Berbeda dari pairwise alignment, MSA mencoba menyelaraskan seluruh sekuens secara bersama sehingga setiap kolom merepresentasikan hipotesis posisi yang bersesuaian.

Secara komputasional, hasil MSA dapat dipandang sebagai matriks berukuran $N \times L$, dengan $N$ jumlah sekuens dan $L$ jumlah kolom alignment. Semua baris memiliki panjang sama setelah karakter gap, biasanya `-`, ditambahkan.

Hubungannya dengan materi matriks cukup langsung: baris merepresentasikan sekuens, sedangkan kolom menjadi unit perbandingan. Namun, isi matriks bersifat kategorikal, bukan angka; karakter perlu diterjemahkan menjadi frekuensi atau skor sebelum dianalisis secara numerik.

### 2. Homologi, konservasi, dan makna gap

**Homologi** berarti kesamaan asal evolusioner. Dalam MSA sekuens homolog, residu pada kolom yang sama diharapkan berasal dari posisi leluhur yang sama, tetapi alignment tetap merupakan hipotesis yang dapat salah.

**Konservasi** adalah tingkat kesamaan karakter dalam suatu kolom. Kolom yang sangat konservatif dapat mencerminkan batasan struktural atau fungsional, misalnya residu yang diperlukan untuk katalisis atau kestabilan protein. Meskipun demikian, konservasi saja belum membuktikan fungsi tertentu.

Gap menyatakan bahwa alignment tidak menempatkan residu dari suatu sekuens pada posisi tersebut. Pada sekuens homolog yang lengkap, pola ini dapat dijelaskan oleh insersi atau delesi, tetapi gap juga bisa muncul karena sekuens parsial, kesalahan anotasi, atau ketidakpastian alignment.

Tanpa informasi tambahan seperti outgroup dan rekonstruksi leluhur, sebuah gap tidak otomatis dapat disebut sebagai delesi pada garis keturunan tertentu.

### 3. Fungsi skor: bagaimana alignment dinilai?

Algoritme membutuhkan fungsi objektif untuk membandingkan kandidat alignment. Salah satu pendekatan umum adalah **sum-of-pairs**, yaitu menjumlahkan skor seluruh pasangan karakter pada setiap kolom:

$$
S(A)=\sum_{j=1}^{L}\sum_{1\leq a<b\leq N}s(A_{aj},A_{bj})
$$

Di sini, $A_{aj}$ adalah karakter sekuens ke-$a$ pada kolom ke-$j$, sedangkan $s$ adalah fungsi skor pasangan. Untuk protein, skor substitusi dapat menggunakan matriks seperti BLOSUM atau PAM; untuk DNA, skema match–mismatch sederhana kadang memadai.

Penalti gap sering menggunakan model **affine**, yang membedakan biaya membuka gap dan memperpanjangnya:

$$
g(\ell)=g_{\text{open}}+(\ell-1)g_{\text{extend}}
$$

Dalam konvensi ini, $g(\ell)$ merupakan biaya positif yang dikurangkan dari skor. Model tersebut mencerminkan gagasan bahwa satu peristiwa insersi atau delesi panjang sering lebih masuk akal daripada banyak peristiwa pendek yang terpisah.

Skor tinggi hanya menunjukkan bahwa alignment sesuai dengan fungsi objektif yang dipilih. Skor tersebut tidak menjamin bahwa setiap kolom benar secara biologis, dan skor dari skema berbeda tidak dapat dibandingkan langsung.

### 4. Mengapa MSA membutuhkan pendekatan heuristik?

Pada pairwise alignment, dynamic programming mengevaluasi matriks dua dimensi. Jika diperluas secara langsung ke $N$ sekuens, ruang pencarian menjadi berdimensi $N$; untuk panjang sekuens sebanding, jumlah sel tumbuh kira-kira seperti $(L+1)^N$.

Akibatnya, optimasi eksak menjadi tidak praktis ketika jumlah atau panjang sekuens bertambah. Perangkat lunak MSA umumnya menggunakan **heuristik**, yaitu strategi yang mencari alignment baik dengan biaya komputasi lebih terjangkau, tanpa menjamin optimum global.

Hal ini menjelaskan mengapa dua program atau dua pengaturan parameter dapat menghasilkan alignment berbeda. Perbedaan paling sering muncul pada daerah sangat bervariasi, kaya gap, berulang, atau memiliki kemiripan rendah.

### 5. Pendekatan progresif, iteratif, dan konsistensi

**Alignment progresif** biasanya dimulai dengan memperkirakan kemiripan antarsekuens. Kemiripan tersebut digunakan untuk membangun *guide tree*, lalu sekuens atau kelompok sekuens digabungkan mengikuti urutan pohon.

Setelah sebuah kelompok terbentuk, kelompok itu dapat direpresentasikan sebagai **profil** yang merangkum komposisi tiap kolom. Tahap berikutnya menyelaraskan sekuens dengan profil atau profil dengan profil, bukan selalu dua sekuens tunggal.

Kelemahan pendekatan progresif adalah kesalahan awal dapat terbawa ke tahap berikutnya. *Guide tree* mengatur urutan penggabungan dan tidak boleh langsung dianggap sebagai pohon filogenetik final.

**Perbaikan iteratif** mencoba memperbaiki alignment awal melalui pemisahan kelompok dan penyelarasan ulang. Sementara itu, pendekatan **berbasis konsistensi** menggunakan dukungan hubungan alignment dari sekuens lain untuk menilai pasangan posisi.

MAFFT, MUSCLE, dan Clustal Omega merupakan perangkat lunak MSA yang banyak digunakan. Detail strategi bergantung pada program, versi, dan mode analisis; jangan menganggap semua perangkat menggunakan prosedur yang sama.

### 6. Memilih input yang sesuai

MSA paling mudah ditafsirkan ketika sekuens memiliki wilayah homolog yang sebanding. Sebelum alignment, periksa identitas sekuens, panjang, kelengkapan, orientasi DNA, serta susunan domain protein.

Protein dengan satu domain tidak sebaiknya diperlakukan sama dengan protein multidomain tanpa memeriksa wilayah yang bersesuaian. Demikian pula, sekuens sangat pendek atau fragmen parsial dapat menghasilkan banyak gap terminal yang bukan bukti perubahan evolusioner.

Untuk gen pengode protein yang cukup divergen, alignment asam amino sering lebih informatif daripada alignment nukleotida langsung. Alignment protein kemudian dapat dipetakan kembali ke kodon menggunakan metode yang mempertahankan hubungan kodon dan kerangka baca.

### 7. Menilai kualitas dan mengenali miskonsepsi

Periksa apakah residu penting dan batas domain yang diketahui berada pada posisi masuk akal. Amati pula penumpukan gap, daerah berkompleksitas rendah, fragmen pendek, dan perubahan besar hasil alignment ketika metode diganti.

Kolom yang meragukan dapat ditandai atau disaring untuk analisis tertentu. Namun, pemangkasan tidak boleh dilakukan hanya agar alignment terlihat rapi, karena daerah variabel mungkin justru menyimpan informasi biologis penting.

**Miskonsepsi umum:** “Alignment terbaik adalah alignment dengan gap paling sedikit.”

**Koreksi:** Gap adalah bagian dari model perubahan sekuens. Menghilangkan gap secara paksa dapat menyatukan residu yang tidak bersesuaian; kualitas alignment harus dinilai dari skor, dukungan biologis, dan kesesuaiannya dengan tujuan analisis.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan pendekatan MSA

| Pendekatan | Gagasan utama | Kelebihan | Keterbatasan |
|---|---|---|---|
| Progresif | Menggabungkan sekuens atau profil mengikuti guide tree | Efisien dan dapat diskalakan | Kesalahan awal dapat menetap |
| Perbaikan iteratif | Menyelaraskan ulang bagian alignment | Dapat memperbaiki hasil awal | Memerlukan komputasi tambahan |
| Berbasis konsistensi | Memanfaatkan dukungan alignment melalui sekuens lain | Membantu menilai hubungan posisi | Dapat lebih mahal secara komputasi |
| Berbantuan struktur | Menggunakan informasi struktur tiga dimensi | Berguna ketika kemiripan sekuens rendah | Memerlukan struktur yang relevan |

Pendekatan tersebut tidak selalu terpisah secara mutlak. Satu perangkat lunak dapat menggabungkan beberapa strategi.

### Alur kerja MSA yang dapat dipertanggungjawabkan

```mermaid
flowchart TD
    A["Tentukan pertanyaan"] --> B["Kumpulkan sekuens"]
    B --> C["Periksa kualitas dan homologi"]
    C --> D["Pilih wilayah dan metode"]
    D --> E["Jalankan MSA"]
    E --> F["Evaluasi alignment"]
    F --> G{"Cukup andal?"}
    G -->|Belum| H["Tinjau input dan parameter"]
    H --> D
    G -->|Ya| I["Analisis lanjutan"]
    I --> J["Simpan hasil dan metadata"]
```

**Cara membaca diagram:** Alur berjalan dari atas ke bawah, mulai dari pertanyaan biologis hingga penyimpanan hasil. Simpul persegi menunjukkan kegiatan, sedangkan simpul belah ketupat menunjukkan keputusan untuk menerima atau meninjau ulang alignment. Diagram menyederhanakan proses nyata: evaluasi tidak selalu menghasilkan keputusan tegas, dan beberapa daerah dapat tetap tidak pasti meskipun bagian lain sudah andal.

<a id="materi-4"></a>

## Contoh Konkret

### Input: tiga fragmen protein sintetis

Misalkan tersedia tiga fragmen berikut dalam format FASTA:

```fasta
>Protein_A
MKTAYIAK
>Protein_B
MKTAIAK
>Protein_C
MKTAYVAK
```

Fragmen ini **sintetis** dan digunakan untuk latihan, bukan contoh protein dengan fungsi yang telah diketahui. Protein B memiliki satu residu lebih sedikit daripada dua sekuens lainnya.

### Langkah: membangun dan membaca alignment

Untuk contoh pendek ini, salah satu alignment yang masuk akal adalah:

```fasta
>Protein_A
MKTAYIAK
>Protein_B
MKTA-IAK
>Protein_C
MKTAYVAK
```

Gap ditempatkan pada kolom kelima Protein B sehingga bagian akhir ketiga sekuens tetap sejajar. Pada data nyata, gunakan program MSA, lalu periksa hasilnya; jangan mengandalkan penyuntingan manual tanpa alasan biologis.

Sebagai contoh pemanggilan MAFFT dari terminal:

```bash
mafft --auto input.fasta > alignment.fasta
```

Perintah tersebut memerlukan MAFFT yang sudah terpasang. Nama berkas hanyalah contoh; simpan juga versi program dan pengaturan yang digunakan agar analisis dapat diulang.

### Hasil: menghitung konservasi dan skor dengan Python

Kode berikut membaca alignment contoh menggunakan Biopython. Skor latihan ditetapkan sebagai match $+1$, mismatch $-1$, pasangan residu–gap $-2$, dan pasangan gap–gap $0$.

```python
from io import StringIO
from itertools import combinations
from Bio import AlignIO

data = """>Protein_A
MKTAYIAK
>Protein_B
MKTA-IAK
>Protein_C
MKTAYVAK
"""

alignment = AlignIO.read(StringIO(data), "fasta")
n = len(alignment)
length = alignment.get_alignment_length()

def pair_score(a, b):
    if a == b == "-":
        return 0
    if "-" in (a, b):
        return -2
    return 1 if a == b else -1

conserved = 0
sp_score = 0

for j in range(length):
    column = alignment[:, j]
    if "-" not in column and len(set(column)) == 1:
        conserved += 1
    sp_score += sum(
        pair_score(a, b) for a, b in combinations(column, 2)
    )

gap_count = sum(str(record.seq).count("-") for record in alignment)

print("Jumlah sekuens:", n)
print("Panjang alignment:", length)
print("Kolom konservatif penuh:", conserved)
print("Fraksi sel gap:", round(gap_count / (n * length), 4))
print("Skor sum-of-pairs:", sp_score)
```

Hasilnya:

```text
Jumlah sekuens: 3
Panjang alignment: 8
Kolom konservatif penuh: 6
Fraksi sel gap: 0.0417
Skor sum-of-pairs: 14
```

Definisi “konservatif penuh” pada kode ini adalah semua karakter identik dan tidak ada gap. Skor tersebut memakai penalti gap per kolom yang sederhana, bukan model affine yang memperhitungkan panjang rentang gap.

### Interpretasi biologis

Enam dari delapan kolom identik pada ketiga sekuens. Kolom kelima memuat `Y`, gap, dan `Y`, sedangkan kolom keenam memuat `I`, `I`, dan `V`.

Isoleusin dan valin sama-sama bersifat hidrofobik, sehingga perubahannya dapat dianggap konservatif secara sifat kimia. Namun, dampak fungsionalnya tetap bergantung pada posisi dalam struktur dan konteks protein.

Jika sekuens ini benar-benar homolog dan lengkap, pola kolom kelima konsisten dengan hipotesis peristiwa insersi atau delesi. Kita belum dapat menentukan arah perubahan, fungsi residu, atau hubungan kekerabatan hanya dari fragmen pendek ini.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Analisis konservasi dan fungsi protein

MSA memungkinkan pencarian residu yang dipertahankan sepanjang evolusi. Kandidat residu penting dapat dibandingkan dengan anotasi UniProt atau struktur di PDB untuk menilai apakah posisinya berdekatan dengan situs aktif atau antarmuka interaksi.

Profil keluarga protein juga dapat dibangun dari MSA, misalnya menggunakan *profile hidden Markov model*. Profil merangkum pola posisi dan membantu mendeteksi anggota keluarga yang tidak mudah dikenali melalui satu perbandingan pasangan.

### Filogenetika dan variasi

Dalam filogenetika berbasis sekuens, kolom alignment menjadi data karakter untuk memperkirakan hubungan evolusioner. Kesalahan alignment dapat membuat posisi yang tidak homolog dibandingkan, sehingga memengaruhi hasil pohon dan panjang cabang.

MSA juga membantu mendeskripsikan substitusi serta insersi–delesi antarvarian. Namun, alignment banyak read NGS terhadap genom referensi bukan hal yang sama dengan MSA klasik seluruh sekuens; skala, algoritme, dan tujuan analisisnya berbeda.

### Integrasi dengan alur kerja Python

Biopython berguna untuk membaca, memeriksa, dan mengolah hasil MSA, termasuk menghitung frekuensi residu atau mengekstrak kolom. Program khusus seperti MAFFT biasanya digunakan untuk komputasi alignment itu sendiri.

FASTA ber-gap, Clustal, dan Stockholm merupakan format yang dapat dijumpai dalam pertukaran hasil alignment. Pilih format sesuai kebutuhan anotasi, dan pertahankan pengenal sekuens agar hasil mudah ditelusuri kembali ke sumbernya.

<a id="materi-6"></a>

## Ringkasan

- MSA menyelaraskan tiga atau lebih sekuens dan menghasilkan hipotesis posisi yang bersesuaian.
- Kolom konservatif dapat menunjukkan batasan biologis, tetapi tidak otomatis membuktikan fungsi.
- Gap merepresentasikan ketiadaan residu pada posisi alignment dan memerlukan interpretasi kontekstual.
- Pendekatan progresif, iteratif, dan berbasis konsistensi mengatasi besarnya ruang pencarian melalui heuristik.
- Kualitas MSA harus diperiksa sebelum digunakan untuk filogenetika, analisis fungsi, atau interpretasi variasi.
- Input, versi perangkat lunak, parameter, dan keputusan penyaringan perlu dicatat agar analisis dapat direproduksi.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan antara homologi, identitas sekuens, dan konservasi kolom. Mengapa ketiganya tidak dapat digunakan sebagai istilah yang saling menggantikan?
2. Pada contoh alignment, hitung kontribusi skor sum-of-pairs untuk kolom kelima dan keenam. Tunjukkan bagaimana keduanya berkontribusi pada skor total.
3. Mengapa kesalahan pada tahap awal alignment progresif dapat memengaruhi hasil akhir? Jelaskan pula perbedaan fungsi guide tree dan pohon filogenetik.
4. Sebuah MSA protein memiliki banyak gap terminal dan satu kelompok sekuens jauh lebih pendek. Pemeriksaan apa yang perlu dilakukan sebelum menyimpulkan adanya delesi besar?
5. Modifikasi kode contoh agar melaporkan proporsi gap pada setiap kolom. Jika kolom dengan proporsi gap tinggi akan disaring, informasi biologis apa yang berpotensi hilang?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Durbin, Eddy, Krogh, dan Mitchison — *Biological Sequence Analysis*.** Membahas dasar probabilistik analisis sekuens, alignment, dan model profil.
- **Mount — *Bioinformatics: Sequence and Genome Analysis*.** Memberikan konteks alignment dalam analisis sekuens dan genom.
- **Biopython Tutorial and Cookbook.** Pelajari bagian pembacaan alignment dan pengolahan berkas sekuens.
- **Dokumentasi resmi MAFFT, MUSCLE, dan Clustal Omega.** Gunakan untuk memahami pilihan metode, parameter, dan batas penggunaan tiap program.
- **UniProt dan PDB.** Gunakan anotasi fungsi serta struktur untuk mengevaluasi makna biologis posisi yang ditemukan melalui MSA.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/05-MSA/main.py`

<details><summary>Contoh output</summary>

```text
asangan.
Jarak ini heuristik, bukan estimasi jarak evolusioner.
- Rerata jarak DNA_A: 0.082
- Rerata jarak DNA_B: 0.143
- Rerata jarak DNA_C: 0.143
- Rerata jarak DNA_D: 0.135
- Rerata jarak DNA_E: 0.143
Pusat = rerata jarak terkecil; berikutnya diurutkan menurut jarak ke pusat.
Urutan penggabungan: DNA_A -> DNA_D -> DNA_B -> DNA_C -> DNA_E
Setiap tambahan diselaraskan ke profil yang sudah terbentuk.

=== Hasil MSA ===
DNA_A  ATGCT-ACGTTAC
DNA_D  ATGCTAACGTTAC
DNA_B  ATGCT-ACG-TAC
DNA_C  ATGCC-ACGTTAC
DNA_E  ATGCT-ACGTTGC
       ****  *** * *
Konsensus  ATGCTAACGTTAC
* = identik pada seluruh sekuens dan tanpa gap.
Konsensus = basa terbanyak tanpa gap; N = frekuensi tertinggi seri.

=== Pembacaan setiap kolom ===
Kolom  Isi       Okupansi   Konservasi non-gap
    1  AAAAA         100%                 100%
    2  TTTTT         100%                 100%
    3  GGGGG         100%                 100%
    4  CCCCC         100%                 100%
    5  TTTCT         100%                  80%
    6  -A---          20%                 100%
    7  AAAAA         100%                 100%
    8  CCCCC         100%                 100%
    9  GGGGG         100%                 100%
   10  TT-TT          80%                 100%
   11  TTTTT         100%                 100%
   12  AAAAG         100%                  80%
   13  CCCCC         100%                 100%

Okupansi = proporsi sekuens yang memiliki basa pada kolom.
Konservasi non-gap = frekuensi basa terbanyak / jumlah basa non-gap.
Konservasi 100% dengan okupansi rendah bukan konservasi seluruh sekuens.

=== Ringkasan kualitas ===
Dimensi alignment: 5 sekuens × 13 kolom
Skor sum-of-pairs: 192
Kolom identik tanpa gap: 9/13
- DNA_A: 1 gap dalam 1 blok; 12/12 basa asli terwakili.
- DNA_D: 0 gap dalam 0 blok; 13/13 basa asli terwakili.
- DNA_B: 2 gap dalam 2 blok; 11/11 basa asli terwakili.
- DNA_C: 1 gap dalam 1 blok; 12/12 basa asli terwakili.
- DNA_E: 1 gap dalam 1 blok; 12/12 basa asli terwakili.
Semua basa terwakili karena alignment global; ini bukan cakupan genom.

=== Interpretasi dan batasan ===
- Kolom alignment adalah hipotesis korespondensi, bukan bukti homologi.
- Konservasi dapat menandai batasan biologis, tetapi tidak membuktikan fungsi.
- Gap tidak otomatis berarti delesi; arah perubahan memerlukan bukti tambahan.
- Progresif: cepat, tetapi keputusan awal dan urutan dapat memengaruhi hasil.
- Iteratif: membagi dan menyelaraskan ulang alignment untuk memperbaiki skor.
- Berbasis konsistensi: me
```

</details>
