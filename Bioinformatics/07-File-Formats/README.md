# Format File Biologis: FASTA, FASTQ, GenBank, SAM/BAM, VCF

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

> **Inti materi:** Memahami format file biologis memungkinkan kita membaca, memvalidasi, dan menghubungkan data sekuens, hasil pemetaan, anotasi, serta variasi genetik secara benar.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan struktur dan kegunaan FASTA, FASTQ, GenBank, SAM/BAM, dan VCF.
- Membaca elemen penting dalam setiap format, termasuk identifier, kualitas basa, koordinat, dan anotasi.
- Menelusuri perubahan representasi data dari hasil sekuensing hingga kandidat varian.
- Memeriksa konsistensi file menggunakan Python dan perangkat baris perintah.
- Mengenali kesalahan interpretasi yang dapat memengaruhi kesimpulan biologis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Format file sebagai kontrak pertukaran data

Format file menetapkan bagaimana informasi disusun agar dapat dipahami oleh manusia maupun perangkat lunak. Dua file yang sama-sama berisi huruf DNA belum tentu menyimpan informasi yang sama: FASTA menyimpan sekuens, sedangkan FASTQ juga menyimpan kualitas setiap basa.

Ekstensi seperti `.fa`, `.fastq`, atau `.vcf` membantu mengenali file, tetapi bukan jaminan bahwa isinya benar. Pemeriksaan isi, struktur, dan metadata tetap diperlukan sebelum analisis.

Informasi biologis juga bergantung pada konteks. Posisi varian, misalnya, hanya bermakna jika kita mengetahui nama sekuens referensi dan versi rakitan genom yang digunakan.

### 2. FASTA: sekuens tanpa kualitas per basa

FASTA digunakan untuk menyimpan sekuens nukleotida atau protein. Setiap rekaman dimulai dengan baris header berawalan `>`, kemudian diikuti satu atau beberapa baris sekuens.

```text
>chrDemo sekuens DNA sintetis
ACGTACGTACGT
```

Bagian awal header biasanya diperlakukan sebagai identifier, sedangkan teks setelahnya dapat menjadi deskripsi. Namun, aturan pemisahan header dapat berbeda antarperangkat lunak; gunakan identifier sederhana, unik, dan konsisten.

FASTA dapat memuat banyak rekaman. Format ini umum digunakan untuk genom referensi, transkrip, protein, dan sekuens masukan analisis filogenetik.

Huruf seperti `N` pada DNA menyatakan basa yang tidak diketahui. Kode ambiguitas IUPAC lain, misalnya `R` untuk A atau G, juga dapat digunakan jika didukung oleh alat analisis.

FASTA tidak memiliki kolom kualitas per basa atau struktur anotasi fitur standar. Karena itu, FASTA saja tidak dapat menjelaskan tingkat keyakinan pembacaan maupun lokasi ekson secara terstruktur.

### 3. FASTQ: sekuens dan kualitas pembacaan

FASTQ lazim digunakan untuk menyimpan *reads*, yaitu hasil pembacaan fragmen oleh instrumen sekuensing. Dalam bentuk yang paling umum, setiap rekaman terdiri atas empat baris:

```text
@read001
ACGTTCGT
+
IIIIIIII
```

Baris pertama adalah identifier yang diawali `@`. Baris kedua berisi sekuens, baris ketiga dimulai dengan `+`, dan baris keempat menyimpan karakter kualitas.

Jumlah karakter kualitas harus sama dengan jumlah basa. Pada contoh tersebut, delapan basa memiliki delapan nilai kualitas.

Kualitas Phred menyatakan hubungan antara skor kualitas dan probabilitas kesalahan pemanggilan basa:

$$
Q = -10\log_{10}(P_{\text{error}})
$$

Dengan demikian, Q20 berarti probabilitas kesalahan yang diperkirakan sebesar 0,01, sedangkan Q30 sebesar 0,001. Skor ini merupakan estimasi dari sistem pemanggilan basa, bukan jaminan bahwa suatu basa pasti benar.

Dalam pengodean Phred+33, yang umum digunakan pada FASTQ modern:

$$
Q = \operatorname{ord}(c) - 33
$$

Karakter `I` menghasilkan Q40. Beberapa data lama memakai pengodean berbeda, sehingga asumsi pengodean harus diperiksa jika asal data tidak jelas.

Untuk data *paired-end*, pasangan read sering disimpan dalam dua file, misalnya `sample_R1.fastq.gz` dan `sample_R2.fastq.gz`. Identifier dan urutan pasangan harus tetap cocok setelah penyaringan.

### 4. GenBank: sekuens beserta anotasi biologis

Format GenBank menggabungkan sekuens dengan metadata dan anotasi fitur. Rekamannya dapat memuat identitas organisme, sumber sampel, referensi publikasi, serta lokasi gen dan bagian pengode protein.

Komponen yang sering dijumpai meliputi:

- `LOCUS`: informasi ringkas rekaman, termasuk panjang sekuens.
- `DEFINITION`: deskripsi sekuens.
- `ACCESSION` dan `VERSION`: identitas rekaman dan versi sekuens.
- `FEATURES`: fitur biologis beserta lokasinya.
- `ORIGIN`: sekuens.
- `//`: penutup rekaman.

Berikut cuplikan bagian fitur, bukan rekaman GenBank lengkap:

```text
FEATURES             Location/Qualifiers
     gene            1..900
                     /gene="geneX"
     CDS             join(1..120,201..380,501..900)
                     /gene="geneX"
                     /product="hypothetical protein"
```

`gene` menandai wilayah gen, sedangkan `CDS` menunjukkan bagian yang digunakan untuk menghasilkan protein. `join(...)` menyatukan beberapa segmen; `complement(...)` menunjukkan lokasi pada untai komplemen.

Koordinat lokasi pada teks GenBank menggunakan penomoran mulai dari 1 dan batas akhir inklusif. Akan tetapi, pustaka pemrograman dapat mengubahnya menjadi representasi internal lain, sehingga koordinat hasil parsing perlu diperiksa.

### 5. SAM dan BAM: hasil pemetaan terhadap referensi

SAM adalah format teks untuk menyimpan alignment sekuens terhadap referensi. BAM menyimpan informasi alignment dalam representasi biner yang lebih ringkas dan efisien untuk diproses.

Header SAM diawali `@`, misalnya `@SQ` untuk mendeskripsikan sekuens referensi. Setiap rekaman alignment memiliki 11 kolom wajib yang dipisahkan tab, disusul tag opsional.

| Kolom | Makna utama |
|---|---|
| `QNAME` | Nama read atau template |
| `FLAG` | Kombinasi penanda status dalam bentuk bit |
| `RNAME` | Nama sekuens referensi |
| `POS` | Posisi awal alignment paling kiri, mulai dari 1 |
| `MAPQ` | Kualitas pemetaan |
| `CIGAR` | Pola operasi alignment |
| `RNEXT`, `PNEXT` | Referensi dan posisi pasangan |
| `TLEN` | Panjang template menurut definisi SAM |
| `SEQ`, `QUAL` | Sekuens dan kualitas basa |

CIGAR merangkum bagaimana read berhubungan dengan referensi. Operasi `M` berarti posisi yang disejajarkan, tetapi dapat mencakup kecocokan maupun ketidakcocokan; `=` secara khusus berarti cocok dan `X` berarti tidak cocok.

Operasi lain mencakup `I` untuk insersi terhadap referensi, `D` untuk delesi, `N` untuk wilayah referensi yang dilewati, serta `S` untuk *soft clipping*. Sebagai contoh, `4M1I3M` menggunakan delapan basa read tetapi hanya tujuh basa referensi.

`MAPQ` berbeda dari kualitas basa dalam FASTQ. Kualitas basa menilai kemungkinan kesalahan identitas basa, sedangkan kualitas pemetaan menilai ketidakpastian penempatan alignment; nilai `255` pada SAM berarti kualitas pemetaan tidak tersedia.

BAM biasanya diurutkan berdasarkan koordinat sebelum dibuatkan indeks. Indeks BAI atau CSI memungkinkan pengambilan wilayah tertentu tanpa membaca seluruh file, tetapi memerlukan urutan dan struktur file yang sesuai.

### 6. VCF: representasi varian terhadap referensi

VCF menyimpan varian beserta metadata dan, jika tersedia, informasi per sampel. Header metadata dimulai dengan `##`, sementara baris nama kolom dimulai dengan `#CHROM`.

Kolom intinya adalah:

| Kolom | Makna |
|---|---|
| `CHROM`, `POS` | Sekuens referensi dan posisi varian |
| `ID` | Identifier varian, atau `.` jika tidak tersedia |
| `REF`, `ALT` | Alel referensi dan alel alternatif |
| `QUAL` | Kualitas pemanggilan varian |
| `FILTER` | Status penyaringan |
| `INFO` | Anotasi tingkat rekaman |
| `FORMAT` | Susunan nilai per sampel, jika ada |

Genotipe `0/1` menyatakan satu alel referensi dan satu alel alternatif pertama dalam representasi diploid yang belum difasekan. `1/1` menyatakan dua salinan alel alternatif pertama, sedangkan `0|1` menyertakan informasi fase.

Tanda `.` menyatakan nilai hilang. Pada kolom `FILTER`, `PASS` berarti lolos filter yang diterapkan, sementara `.` berarti informasi penyaringan belum diterapkan atau tidak tersedia; keduanya tidak identik.

Untuk insersi dan delesi sederhana, VCF biasanya menyertakan basa jangkar. Delesi `T` setelah `A`, misalnya, dapat direpresentasikan sebagai `REF=AT` dan `ALT=A`; normalisasi diperlukan agar representasi varian konsisten.

### 7. Koordinat dan miskonsepsi umum

SAM `POS` dan VCF `POS` menggunakan koordinat mulai dari 1. Namun, banyak API Python menggunakan indeks mulai dari 0 dan interval setengah terbuka: awal termasuk, akhir tidak termasuk.

Versi referensi juga harus sama. Posisi yang identik pada dua rakitan genom berbeda belum tentu menunjuk lokasi biologis yang sama.

**Miskonsepsi umum:** “Read yang berbeda dari referensi pasti menunjukkan varian.”

**Koreksi:** Perbedaan dapat berasal dari kesalahan sekuensing, pemetaan ambigu, kontaminasi, atau artefak alignment. Pemanggilan varian memerlukan evaluasi bukti, kualitas, kedalaman, dan model analisis yang sesuai.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan fungsi format

| Format | Informasi utama | Kualitas basa | Anotasi terstruktur | Penggunaan umum |
|---|---|---|---|---|
| FASTA | Sekuens | Tidak | Tidak secara standar | Referensi dan kumpulan sekuens |
| FASTQ | Read dan kualitas | Ya | Terbatas | Data sekuensing |
| GenBank | Sekuens, metadata, fitur | Tidak secara standar | Ya | Interpretasi gen dan fitur |
| SAM/BAM | Alignment terhadap referensi | Umumnya ada | Tag alignment | Evaluasi pemetaan |
| VCF | Varian dan informasi sampel | Bukan kualitas per basa | Ya | Analisis variasi genetik |

### Alur dari read menuju interpretasi varian

```mermaid
flowchart TD
    A[FASTQ] --> B[Kontrol kualitas]
    B --> C[Pemetaan]
    D[Referensi FASTA] --> C
    C --> E[SAM atau BAM]
    E --> F[Pengurutan dan indeks]
    F --> G[Pemanggilan varian]
    D --> G
    G --> H[VCF]
    H --> I[Anotasi dan interpretasi]
    J[Anotasi GenBank] --> I
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dari read FASTQ menuju interpretasi varian. Simpul menunjukkan data atau tahap pengolahan, sedangkan panah menunjukkan masukan yang diperlukan. Diagram ini menyederhanakan praktik nyata: anotasi sering menggunakan GFF/GTF atau basis data khusus, dan alur berbasis perakitan atau sekuensing RNA dapat berbeda.

<a id="materi-4"></a>

## Contoh Konkret

### Input: referensi dan satu read sintetis

Gunakan referensi pendek berikut sebagai `reference.fa`:

```text
>chrDemo
ACGTACGTACGT
```

Simpan read berikut sebagai `reads.fastq`:

```text
@read001
ACGTTCGT
+
IIIIIIII
```

Pada delapan posisi pertama referensi, read berbeda di posisi 5: referensi memiliki `A`, sedangkan read memiliki `T`. Data ini sengaja sangat kecil untuk latihan, bukan untuk menyimpulkan genotipe biologis.

### Langkah 1: membaca dan memeriksa FASTQ

Dengan Biopython yang sudah terpasang:

```python
from Bio import SeqIO

for record in SeqIO.parse("reads.fastq", "fastq"):
    sequence = str(record.seq)
    qualities = record.letter_annotations["phred_quality"]

    assert len(sequence) == len(qualities)
    print(record.id, sequence)
    print("Panjang:", len(sequence))
    print("Rerata kualitas:", sum(qualities) / len(qualities))
```

Hasilnya menunjukkan read sepanjang delapan basa dengan rerata kualitas 40. Parser membantu memeriksa struktur dasar, tetapi tidak membuktikan bahwa read berasal dari organisme atau lokasi genom yang benar.

### Langkah 2: mempelajari representasi alignment

Berikut `alignment.sam` yang disusun manual untuk latihan. Kolomnya harus dipisahkan dengan tab.

```text
@HD	VN:1.6	SO:unsorted
@SQ	SN:chrDemo	LN:12
read001	0	chrDemo	1	255	8M	*	0	0	ACGTTCGT	IIIIIIII
```

`POS=1` berarti alignment dimulai pada basa pertama referensi. `8M` menyatakan delapan posisi disejajarkan, bukan delapan kecocokan sempurna; `MAPQ=255` dipilih untuk menyatakan kualitas pemetaan tidak tersedia.

Ubah menjadi BAM, urutkan, lalu buat indeks menggunakan SAMtools:

```bash
samtools faidx reference.fa
samtools view -b -o alignment.bam alignment.sam
samtools sort -o alignment.sorted.bam alignment.bam
samtools index alignment.sorted.bam
samtools view alignment.sorted.bam chrDemo:1-8
```

Hasilnya adalah BAM terurut beserta indeksnya. Proses konversi dan pengurutan tidak melakukan pemetaan ulang atau menilai apakah posisi read benar.

### Langkah 3: merepresentasikan kandidat varian

VCF ilustratif berikut mencatat perbedaan `A` menjadi `T` pada posisi 5:

```text
##fileformat=VCFv4.2
##contig=<ID=chrDemo,length=12>
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
##FORMAT=<ID=DP,Number=1,Type=Integer,Description="Read depth">
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	sampleDemo
chrDemo	5	.	A	T	.	.	.	GT:DP	./.:1
```

Rekaman ini dibuat manual, bukan hasil pemanggil varian. `./.` menyatakan genotipe diploid tidak ditentukan, sedangkan `DP=1` menyatakan kedalaman ilustratif satu read.

**Interpretasi biologis:** terdapat kandidat substitusi A menjadi T relatif terhadap referensi. Bukti ini belum cukup untuk menyimpulkan heterozigositas, homozigositas, dampak protein, atau hubungan dengan penyakit; diperlukan lebih banyak bukti dan konteks anotasi.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Analisis filogenetik dan pembelajaran mesin

FASTA dapat menjadi masukan alignment multipel sebelum rekonstruksi pohon filogenetik. Namun, FASTA biasa dan FASTA yang sudah disejajarkan harus dibedakan karena karakter celah dan kesetaraan posisi memengaruhi analisis.

Dalam pembelajaran mesin, sekuens dapat diubah menjadi fitur k-mer atau representasi numerik lain. Pemahaman format membantu mencegah kualitas rendah, data duplikat, atau sampel terkait masuk secara keliru ke tahap pelatihan dan pengujian.

### Linux, basis data, dan reproduksibilitas

Perintah shell memudahkan pemeriksaan file besar, tetapi parser khusus lebih aman untuk struktur kompleks. Misalnya, mencari karakter `@` saja tidak cukup untuk menghitung read FASTQ karena karakter tersebut juga dapat muncul dalam baris kualitas.

Metadata seperti sampel, versi referensi, versi perangkat lunak, dan parameter analisis sebaiknya disimpan bersama hasil. Basis data SQL dapat menghubungkan metadata tersebut, sedangkan file BAM dan VCF tetap dipertahankan sebagai keluaran analisis yang dapat ditelusuri.

<a id="materi-6"></a>

## Ringkasan

- **FASTA** menyimpan sekuens, sedangkan **FASTQ** menambahkan kualitas per basa.
- **GenBank** menggabungkan sekuens dengan metadata dan anotasi fitur biologis.
- **SAM/BAM** merepresentasikan alignment; CIGAR, FLAG, dan MAPQ harus dibaca sesuai definisinya.
- **VCF** menyimpan varian relatif terhadap referensi beserta informasi kualitas dan sampel.
- Validitas struktur file tidak otomatis menjamin validitas kesimpulan biologis.
- Konsistensi koordinat, nama referensi, versi rakitan, dan metadata menentukan keterulangan analisis.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Mengapa FASTA tidak dapat menggantikan FASTQ untuk mengevaluasi kualitas pembacaan sekuensing?
2. Hitung probabilitas kesalahan untuk Q20 dan Q40. Apa keterbatasan interpretasi skor tersebut?
3. Pada CIGAR `4M1I3M`, berapa basa read dan basa referensi yang digunakan? Apakah `M` selalu berarti cocok?
4. Jelaskan arti `REF=A`, `ALT=T`, dan `GT=0/1` pada VCF. Mengapa informasi versi referensi diperlukan?
5. Jika sepuluh read berbeda dari referensi pada posisi yang sama, pemeriksaan apa saja yang perlu dilakukan sebelum menyimpulkan adanya varian biologis?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **NCBI:** dokumentasi format FASTA dan *GenBank Sample Record* untuk struktur sekuens dan anotasi.
- **Dokumentasi Biopython:** bagian `SeqIO` dan `SeqRecord` untuk membaca serta menulis format biologis.
- **Spesifikasi SAM/BAM dan VCF dari proyek HTS specifications:** rujukan teknis untuk kolom, tag, dan aturan representasi.
- **Dokumentasi SAMtools dan BCFtools:** pengolahan alignment, pengindeksan, pemeriksaan, dan manipulasi varian.
- **Dokumentasi Ensembl:** konteks rakitan genom, anotasi, dan interpretasi variasi genetik.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/07-File-Formats/main.py`

<details><summary>Contoh output</summary>

```text
FORMAT BIOLOGIS — data sintetis, seluruh proses di memori
Parser edukatif terbatas; bukan validator semua variasi format.

1. FASTA: identifier, deskripsi, dan sekuens; tanpa kualitas basa.
   chrDemo: 12 basa, ACGTACGTACGT; rakitan sintetis demo-v1
   fragmenN: 6 basa, ACGTRN; contoh basa ambigu
   N = tidak diketahui; R = A atau G. Parser ini khusus DNA, bukan protein.

2. FASTQ: satu kualitas untuk setiap basa; demo memakai Phred+33.
   read001: ACGTTCGT, kualitas=IIIIIIII
   Skor per basa: [40, 40, 40, 40, 40, 40, 40, 40]
   Q20: estimasi P(error) = 0.01
   Q30: estimasi P(error) = 0.001
   Q40: estimasi P(error) = 0.0001
   Skor kualitas adalah estimasi, bukan jaminan kebenaran.

3. GenBank: sekuens beserta anotasi terstruktur.
   LOCUS chrDemo, 12 bp; cocok dengan FASTA.
   gene 1..8: ACGTACGT
   Lokasi sederhana ini 1-based inklusif; Python memakai irisan 0-based.
   join(), complement(), dan lokasi parsial tidak diparse dalam demo.

4. SAM/BAM: representasi hasil pemetaan read.
   read001 -> chrDemo:1, CIGAR=8M, FLAG=0, MAPQ=60
   FLAG=0: read terpetakan maju, bukan pasangan dalam contoh ini.
   M mencakup basa cocok maupun mismatch; bukan berarti semuanya cocok.
   MAPQ menilai pemetaan, berbeda dari kualitas pemanggilan setiap basa.
   BAM adalah representasi biner data alignment, umumnya berkompresi BGZF.
   BAM tidak didemokan sebagai teks; mengganti ekstensi bukan konversi.
   Perbandingan ke referensi menemukan: [('chrDemo', 5, 'A', 'T')]

5. VCF: kandidat variasi relatif terhadap rakitan demo-v1.
   chrDemo:5 A>T; QUAL=40, FILTER=PASS, GT=0/1
   POS SAM/VCF bersifat 1-based; referensi Python diakses dengan POS-1.
   GT 0/1 menyatakan heterozigot tak berfase: alel REF dan ALT pertama.
   QUAL VCF bukan kualitas basa FASTQ; FILTER=PASS bukan bukti kepastian.
   GT dan QUAL di sini data ilustratif, bukan hasil inferensi satu read.
   Satu mismatch belum membuktikan varian: perlu kedalaman, kualitas,
   dukungan antar-read, bias strand, dan kecocokan rakitan referensi.

6. Contoh pemeriksaan yang sengaja gagal:
   Terdeteksi [FASTQ: panjang kualitas salah]: Panjang sekuens dan kualitas FASTQ berbeda.
   Terdeteksi [VCF: REF salah terhadap FASTA]: REF VCF tidak cocok dengan FASTA.

Alur representasi: FASTA referensi + FASTQ read -> SAM/BAM -> kandidat VCF.
GenBank menambahkan konteks anotasi; ID kontig dan versi rakitan harus cocok.
Semua pemeriksaan contoh selesai tanpa berkas, jaringan, atau alat eksternal.
```

</details>
