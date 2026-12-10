# Analisis Sekuens dengan Python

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

> **Inti materi:** Analisis sekuens dengan Python memungkinkan data DNA, RNA, dan protein diperiksa secara konsisten, diolah secara otomatis, serta diinterpretasikan dengan mempertimbangkan konteks biologisnya.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Membaca dan memvalidasi data sekuens menggunakan Python dan Biopython.
- Menghitung panjang, komposisi basa, persentase GC, dan proporsi basa ambigu dengan definisi yang jelas.
- Melakukan pencarian motif, reverse complement, transkripsi, dan translasi sederhana.
- Menafsirkan hasil analisis dengan memperhatikan orientasi sekuens, kerangka baca, kualitas data, dan keterbatasan metode.
- Menyusun skrip analisis sederhana yang dapat dijalankan ulang dan diperiksa hasilnya.

<a id="materi-2"></a>

## Konsep Utama

### 1. Sekuens sebagai data biologis dan objek komputasi

Sekuens adalah urutan simbol yang mewakili molekul biologis. DNA menggunakan basa A, C, G, dan T; RNA menggunakan U sebagai pengganti T; sedangkan protein biasanya direpresentasikan dengan kode satu huruf asam amino.

Dalam Python, sekuens dapat disimpan sebagai `str`. Biopython menyediakan objek `Seq` untuk operasi biologis dan `SeqRecord` untuk menggabungkan sekuens dengan identitas, deskripsi, serta anotasinya.

```python
from Bio.Seq import Seq

dna = Seq("ATGAAAGGCTTTTAA")

print(len(dna))                # 15
print(dna.reverse_complement())
print(dna.transcribe())        # AUGAAAGGCUUUUAA
print(dna.translate())         # MKGF*
```

Komputer tidak mengetahui asal atau fungsi biologis suatu string. Karena itu, informasi seperti jenis molekul, organisme, orientasi, dan status sekuens sebagai read, kontig, atau CDS harus dikelola secara eksplisit.

### 2. Format data dan pembacaan sekuens

FASTA menyimpan identitas dan sekuens, sedangkan FASTQ juga menyimpan kualitas pembacaan untuk setiap posisi. Kualitas FASTQ penting dalam analisis NGS karena kesalahan pembacaan dapat memengaruhi pencarian varian, perakitan genom, dan pencocokan motif.

Gunakan parser seperti `Bio.SeqIO` daripada mengandalkan pemisahan baris secara manual. Sekuens FASTA dapat dibagi ke beberapa baris, sehingga satu baris teks tidak selalu sama dengan satu sekuens.

```python
from Bio import SeqIO

for record in SeqIO.parse("sekuens.fasta", "fasta"):
    print(record.id, len(record.seq))
```

`SeqIO.parse()` menghasilkan iterator: rekaman dibaca bertahap, bukan langsung dikumpulkan seluruhnya ke dalam daftar. Pendekatan ini membantu menghemat memori untuk berkas besar, selama kode berikutnya tidak kembali menyimpan semua rekaman.

### 3. Validasi dan simbol ambigu

Sebelum menghitung statistik, periksa apakah simbol sesuai dengan jenis molekul. Pada DNA, kode IUPAC mencakup simbol ambigu, misalnya R untuk A atau G, Y untuk C atau T, dan N untuk basa yang tidak ditentukan.

Huruf kecil dapat dinormalisasi menjadi huruf besar untuk analisis tertentu. Namun, simpan data asli karena huruf kecil kadang digunakan untuk *soft masking*, yaitu penandaan wilayah tertentu tanpa menghapus sekuens.

Tanda `-` biasanya menunjukkan gap dalam alignment, bukan basa biologis. Jangan menghapusnya tanpa pertimbangan karena penghapusan mengubah koordinat, dan jangan memperlakukan U sebagai DNA tanpa aturan konversi yang jelas.

### 4. Panjang, komposisi basa, dan persentase GC

Panjang sekuens adalah jumlah simbol yang tercatat, tetapi tidak selalu sama dengan jumlah basa yang diketahui secara pasti. Sekuens dengan 100 simbol dan 20 N memiliki panjang 100, sementara hanya 80 posisinya berisi basa A, C, G, atau T.

Untuk menghindari ambiguitas, materi ini mendefinisikan persentase GC menggunakan hanya basa kanonik:

$$
\mathrm{GC}_{\mathrm{kanonik}}(\%) =
100 \times \frac{n_G+n_C}{n_A+n_C+n_G+n_T}
$$

Proporsi N dihitung terhadap seluruh panjang sekuens:

$$
f_N = \frac{n_N}{L}
$$

Jika tidak ada basa kanonik, persentase GC tersebut tidak terdefinisi; hasil sebaiknya ditulis sebagai nilai hilang, bukan nol. Untuk sekuens dengan kode ambigu selain N, laporkan juga proporsi semua simbol nonkanonik agar ketidakpastian tidak tersembunyi.

Kebijakan penanganan basa ambigu dapat berbeda antarfungsi atau perangkat lunak. Karena itu, dokumentasikan penyebut yang digunakan dan periksa dokumentasi sebelum membandingkan hasil.

### 5. Koordinat, slicing, dan pencarian motif

Python menggunakan indeks berbasis nol. Potongan `seq[start:end]` mencakup posisi `start`, tetapi tidak mencakup posisi `end`; misalnya, `seq[0:3]` mengambil tiga simbol pertama.

Sebaliknya, banyak tampilan anotasi biologis menggunakan koordinat berbasis satu dengan kedua batas inklusif. Interval Python `[3:6]` bersesuaian dengan posisi biologis 4–6, sehingga konversi koordinat harus ditulis secara eksplisit.

Pencarian motif perlu mempertimbangkan kemunculan yang saling bertumpang tindih. Pada `AAAA`, motif `AAA` muncul pada indeks 0 dan 1, sedangkan `str.count()` hanya menghitung kemunculan yang tidak bertumpang tindih.

```python
def cari_motif(sekuens, motif):
    if not motif:
        raise ValueError("Motif tidak boleh kosong.")
    return [
        i
        for i in range(len(sekuens) - len(motif) + 1)
        if sekuens[i:i + len(motif)] == motif
    ]

print(cari_motif("AAAA", "AAA"))  # [0, 1]
```

Fungsi ini melakukan pencocokan literal dan peka terhadap huruf besar-kecil. Simbol N tidak otomatis berarti “basa apa saja”; pencarian motif degenerat membutuhkan aturan tambahan.

### 6. Orientasi dan reverse complement

DNA beruntai ganda, sementara sekuens biasanya ditulis dalam arah 5′ ke 3′. Untuk merepresentasikan untai pasangannya dalam arah yang sama, diperlukan **reverse complement**, bukan sekadar pembalikan urutan.

Dalam pencarian motif DNA, orientasi yang relevan dapat mencakup kedua untai. Jika motif ditemukan pada reverse complement, koordinatnya perlu dipetakan kembali terhadap sekuens acuan.

Untuk sekuens sepanjang $L$, interval `[a:b]` pada reverse complement bersesuaian dengan interval `[L-b:L-a]` pada sekuens asli. Kedua interval tersebut menggunakan koordinat Python berbasis nol dengan batas akhir eksklusif.

### 7. Transkripsi, translasi, dan kerangka baca

Transkripsi komputasional sederhana mengganti T dengan U. Operasi ini menghasilkan representasi RNA yang sesuai jika DNA masukan merepresentasikan untai pengode; jika masukan adalah untai cetakan, orientasi dan komplemennya harus diperhitungkan terlebih dahulu.

Translasi membaca sekuens dalam kelompok tiga basa atau kodon. Sebuah sekuens DNA memiliki tiga kemungkinan kerangka baca per untai, sehingga terdapat enam kerangka baca bila kedua untai diperiksa.

Biopython menyediakan `translate()` dengan pilihan tabel kode genetik. Pemilihan tabel penting karena kode genetik tidak selalu sama, misalnya antara kode standar dan beberapa genom organel.

**Miskonsepsi umum:** hasil translasi tanpa banyak simbol stop membuktikan bahwa suatu sekuens adalah gen.

**Koreksi:** kerangka baca terbuka atau ORF hanya merupakan kandidat wilayah pengode. Penetapan gen memerlukan bukti tambahan, seperti konservasi, domain protein, data transkrip, dan struktur anotasi; DNA genom eukariotik juga dapat mengandung intron yang harus diproses sebelum translasi CDS.

### 8. Dari pencocokan persis ke alignment

Pencocokan motif persis cocok untuk pola pendek yang tidak mengizinkan perbedaan. Jika substitusi, insersi, atau delesi perlu diperhitungkan, gunakan alignment dengan skema skor yang sesuai.

Biopython menyediakan `Bio.Align.PairwiseAligner` untuk alignment berpasangan. Alignment global cocok untuk membandingkan keseluruhan sekuens yang sebanding, sedangkan alignment lokal mencari bagian yang paling mirip.

Skor alignment bukan probabilitas bahwa dua sekuens memiliki fungsi yang sama. Penafsiran juga memerlukan cakupan alignment, identitas, lokasi perbedaan, panjang sekuens, serta konteks biologis dan statistik.

<a id="materi-3"></a>

## Tabel dan Diagram

### Ringkasan operasi analisis

| Operasi | Masukan | Hasil | Hal yang harus diperiksa |
|---|---|---|---|
| Parsing FASTA | Berkas sekuens | Objek `SeqRecord` | Identitas dan rekaman kosong |
| Validasi | Sekuens dan alfabet | Status valid atau daftar simbol bermasalah | Jenis molekul dan kode ambigu |
| Komposisi | DNA | Jumlah basa dan persentase GC | Definisi penyebut |
| Pencarian motif | Sekuens dan pola | Daftar posisi | Overlap, orientasi, koordinat |
| Reverse complement | DNA | Sekuens untai pasangan | Arah 5′ ke 3′ |
| Translasi | DNA/RNA pengode | Sekuens protein | Kerangka baca dan kode genetik |
| Alignment | Dua sekuens | Pasangan posisi dan skor | Mode serta parameter skor |

### Alur analisis yang dapat diperiksa

```mermaid
flowchart TD
    A["Berkas sekuens"] --> B["Baca rekaman"]
    B --> C["Validasi simbol"]
    C --> D{"Sesuai aturan?"}
    D -->|Tidak| E["Catat masalah"]
    D -->|Ya| F["Hitung statistik"]
    F --> G["Cari motif"]
    G --> H["Analisis sesuai tujuan"]
    H --> I["Interpretasi biologis"]
    I --> J["Simpan hasil dan parameter"]
```

**Cara membaca diagram:** alur bergerak dari atas ke bawah, dengan persegi panjang sebagai langkah kerja dan belah ketupat sebagai keputusan validasi. Cabang tidak sesuai diarahkan ke pencatatan masalah, bukan otomatis ke penghapusan data. Diagram menyederhanakan proses nyata: pemeriksaan kualitas FASTQ, trimming, alignment, dan pemeriksaan manual dapat menjadi tahap tambahan.

<a id="materi-4"></a>

## Contoh Konkret

### Input dan pertanyaan analisis

Misalkan tersedia dua sekuens DNA sintetis pendek dalam format FASTA. Tujuannya adalah membandingkan komposisi basa, menemukan motif `TTT`, dan melihat dampak kodon ambigu terhadap translasi.

```fasta
>contoh_1
ATGAAAGGCTTTTAA
>contoh_2
ATGNNNGGCTTTTAA
```

Kedua sekuens sengaja disusun sepanjang 15 basa dan dimulai pada kerangka baca yang sama. Untuk latihan ini, gunakan kode genetik standar dan anggap sekuens sebagai untai pengode.

### Langkah analisis dengan Python

Kode berikut membaca FASTA dari teks, memvalidasi alfabet DNA IUPAC, lalu menghitung statistik. Jalankan setelah Biopython tersedia pada lingkungan Python.

```python
from io import StringIO
from collections import Counter
from Bio import SeqIO

data = """>contoh_1
ATGAAAGGCTTTTAA
>contoh_2
ATGNNNGGCTTTTAA
"""

alfabet_dna = set("ACGTRYSWKMBDHVN")
motif = "TTT"

for record in SeqIO.parse(StringIO(data), "fasta"):
    seq = str(record.seq).upper()
    if not seq:
        raise ValueError(f"{record.id}: sekuens kosong")

    simbol_invalid = set(seq) - alfabet_dna
    if simbol_invalid:
        raise ValueError(f"{record.id}: {simbol_invalid}")

    jumlah = Counter(seq)
    kanonik = sum(jumlah[b] for b in "ACGT")
    gc = (
        100 * (jumlah["G"] + jumlah["C"]) / kanonik
        if kanonik else None
    )
    proporsi_n = jumlah["N"] / len(seq)

    posisi = [
        i for i in range(len(seq) - len(motif) + 1)
        if seq[i:i + len(motif)] == motif
    ]

    if len(seq) % 3 != 0:
        raise ValueError("Contoh ini mensyaratkan kodon lengkap")

    protein = record.seq.upper().translate(table=1)
    gc_teks = "NA" if gc is None else f"{gc:.2f}"

    print(
        record.id, len(seq), gc_teks,
        f"{100 * proporsi_n:.2f}", posisi, str(protein)
    )
```

Urutan kolom keluaran adalah identitas, panjang, GC kanonik (%), N (%), posisi motif berbasis nol, dan hasil translasi. Pemeriksaan panjang kelipatan tiga di sini adalah aturan latihan, bukan syarat umum bahwa setiap sekuens masukan harus dapat langsung ditranslasi.

### Hasil

| Identitas | Panjang | GC kanonik (%) | N (%) | Indeks awal `TTT` | Translasi |
|---|---:|---:|---:|---|---|
| contoh_1 | 15 | 26,67 | 0,00 | 9 | `MKGF*` |
| contoh_2 | 15 | 33,33 | 20,00 | 9 | `MXGF*` |

Pada `contoh_1`, terdapat empat basa G atau C dari 15 basa kanonik. Pada `contoh_2`, jumlah G dan C tetap empat, tetapi penyebutnya turun menjadi 12 karena tiga N dikeluarkan.

Motif `TTT` dimulai pada indeks Python 9, yaitu posisi biologis 10, dan menempati posisi biologis 10–12. Simbol `*` menunjukkan kodon stop, sedangkan `X` menunjukkan asam amino yang tidak dapat ditentukan dari kodon `NNN`.

### Interpretasi biologis dan batasnya

Persentase GC yang lebih tinggi pada `contoh_2` tidak membuktikan bahwa sekuens aslinya lebih kaya GC. Perbedaannya muncul karena basa yang diketahui berkurang, sehingga persentase GC harus dibaca bersama proporsi basa ambigu.

Hasil translasi menunjukkan ketidakpastian pada asam amino kedua, bukan bukti perubahan menjadi asam amino tertentu. Kedua sekuens ini juga terlalu pendek dan terlalu terkontrol untuk mendukung kesimpulan tentang fungsi protein atau keberadaan gen nyata.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Menghubungkan pemrograman dengan data NGS

Statistik panjang, komposisi basa, dan simbol ambigu menjadi bagian dari pemeriksaan awal data sekuens. Untuk FASTQ, analisis tersebut harus dilengkapi informasi kualitas per basa dan konteks eksperimen; statistik sekuens saja tidak cukup untuk menyatakan data berkualitas baik.

Prinsip yang sama digunakan sebelum pencarian BLAST, alignment, anotasi, dan analisis varian. Validasi awal membantu membedakan masalah format atau kualitas data dari sinyal biologis.

### Menghubungkan analisis dengan statistika

Di bawah model sederhana dengan basa independen dan peluang T sebesar $p_T$, jumlah harapan kemunculan motif `TTT` pada sekuens sepanjang $L \geq 3$ adalah:

$$
E[X] = (L-2)p_T^3
$$

Model tersebut mengabaikan ketergantungan antarposisi, pengulangan, dan struktur genom. Kemunculan motif yang tampak banyak belum otomatis signifikan; pengujian memerlukan model latar belakang yang sesuai dan pertimbangan banyaknya motif yang diuji.

### Menjaga reproduksibilitas

Simpan skrip, identitas berkas input, versi Python dan Biopython, serta parameter analisis. Catat pula kebijakan terhadap basa ambigu, tabel translasi, dan sistem koordinat yang digunakan.

Tambahkan pengujian kecil, misalnya memastikan `cari_motif("AAAA", "AAA")` menghasilkan `[0, 1]`. Kasus sekuens kosong, seluruhnya N, dan simbol tidak valid membantu menguji apakah program menangani batas data dengan benar.

<a id="materi-6"></a>

## Ringkasan

- Analisis dimulai dari pembacaan format, validasi simbol, dan pemahaman jenis molekul.
- Statistik GC harus disertai definisi penyebut dan informasi basa ambigu.
- Pencarian motif memerlukan aturan tentang overlap, orientasi, serta koordinat.
- Translasi bergantung pada kerangka baca, orientasi, tabel kode genetik, dan status sekuens sebagai CDS.
- Hasil komputasi harus diinterpretasikan menggunakan konteks biologis, bukan dianggap sebagai bukti fungsi secara otomatis.
- Skrip yang baik menyimpan parameter dan menangani kasus khusus secara eksplisit.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Sebuah sekuens mengandung 8 G, 12 C, 10 A, 10 T, dan 10 N. Hitung panjang, persentase GC berbasis basa kanonik, serta persentase N. Bagaimana hasil GC berubah jika seluruh panjang digunakan sebagai penyebut?
2. Tuliskan fungsi pencarian motif yang mengembalikan koordinat berbasis satu dan tetap menghitung kemunculan bertumpang tindih. Uji dengan sekuens `AAAAA` dan motif `AAA`.
3. Sebuah motif ditemukan pada interval `[4:9]` di reverse complement sekuens sepanjang 30 basa. Tentukan intervalnya pada sekuens asli dan jelaskan sistem koordinat yang digunakan.
4. Mengapa translasi langsung DNA genom eukariotik dapat menghasilkan protein yang keliru? Jelaskan peran intron, orientasi, kerangka baca, dan tabel kode genetik.
5. Modifikasi kode contoh agar melaporkan proporsi seluruh simbol nonkanonik dan menandai rekaman yang melampaui ambang pilihan pengguna. Mengapa ambang tersebut harus disesuaikan dengan tujuan analisis?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Biopython Tutorial & Cookbook** — bagian `Seq`, `SeqRecord`, `SeqIO`, dan alignment berpasangan untuk penggunaan API serta penanganan data biologis.
- **NCBI** — dokumentasi format FASTA, kode genetik, dan sumber daya BLAST untuk memahami representasi serta perbandingan sekuens.
- **Dokumentasi resmi Python** — pembahasan string, slicing, iterator, dan `collections.Counter`.
- **Biological Sequence Analysis**, Durbin dan rekan — landasan probabilistik untuk alignment dan pemodelan sekuens.
- **Bioinformatics Algorithms: An Active Learning Approach**, Compeau dan Pevzner — latihan algoritmik untuk pencarian pola dan analisis sekuens.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/03-Sequence-Analysis/main.py`

<details><summary>Contoh output</summary>

```text
ANALISIS SEKUENS DENGAN PYTHON — BIOINFORMATICS
Data sintetis ditulis langsung di kode; tidak ada berkas atau jaringan.
Huruf kecil dinormalisasi untuk analisis; data asli tetap disimpan.

=== CDS_sintetis ===
Konteks          : DNA untai pengode 5'→3'; contoh CDS kode genetik standar.
Data asli        : atgaaaggcttttaa
DNA 5'→3'        : ATGAAAGGCTTTTAA
Panjang simbol   : 15
Komposisi simbol : {'A': 6, 'C': 1, 'G': 3, 'T': 5}
Basa pasti       : 15 (A/C/G/T)
Basa ambigu      : 0
Proporsi ambigu  : 0.00% dari seluruh simbol
GC               : 26.67%; 100 × (G + C) / (A + C + G + T)
Reverse complement 5'→3': TTAAAAGCCTTTCAT
RNA dari untai pengode : AUGAAAGGCUUUUAA
Translasi offset 0: MKGF* | sisa ujung: (tidak ada)
Translasi offset 1: *KAF | sisa ujung: AA
Translasi offset 2: ERLL | sisa ujung: A
Motif literal ATG: posisi awal [1] (berbasis 1)
Motif literal TAA: posisi awal [13] (berbasis 1)

=== Fragmen_ambigu ===
Konteks          : Fragmen DNA dengan simbol IUPAC; status CDS tidak diketahui.
Data asli        : ATGGCNTAANRYA
DNA 5'→3'        : ATGGCNTAANRYA
Panjang simbol   : 13
Komposisi simbol : {'A': 4, 'C': 1, 'G': 2, 'N': 2, 'R': 1, 'T': 2, 'Y': 1}
Basa pasti       : 9 (A/C/G/T)
Basa ambigu      : 4
Proporsi ambigu  : 30.77% dari seluruh simbol
GC               : 33.33%; 100 × (G + C) / (A + C + G + T)
Reverse complement 5'→3': TRYNTTANGCCAT
RNA dari untai pengode : AUGGCNUAANRYA
Translasi offset 0: MX*X | sisa ujung: A
Translasi offset 1: WXXX | sisa ujung: (tidak ada)
Translasi offset 2: GXX | sisa ujung: YA
Motif literal ATG: posisi awal [1] (berbasis 1)
Motif literal TAA: posisi awal [7] (berbasis 1)

=== Pemeriksaan perilaku dan kasus batas ===
Pemeriksaan internal: seluruh assert berhasil.
Motif AAA pada AAAA: [1, 2] (tumpang tindih).
DNA 'NNN': GC=tidak terdefinisi, ambigu=100.00%
DNA '': GC=tidak terdefinisi, ambigu=tidak terdefinisi
Contoh penolakan data: Simbol DNA tidak valid: 'U' di posisi 4, '-' di posisi 5

=== Pedoman interpretasi ===
- Motif dicari hanya pada untai masukan, bukan otomatis pada kedua untai.
- Pencarian motif bersifat literal; N bukan wildcard.
- Offset 0/1/2 melewati 0/1/2 basa awal; ini bukan pencarian ORF.
- Translasi memakai kode genetik standar: *=stop, X=kodon ambigu.
- Kodon tidak lengkap dilaporkan sebagai sisa, bukan diterjemahkan.
- Motif ATG atau hasil translasi saja tidak membuktikan adanya gen.
- GC mengabaikan basa ambigu; ambiguitas tinggi membatasi interpretasi.
- Tidak ada skor kualitas FASTQ; mutu pembac
```

</details>
