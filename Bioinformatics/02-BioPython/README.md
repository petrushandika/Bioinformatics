# Pengenalan BioPython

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

> **Inti materi:** Biopython membantu mengubah data biologis menjadi objek yang dapat dibaca, dianalisis, dan ditulis kembali secara terprogram sehingga analisis lebih konsisten dan mudah direproduksi.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan fungsi Biopython dan membedakannya dari Python serta perangkat analisis bioinformatika lainnya.
- Menggunakan objek `Seq` dan `SeqRecord` untuk merepresentasikan sekuens beserta metadatanya.
- Membaca dan menulis berkas sekuens menggunakan `SeqIO`.
- Melakukan analisis dasar berupa panjang sekuens, kandungan GC, komplemen balik, dan translasi.
- Menilai hasil analisis dengan memperhatikan format data, asumsi biologis, dan keterbatasan program.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa Itu Biopython?

**Biopython** adalah kumpulan modul Python sumber terbuka untuk komputasi biologi. Penulisan nama proyeknya adalah *Biopython*, sedangkan paket yang diimpor dalam kode bernama `Bio`.

Python menyediakan kemampuan pemrograman umum, seperti perulangan, fungsi, dan pengelolaan berkas. Biopython menambahkan objek dan fungsi yang memahami kebutuhan data biologis, misalnya sekuens DNA, format FASTA, anotasi GenBank, serta struktur makromolekul.

Biopython bukan satu aplikasi dengan satu tombol analisis. Pengguna merangkai komponennya menjadi skrip sesuai pertanyaan penelitian, seperti menghitung komposisi sekuens atau mengekstrak kandidat gen dari banyak rekaman.

### 2. Instalasi dan Lingkungan Kerja

Biopython dapat dipasang menggunakan pengelola paket Python. Lingkungan virtual disarankan agar dependensi suatu proyek tidak bercampur dengan proyek lain.

```bash
python -m venv .venv
```

Setelah lingkungan tersebut diaktifkan sesuai sistem operasi, jalankan:

```bash
python -m pip install biopython
```

Periksa instalasi melalui Python:

```python
import Bio

print(Bio.__version__)
```

Catat versi Python, versi Biopython, dan asal data dalam pekerjaan praktikum. Perbedaan versi dapat memengaruhi ketersediaan fungsi atau perilaku bawaan, sehingga tutorial lama perlu diperiksa terhadap dokumentasi yang sesuai.

### 3. Objek `Seq`: Sekuens dengan Operasi Biologis

Objek `Seq` merepresentasikan sekuens, misalnya DNA, RNA, atau protein. Objek ini menyerupai string Python, tetapi menyediakan operasi biologis seperti komplemen balik, transkripsi, dan translasi.

```python
from Bio.Seq import Seq

dna = Seq("ATGGCTTTTGAATGGCCCTAA")

print(len(dna))
print(dna[:6])
print(dna.reverse_complement())
print(dna.transcribe())
print(dna.translate())
```

Panjang dihitung sebagai jumlah simbol dalam sekuens. Untuk DNA ini, setiap simbol mewakili satu nukleotida; untuk protein, simbol biasanya mewakili satu residu asam amino.

Python menggunakan **indeks berbasis nol** dan interval dengan batas akhir tidak disertakan. Karena itu, `dna[0:3]` mengambil posisi biologis pertama sampai ketiga, sedangkan `dna[3:6]` mengambil posisi keempat sampai keenam.

**Komplemen balik** menggabungkan pergantian basa komplementer dan pembalikan urutan. Operasi ini penting karena kedua untai DNA antiparalel, sementara sekuens biasanya dituliskan dalam arah 5′ ke 3′.

Pemanggilan `transcribe()` mengganti T menjadi U. Secara biologis, hasilnya dapat ditafsirkan sebagai RNA yang bersesuaian dengan untai pengode, bukan simulasi lengkap transkripsi dari untai cetakan.

### 4. Objek `SeqRecord`: Sekuens dan Identitasnya

Sekuens tanpa identitas mudah tertukar. `SeqRecord` membungkus objek `Seq` bersama informasi seperti ID, deskripsi, anotasi, dan fitur biologis.

```python
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

rekaman = SeqRecord(
    Seq("ATGGCTTTTGAATGGCCCTAA"),
    id="contoh_cds",
    description="Sekuens sintetis untuk latihan"
)

print(rekaman.id)
print(rekaman.seq)
```

Atribut `annotations` menyimpan informasi tingkat rekaman, sedangkan `features` dapat menyimpan fitur berlokasi, seperti gen atau daerah pengode. Pada berkas GenBank, informasi tersebut dapat dibaca bersama sekuensnya.

Namun, tidak semua format menyimpan informasi yang sama. Menulis rekaman GenBank sebagai FASTA mempertahankan sekuens dan identitas dasar, tetapi tidak mempertahankan seluruh anotasi fitur.

### 5. Membaca dan Menulis Data dengan `SeqIO`

`SeqIO` menyediakan antarmuka untuk berbagai format berkas sekuens. Nama format perlu disebutkan secara eksplisit, misalnya `"fasta"`, `"fastq"`, atau `"genbank"`.

```python
from Bio import SeqIO

for rekaman in SeqIO.parse("sekuens.fasta", "fasta"):
    print(rekaman.id, len(rekaman.seq))
```

`SeqIO.parse()` menghasilkan iterator yang memberikan rekaman satu per satu. Pendekatan ini cocok untuk berkas besar karena tidak harus memuat seluruh rekaman sekaligus ke memori.

Gunakan `SeqIO.read()` jika berkas diharapkan berisi **tepat satu rekaman**. Fungsi ini akan menimbulkan kesalahan jika jumlah rekamannya tidak sesuai, sehingga dapat sekaligus menjadi pemeriksaan asumsi input.

Untuk menyimpan sekumpulan rekaman, gunakan:

```python
SeqIO.write([rekaman], "hasil.fasta", "fasta")
```

Pada FASTQ, kualitas per basa dapat diakses melalui `rekaman.letter_annotations["phred_quality"]`. Nilai kualitas bukan bagian dari string sekuens dan akan hilang jika data dikonversi menjadi FASTA biasa.

### 6. Kandungan GC dan Penanganan Basa Ambigu

Kandungan GC menyatakan proporsi basa G dan C. Untuk sekuens yang hanya mengandung A, T, G, dan C:

$$
\mathrm{GC}(\%) = \frac{n_G+n_C}{n_A+n_T+n_G+n_C}\times 100
$$

Biopython menyediakan fungsi `gc_fraction()` yang menghasilkan fraksi, bukan persentase:

```python
from Bio.SeqUtils import gc_fraction

gc_persen = 100 * gc_fraction(dna)
print(f"{gc_persen:.2f}%")
```

Pada data nyata, simbol seperti `N` menunjukkan basa yang belum diketahui. Kebijakan terhadap simbol ambigu memengaruhi penyebut atau kontribusi dalam perhitungan GC; `gc_fraction()` menyediakan parameter `ambiguous` untuk mengaturnya.

Karena itu, tuliskan kebijakan penanganan ambiguitas dalam laporan. Dua hasil GC hanya layak dibandingkan langsung jika definisi perhitungannya sebanding.

### 7. Translasi Memerlukan Konteks Biologis

Translasi bergantung pada arah sekuens, kerangka baca, dan tabel kode genetik. Pemanggilan `dna.translate()` membaca kodon mulai dari indeks nol dengan tabel kode genetik standar secara bawaan.

```python
print(dna.translate(table=1))
print(dna.translate(table=1, to_stop=True))
print(dna.translate(table=1, cds=True))
```

Pada hasil translasi biasa, `*` menandai kodon stop, bukan asam amino. Opsi `to_stop=True` menghentikan translasi sebelum stop pertama, tetapi tidak membuktikan bahwa input merupakan daerah pengode lengkap.

Opsi `cds=True` memeriksa syarat tertentu untuk CDS lengkap menurut tabel yang dipilih, termasuk kodon awal yang sesuai, panjang kelipatan tiga, dan stop terminal tanpa stop internal. Lolos pemeriksaan ini tetap tidak membuktikan bahwa sekuens benar-benar diekspresikan sebagai protein.

### 8. Miskonsepsi Umum: Program Memahami Semua Makna Biologis Input

**Miskonsepsi:** jika Biopython berhasil menerjemahkan sekuens, hasilnya pasti protein yang benar.

**Koreksi:** keberhasilan komputasi hanya menunjukkan bahwa operasi dapat dilakukan menurut aturan yang diberikan. Sekuens dapat berada pada untai yang salah, memakai kerangka baca yang salah, mengandung intron, atau memerlukan kode genetik berbeda.

Peneliti tetap perlu memeriksa asal sekuens dan anotasinya. Untuk gen eukariotik, misalnya, DNA genom umumnya tidak dapat langsung diterjemahkan menjadi protein matang tanpa mempertimbangkan penyambungan ekson.

<a id="materi-3"></a>

## Tabel dan Diagram

### Komponen yang Sering Digunakan

| Komponen | Fungsi utama | Contoh penggunaan |
|---|---|---|
| `Bio.Seq.Seq` | Menyimpan dan memanipulasi sekuens | Komplemen balik dan translasi |
| `Bio.SeqRecord.SeqRecord` | Menggabungkan sekuens dan metadata | Menyimpan ID serta anotasi |
| `Bio.SeqIO` | Membaca dan menulis berkas sekuens | Parsing FASTA, FASTQ, GenBank |
| `Bio.SeqUtils` | Menyediakan utilitas analisis sekuens | Menghitung fraksi GC |
| `Bio.Align.PairwiseAligner` | Melakukan alignment pasangan sekuens | Alignment global atau lokal |
| `Bio.Entrez` | Mengakses layanan NCBI Entrez | Mencari dan mengambil rekaman |
| `Bio.PDB` | Membaca dan menganalisis struktur | Mengakses rantai dan residu |

### Alur Analisis Sekuens Sederhana

```mermaid
flowchart TD
    A["Berkas FASTA"] --> B["Baca dengan SeqIO"]
    B --> C["Objek SeqRecord"]
    C --> D{"Input sesuai?"}
    D -->|Tidak| E["Periksa atau saring"]
    E --> B
    D -->|Ya| F["Panjang dan GC"]
    D -->|Ya| G["Translasi jika relevan"]
    F --> H["Tabel hasil"]
    G --> H
    H --> I["Interpretasi biologis"]
```

**Cara membaca diagram:** alur bergerak dari atas ke bawah, dimulai dari berkas input menuju interpretasi. Simpul persegi menunjukkan data atau proses, sedangkan simpul belah ketupat menunjukkan keputusan berdasarkan pemeriksaan input. Diagram menyederhanakan analisis nyata: kriteria validasi, pemilihan kerangka baca, dan penanganan kesalahan harus ditentukan sesuai tujuan penelitian.

<a id="materi-4"></a>

## Contoh Konkret

### Pertanyaan dan Input

Misalkan kita ingin memeriksa sebuah **CDS sintetis pendek** untuk latihan. Tujuannya adalah menghitung panjang dan GC, kemudian memperoleh sekuens protein dengan asumsi input ditulis sebagai untai pengode dalam arah 5′ ke 3′ dan menggunakan kode genetik standar.

Input berupa FASTA dengan satu rekaman:

```text
>latihan_cds Sekuens sintetis
ATGGCTTTTGAATGGCCCTAA
```

Sekuens ini sengaja sederhana dan bukan klaim mengenai gen organisme tertentu. Di dalam kode, teks FASTA dibaca menggunakan `StringIO`, yang membuat string dapat diperlakukan seperti berkas.

### Langkah Analisis

Program membaca rekaman, menyeragamkan huruf menjadi kapital, lalu memastikan simbol hanya berupa A, C, G, dan T. Pembatasan ini adalah keputusan praktikum, bukan aturan bahwa semua data biologis harus bebas simbol ambigu.

```python
from io import StringIO
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

teks_fasta = """>latihan_cds Sekuens sintetis
ATGGCTTTTGAATGGCCCTAA
"""

rekaman = SeqIO.read(StringIO(teks_fasta), "fasta")
dna = rekaman.seq.upper()

if set(str(dna)) - set("ACGT"):
    raise ValueError("Input latihan harus hanya berisi A, C, G, T.")

protein = dna.translate(table=1, cds=True)

print(f"ID: {rekaman.id}")
print(f"Panjang DNA: {len(dna)} nt")
print(f"GC: {100 * gc_fraction(dna):.2f}%")
print(f"Protein: {protein}")
print(f"Panjang protein: {len(protein)} aa")
```

Penggunaan `cds=True` membuat analisis berhenti dengan kesalahan jika syarat CDS lengkap tidak terpenuhi. Dalam pipeline, perilaku seperti ini membantu mencegah input bermasalah diproses diam-diam sebagai hasil yang valid.

### Hasil

```text
ID: latihan_cds
Panjang DNA: 21 nt
GC: 42.86%
Protein: MAFEWP
Panjang protein: 6 aa
```

Terdapat sembilan basa G atau C di antara 21 nukleotida. Pengelompokan kodonnya adalah `ATG GCT TTT GAA TGG CCC TAA`, dengan `TAA` sebagai kodon stop.

### Interpretasi Biologis

Protein hasil translasi memiliki enam residu karena kodon stop terminal tidak menjadi residu asam amino. Pada pemanggilan biasa `dna.translate()`, hasilnya adalah `MAFEWP*`, sedangkan `cds=True` tidak memasukkan penanda stop terminal.

Hasil ini konsisten dengan asumsi CDS lengkap yang dipakai dalam latihan. Namun, panjang dan GC saja tidak cukup untuk menyimpulkan fungsi protein, organisme asal, atau aktivitas biologisnya.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Menghubungkan Data Sekuensing dan Analisis

Pada topik sekuensing DNA dan NGS, data awal sering berupa FASTQ. Biopython dapat membaca rekaman, memeriksa panjang baca, mengakses kualitas, dan menyiapkan ringkasan sederhana sebelum analisis lanjutan.

Untuk pemrosesan NGS berskala besar, perangkat khusus sering lebih efisien. Biopython berguna sebagai penghubung antarformat, pembuat pemeriksaan khusus, dan sarana otomatisasi yang disesuaikan dengan pertanyaan penelitian.

### Menghubungkan Alignment dan BLAST

Materi alignment sebelumnya menjelaskan kecocokan, mismatch, gap, serta skor. `PairwiseAligner` memungkinkan konsep tersebut diterapkan langsung pada dua sekuens:

```python
from Bio.Align import PairwiseAligner

aligner = PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -0.5

alignment = aligner.align("ATGGCT", "ATGACT")[0]
print(alignment)
```

Skor di atas merupakan pilihan demonstrasi, bukan parameter universal. Pemilihan skor atau matriks substitusi harus mengikuti jenis sekuens dan tujuan analisis.

Alignment pasangan ini berbeda dari BLAST, yang mencari kemiripan terhadap basis data menggunakan pendekatan heuristik. Biopython dapat membantu mengolah hasil pencarian, tetapi tidak menggantikan pemahaman tentang cakupan alignment, signifikansi statistik, dan kualitas anotasi.

### Menghubungkan Statistika dan Reproduksibilitas

Panjang, GC, dan kualitas baca dapat diringkas menggunakan statistika deskriptif. Jika data berasal dari banyak sampel, tentukan unit analisis dengan jelas: rata-rata GC antarrekaman tidak selalu sama dengan GC seluruh nukleotida yang digabungkan.

Untuk akses NCBI melalui `Entrez`, ikuti kebijakan layanan, identifikasi pengguna sebagaimana diminta, dan hindari permintaan berlebihan. Simpan data input serta accession beserta versinya agar analisis dapat diulang meskipun isi basis data berkembang.

<a id="materi-6"></a>

## Ringkasan

- Biopython menyediakan komponen Python untuk mengelola dan menganalisis data biologis.
- `Seq` menyimpan sekuens, sedangkan `SeqRecord` menambahkan identitas dan metadata.
- `SeqIO` mendukung pembacaan serta penulisan berbagai format; konversi format dapat menghilangkan informasi.
- Perhitungan GC dan translasi memerlukan aturan yang jelas tentang ambiguitas, orientasi, kerangka baca, serta kode genetik.
- Hasil komputasi harus diperiksa secara biologis dan didokumentasikan bersama input, parameter, serta versi perangkat lunak.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan `Seq` dan `SeqRecord`. Mengapa ID rekaman penting ketika menganalisis banyak sekuens?
2. Sebuah FASTA berisi lima rekaman. Fungsi mana yang lebih sesuai, `SeqIO.read()` atau `SeqIO.parse()`? Jelaskan alasannya.
3. Modifikasi contoh konkret agar mencetak jumlah A, C, G, dan T. Gunakan hasilnya untuk memverifikasi GC sebesar 42,86%.
4. Hapus kodon terminal `TAA` dari contoh. Bandingkan perilaku `translate()` dan `translate(cds=True)`, lalu jelaskan makna perbedaannya.
5. Anda menerima DNA genom eukariotik dan diminta memperoleh protein. Informasi tambahan apa yang diperlukan sebelum translasi, dan mengapa menerjemahkan seluruh sekuens langsung berisiko menghasilkan interpretasi keliru?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Biopython Tutorial & Cookbook** — dokumentasi resmi untuk objek sekuens, `SeqIO`, alignment, Entrez, dan analisis struktur.
- **Dokumentasi API Biopython** — rujukan parameter dan perilaku fungsi; cocokkan dengan versi yang digunakan.
- **Dokumentasi Python** — terutama bagian string, iterator, pengelolaan berkas, lingkungan virtual, dan penanganan exception.
- **NCBI Bookshelf dan dokumentasi NCBI** — sumber untuk format rekaman biologis, kode genetik, GenBank, BLAST, dan layanan Entrez.
- **Dokumentasi UniProt dan Ensembl** — membantu memahami anotasi protein, transkrip, CDS, serta hubungan antara rekaman basis data.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/02-BioPython/main.py`

<details><summary>Contoh output</summary>

```text
=== Pengenalan Biopython | Bioinformatics ===
Python: bahasa pemrograman umum.
Biopython: kumpulan modul biologi; nama paket impornya adalah Bio.
Biopython bukan aplikasi satu tombol: komponennya dirangkai dalam skrip.
Demo ini memakai standard library saja, bukan Biopython asli.
Pemetaan konsep: SeqDemo ~ Seq; SeqRecordDemo ~ SeqRecord.
parse_fasta/write_fasta mencontohkan peran SeqIO secara terbatas.
Sumber data: dua sekuens sintetis yang ditulis langsung dalam kode.

Jumlah rekaman yang dibaca dari teks FASTA: 2

ID              : contoh_1
Deskripsi       : DNA sintetis untuk latihan
DNA (5' -> 3')  : ATGGCTTTTGAATGGCCCTAA
Panjang         : 21 nukleotida
GC              : 42.86%
dna[0:3]        : ATG (posisi biologis 1–3)
dna[3:6]        : GCT (posisi biologis 4–6)
Komplemen balik : TTAGGGCCATTCAAAAGCCAT (5' -> 3')
RNA pengode     : AUGGCUUUUGAAUGGCCCUAA
Translasi       : MAFEWP*
Residu non-stop : 6

ID              : contoh_2
Deskripsi       : DNA sintetis pembanding
DNA (5' -> 3')  : ATGAAACCCGGGTGA
Panjang         : 15 nukleotida
GC              : 53.33%
dna[0:3]        : ATG (posisi biologis 1–3)
dna[3:6]        : AAA (posisi biologis 4–6)
Komplemen balik : TCACCCGGGTTTCAT (5' -> 3')
RNA pengode     : AUGAAACCCGGGUGA
Translasi       : MKPG*
Residu non-stop : 4

=== Menulis kembali sebagai teks FASTA ===
>contoh_1 DNA sintetis untuk latihan
ATGGCTTTTGAA
TGGCCCTAA
>contoh_2 DNA sintetis pembanding
ATGAAACCCGGG
TGA
Uji baca -> tulis -> baca mempertahankan data: True

=== Validasi dan asumsi biologis ===
Simbol ambigu (ATGNNNTAA): ditolak — Simbol DNA tidak didukung: N
Kodon parsial (ATGA): ditolak — Panjang DNA bukan kelipatan tiga; kodon parsial ditolak.

Catatan interpretasi:
- Translasi memakai kode genetik standar dan kerangka baca indeks 0.
- '*' berarti kodon stop, bukan residu asam amino.
- Translasi ini tidak memvalidasi CDS, mencari ORF, atau memodelkan splicing.
- Mengganti T dengan U bukan simulasi lengkap proses transkripsi.
- GC saja tidak membuktikan fungsi gen atau hubungan evolusi.
- Demo hanya mendukung DNA A/C/G/T dan subset FASTA sederhana.
- Biopython asli mendukung lebih banyak format dan anotasi.
- Untuk reproduksibilitas, catat versi perangkat lunak dan asal data.
```

</details>
