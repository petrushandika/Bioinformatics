# Database Biologis: NCBI, UniProt, Ensembl, PDB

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

> **Inti materi:** Database biologis memungkinkan kita menghubungkan sekuens, gen, fungsi protein, variasi genom, dan struktur molekul menjadi bukti biologis yang dapat ditelusuri.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Membedakan cakupan dan jenis informasi yang tersedia di NCBI, UniProt, Ensembl, dan PDB.
- Menelusuri hubungan antara gen, transkrip, protein, dan struktur menggunakan pengenal atau *identifier* yang tepat.
- Memilih database dan format unduhan sesuai pertanyaan penelitian.
- Mengevaluasi kualitas anotasi, bukti pendukung, versi data, dan keterbatasan interpretasinya.
- Menyusun alur pengambilan data yang dapat direproduksi untuk analisis bioinformatika.

<a id="materi-2"></a>

## Konsep Utama

### 1. Database biologis sebagai sistem pengetahuan

Database biologis bukan sekadar tempat menyimpan berkas. Sebuah rekaman biasanya menggabungkan data utama, metadata, anotasi, referensi publikasi, dan tautan ke rekaman lain.

Sebagai contoh, sekuens protein dapat dilengkapi nama organisme, fungsi, domain, lokasi subseluler, serta bukti eksperimen. Informasi tersebut membantu peneliti memahami makna biologis sekuens, bukan hanya membaca urutan asam aminonya.

Secara umum, sumber data dapat dibedakan menjadi:

- **Arsip primer:** menyimpan data yang diserahkan peneliti, seperti sekuens nukleotida atau struktur hasil eksperimen.
- **Sumber referensi dan terkurasi:** menyusun, meninjau, atau mengintegrasikan data menjadi representasi rujukan.
- **Sumber integratif:** menghubungkan berbagai jenis data, misalnya genom, variasi, ekspresi, dan fungsi.

Kategori tersebut tidak selalu terpisah tegas. Satu organisasi dapat menyediakan arsip primer sekaligus sumber referensi dan perangkat analisis.

### 2. NCBI: ekosistem informasi biomedis

**National Center for Biotechnology Information atau NCBI** merupakan pusat sumber daya, bukan satu database tunggal. Pemilihan layanan di dalamnya harus mengikuti jenis data yang dibutuhkan.

Beberapa sumber penting meliputi:

- **Gene:** informasi berpusat pada gen, termasuk simbol, lokasi genom, dan tautan ke transkrip serta protein.
- **Nucleotide dan GenBank:** penelusuran rekaman sekuens nukleotida; GenBank merupakan arsip sekuens yang menerima kiriman data.
- **RefSeq:** koleksi sekuens referensi untuk genom, transkrip, dan protein, dengan anotasi melalui proses komputasional dan kurasi.
- **SRA:** arsip data pembacaan sekuensing dan metadata terkait.
- **GEO:** sumber data genomik fungsional, termasuk berbagai eksperimen ekspresi.
- **ClinVar:** laporan hubungan antara variasi genetik dan kondisi kesehatan, beserta informasi penilaian serta bukti yang diserahkan.

**BLAST** adalah alat pencarian kemiripan sekuens, bukan database itu sendiri. Ketika menjalankan BLAST, pengguna harus memilih database target yang sesuai.

Penting pula membedakan GenBank dan RefSeq. Rekaman GenBank terutama merepresentasikan data yang diserahkan, sedangkan RefSeq bertujuan menyediakan koleksi referensi; keduanya tidak boleh dianggap selalu identik.

### 3. UniProt: pengetahuan yang berpusat pada protein

**UniProt** menyediakan sekuens protein dan informasi fungsionalnya. Bagian yang paling sering digunakan untuk pembelajaran adalah **UniProt Knowledgebase atau UniProtKB**.

UniProtKB memiliki dua kelompok utama:

- **Swiss-Prot:** rekaman yang telah ditinjau melalui kurasi manual.
- **TrEMBL:** rekaman yang belum ditinjau secara manual dan terutama memiliki anotasi komputasional.

Status *reviewed* meningkatkan keterlacakan kurasi, tetapi tidak berarti semua pernyataan dalam rekaman telah diuji secara eksperimen. Pengguna tetap perlu memeriksa bukti untuk setiap anotasi, misalnya fungsi katalitik, lokasi subseluler, atau interaksi.

Satu rekaman dapat memuat sekuens kanonik dan informasi isoform. Sekuens kanonik adalah sekuens representatif yang dipilih untuk rekaman tersebut, bukan jaminan bahwa sekuens itu merupakan bentuk paling dominan di semua jaringan atau kondisi.

Untuk mengambil sekuens gunakan FASTA. Untuk membaca fitur dan bukti secara terstruktur, format teks teranotasi, TSV dengan kolom pilihan, atau JSON sering lebih sesuai.

### 4. Ensembl: genom dalam konteks koordinat

**Ensembl** menyediakan anotasi genom dan sarana penelusuran hubungan antara gen, transkrip, protein, serta koordinat genom. Sumber ini berguna ketika pertanyaan penelitian memerlukan konteks kromosom, ekson, variasi, regulasi, atau perbandingan antarspesies.

Tiga tingkat objek penting adalah:

- **Gen:** lokus yang dapat menghasilkan satu atau lebih transkrip.
- **Transkrip:** hasil transkripsi dengan susunan ekson tertentu.
- **Protein:** produk translasi dari transkrip pengode protein.

Tidak semua gen menghasilkan protein, dan tidak semua transkrip dari gen pengode protein memiliki produk protein yang sama. Pemilihan transkrip memengaruhi penafsiran perubahan nukleotida maupun asam amino.

Ensembl menggunakan pengenal stabil, misalnya awalan `ENSG`, `ENST`, dan `ENSP` untuk objek manusia. Pengenal stabil tetap dapat memperoleh nomor versi ketika representasi objek berubah; karena itu, catat pula **rilis Ensembl** dan **rakitan genom**.

Koordinat juga perlu diperhatikan. Sebagai contoh, GFF/GTF umumnya menggunakan koordinat berbasis satu dengan kedua ujung inklusif, sedangkan BED menggunakan awal berbasis nol dan akhir eksklusif.

### 5. PDB: struktur tiga dimensi makromolekul

**Protein Data Bank atau PDB** merupakan arsip struktur tiga dimensi makromolekul biologis yang dikelola melalui kemitraan wwPDB. Data dapat diakses melalui portal seperti RCSB PDB dan PDBe.

Walaupun namanya menyebut protein, PDB juga mencakup struktur asam nukleat dan kompleks dengan berbagai komponen. Metode utama penentuan struktur mencakup kristalografi sinar-X, mikroskopi elektron kriogenik, dan NMR.

Sebuah entri dapat memuat beberapa rantai, ligan, serta model struktur. **Unit asimetris** pada struktur kristal tidak selalu sama dengan **rakitan biologis** yang relevan secara fungsional.

Struktur juga tidak selalu mencakup protein lengkap. Daerah fleksibel dapat tidak teramati, konstruksi eksperimen dapat dipotong, dan mutasi dapat sengaja diperkenalkan untuk membantu eksperimen.

Untuk unduhan, **PDBx/mmCIF** lebih sesuai sebagai format standar modern dibanding format PDB lama yang memiliki berbagai keterbatasan representasi. Kualitas struktur harus dinilai melalui laporan validasi, metode eksperimen, dan metrik yang sesuai; resolusi saja tidak merangkum seluruh kualitas model.

### 6. Pengenal, pemetaan, dan bukti

Simbol gen nyaman dibaca manusia, tetapi tidak selalu unik atau stabil. Untuk analisis terprogram, simpan pengenal database, organisme, versi, dan tanggal akses.

Hubungan antardatabase tidak selalu satu-ke-satu. Satu gen dapat memiliki banyak transkrip, satu protein dapat dipetakan ke beberapa struktur, dan satu struktur dapat mengandung beberapa protein.

Pemetaan juga dapat berbeda akibat pembaruan anotasi atau perbedaan representasi isoform. Selalu periksa kesesuaian sekuens, bukan hanya kesamaan nama.

### 7. Miskonsepsi umum: semua anotasi adalah fakta eksperimen

**Miskonsepsi:** Jika fungsi protein tertulis di database, fungsi tersebut pasti telah dibuktikan langsung pada protein itu.

**Koreksi:** Anotasi dapat berasal dari eksperimen, prediksi komputasional, atau transfer informasi berdasarkan kemiripan. Kekuatan kesimpulan harus mengikuti jenis bukti, organisme yang diteliti, dan konteks eksperimennya.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan sumber utama

| Sumber | Fokus utama | Contoh objek | Cocok untuk | Hal yang perlu diperiksa |
|---|---|---|---|---|
| NCBI | Ekosistem data molekuler dan biomedis | Gen, sekuens, pembacaan, variasi | Menemukan data dan rekaman referensi | Database spesifik, status rekaman, versi |
| UniProt | Sekuens dan fungsi protein | Rekaman protein, isoform, fitur | Menafsirkan fungsi dan karakteristik protein | Status tinjauan dan bukti anotasi |
| Ensembl | Anotasi genom dan koordinat | Gen, transkrip, ekson, protein | Analisis berbasis genom dan transkrip | Rakitan genom, rilis, transkrip |
| PDB | Struktur makromolekul | Entri, entitas, rantai, ligan | Mengkaji hubungan struktur dan fungsi | Cakupan sekuens, rakitan, validasi |

### Alur integrasi data

```mermaid
flowchart TD
    A[Pertanyaan biologis] --> B[Gen dan organisme]
    B --> C[NCBI Gene]
    B --> D[Ensembl]
    C --> E[Transkrip dan protein]
    D --> E
    E --> F[UniProt]
    F --> G[Fungsi dan bukti]
    F --> H[PDB]
    H --> I[Struktur dan validasi]
    G --> J[Interpretasi terpadu]
    I --> J
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dimulai dengan pertanyaan biologis dan penentuan gen serta organisme. Simpul menunjukkan objek atau sumber informasi, sedangkan panah menunjukkan langkah penelusuran. Diagram menyederhanakan proses: pengguna dapat memulai dari struktur atau sekuens, dan pemetaan antarsumber tidak selalu tersedia atau bersifat satu-ke-satu.

<a id="materi-4"></a>

## Contoh Konkret

### Studi kasus: menghubungkan gen HBB dengan struktur hemoglobin

**Pertanyaan:** Bagaimana informasi gen, sekuens protein, dan struktur membantu memahami fungsi beta-globin manusia?

**Input:** simbol gen `HBB`, organisme *Homo sapiens*, dan tujuan mempelajari protein normal. Contoh ini memakai pengenal yang dapat dicari kembali; anotasi terkini tetap perlu diperiksa saat praktik.

#### Langkah 1: pastikan identitas gen

Cari `HBB` pada NCBI Gene dan batasi organisme menjadi manusia. Rekaman gen manusia ini memiliki Gene ID `3043`.

Periksa nama gen, organisme, lokasi, dan tautan ke sekuens referensi. Ini mencegah tertukarnya gen dengan anggota keluarga globin lain atau rekaman dari organisme berbeda.

#### Langkah 2: pelajari konteks transkrip

Buka tautan Ensembl atau cari `HBB` langsung di Ensembl. Catat rakitan genom, rilis, transkrip yang dipilih, serta hubungan transkrip dengan produk proteinnya.

Unduh anotasi atau sekuens bila diperlukan. Jangan menggabungkan koordinat dari rakitan berbeda tanpa proses konversi dan validasi.

#### Langkah 3: periksa protein di UniProt

Cari entri beta-globin manusia dengan aksesion UniProtKB `P68871`. Periksa sekuens, anotasi fungsi, fitur, dan referensi pendukung.

Kode berikut mengambil FASTA melalui layanan REST UniProt. Kode memerlukan koneksi internet dan paket `requests`.

```python
from pathlib import Path
import requests

accession = "P68871"
url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"

response = requests.get(url, timeout=30)
response.raise_for_status()

lines = response.text.strip().splitlines()
if not lines or not lines[0].startswith(">"):
    raise ValueError("Respons bukan rekaman FASTA yang diharapkan.")

sequence = "".join(lines[1:])
Path(f"{accession}.fasta").write_text(
    response.text, encoding="utf-8"
)

print("Header:", lines[0])
print("Panjang sekuens:", len(sequence))
```

**Hasil kode:** berkas `P68871.fasta`, header rekaman, dan panjang sekuens yang diambil saat eksekusi. Simpan juga tanggal akses serta metadata versi secara terpisah agar pengambilan data dapat ditelusuri.

#### Langkah 4: hubungkan dengan struktur

Dari tautan struktur di UniProt, pilih entri PDB yang mencakup beta-globin. Periksa rantai yang sesuai, keberadaan heme, keadaan ligan, mutasi, dan rakitan biologis.

Bandingkan sekuens rantai struktur dengan sekuens UniProt. Penomoran residu dapat berbeda karena pemrosesan protein, desain konstruksi, atau konvensi penomoran; jangan langsung menyamakan nomor posisi.

#### Hasil dan interpretasi biologis

Hasil penelusuran berupa paket informasi yang menghubungkan identitas gen, transkrip terpilih, sekuens protein, anotasi fungsi, dan struktur terkait. Beta-globin berpartisipasi dalam kompleks hemoglobin bersama subunit lain, dengan heme sebagai komponen penting pengikatan oksigen.

Struktur membantu melihat posisi residu dan lingkungan molekulnya, sedangkan anotasi protein menjelaskan fungsi serta bukti pendukung. Namun, kedekatan suatu residu dengan heme saja belum membuktikan dampak fungsional sebuah varian; diperlukan bukti tambahan.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Integrasi dengan format file dan SQL

Materi format file menjadi dasar untuk memilih representasi data. FASTA sesuai untuk sekuens, GFF/GTF untuk anotasi genom, VCF untuk variasi, dan mmCIF untuk struktur.

Dalam database SQL lokal, pisahkan tabel gen, transkrip, protein, dan struktur. Gunakan tabel pemetaan untuk hubungan banyak-ke-banyak, serta simpan asal data dan versi agar penggabungan tidak bergantung pada nama bebas.

### Menyiapkan data machine learning

Anotasi database dapat menjadi label, fitur, atau sumber pemilihan sampel. Namun, label hasil prediksi tidak setara dengan label yang didukung eksperimen, dan data yang tidak memiliki anotasi belum tentu merupakan contoh negatif.

Perhatikan pula **kebocoran data**. Protein yang sangat mirip atau struktur dari protein yang sama dapat tersebar ke data latih dan uji, sehingga kinerja model tampak terlalu baik.

Untuk evaluasi yang sesuai, pertimbangkan pemisahan berdasarkan kelompok kemiripan, keluarga protein, organisme, atau waktu rilis. Pilih strategi berdasarkan jenis generalisasi yang ingin diuji.

### Reproduksibilitas dan pengambilan data

Untuk pekerjaan berulang, gunakan API resmi atau unduhan massal, bukan pengambilan halaman web secara sembarang. Patuhi kebijakan layanan, simpan hasil lokal, dan hindari permintaan identik berulang.

Catatan analisis minimal memuat sumber, kueri, pengenal, versi atau rilis, tanggal akses, serta langkah penyaringan. Dengan demikian, perubahan hasil dapat dibedakan antara perubahan metode dan pembaruan database.

<a id="materi-6"></a>

## Ringkasan

- **NCBI** adalah ekosistem sumber data; pilih layanan sesuai objek biologis yang dibutuhkan.
- **UniProt** berfokus pada sekuens protein, fungsi, fitur, dan bukti anotasinya.
- **Ensembl** menghubungkan gen, transkrip, protein, dan koordinat dalam konteks genom.
- **PDB** menyediakan struktur makromolekul yang harus dibaca bersama informasi eksperimen dan validasi.
- Integrasi yang benar memerlukan pengenal, pemilihan isoform, kesesuaian sekuens, serta pencatatan versi.
- Keberadaan anotasi atau struktur tidak otomatis membuktikan suatu mekanisme biologis.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Anda membutuhkan pembacaan RNA-seq mentah dan informasi fungsi protein hasil analisisnya. Sumber apa yang dipilih untuk masing-masing kebutuhan, dan mengapa?
2. Jelaskan perbedaan Gene, GenBank, dan RefSeq dalam ekosistem NCBI.
3. Mengapa satu simbol gen dapat menghasilkan beberapa sekuens protein? Informasi apa yang perlu dicatat sebelum memilih salah satunya?
4. Sebuah entri PDB tidak mencakup seluruh sekuens UniProt. Sebutkan kemungkinan penyebabnya dan langkah pemeriksaan yang diperlukan.
5. Rancang skema SQL sederhana untuk menghubungkan gen, transkrip, protein, dan struktur. Jelaskan metadata versi yang perlu disimpan serta satu risiko kebocoran data jika digunakan untuk machine learning.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **NCBI Learn dan dokumentasi NCBI:** pengenalan Gene, GenBank, RefSeq, BLAST, SRA, dan penggunaan E-utilities.
- **UniProt Help dan dokumentasi UniProt:** struktur rekaman, bukti anotasi, isoform, pemetaan pengenal, serta REST API.
- **Ensembl Training dan dokumentasi Ensembl:** penggunaan genome browser, anotasi transkrip, BioMart, REST API, dan arsip rilis.
- **RCSB PDB-101:** materi pengantar struktur makromolekul dan pembacaan struktur.
- **Dokumentasi wwPDB:** PDBx/mmCIF, pengarsipan struktur, dan laporan validasi.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/08-Biological-Databases/main.py`

<details><summary>Contoh output</summary>

```text
AA (15 nt, termasuk stop)
  Protein: DEMO_UNIPROT_B -> MAGF (4 aa)
  Pemeriksaan lokal: translasi cocok dengan sekuens protein.
  Struktur: tidak ada tautan pada dataset contoh.
  Ini tidak membuktikan bahwa struktur tidak ada di dunia nyata.

Pemetaan ini diberikan eksplisit, bukan ditebak dari nama identifier.
Pada data nyata, periksa isoform, versi, spesies, dan pemetaan residu.
Penomoran PDB dapat memiliki celah atau kode insersi.
Kecocokan translasi menguji konsistensi, bukan kebenaran fungsi.

====================================================================
3. Membaca kualitas anotasi dan bukti
====================================================================

DEMO_UNIPROT_A | Swiss-Prot: reviewed
  Fungsi: Pengikatan ligan hipotetis
  Bukti: Kurasi manual atas uji pengikatan simulasi

DEMO_UNIPROT_B | TrEMBL: unreviewed
  Fungsi: Pengikatan ligan yang diprediksi
  Bukti: Inferensi komputasional simulasi; belum diuji langsung

Reviewed berarti telah dikurasi manual, bukan jaminan tanpa kesalahan.
Unreviewed tidak otomatis salah; bukti setiap anotasi tetap diperiksa.
Struktur parsial tidak membuktikan fungsi seluruh protein.
Resolusi saja juga tidak cukup untuk menilai kualitas struktur.

====================================================================
4. Memilih format data
====================================================================
- Membandingkan sekuens protein
  Sumber: UniProt / RefSeq; format: FASTA
- Menelaah fitur dan anotasi nukleotida
  Sumber: GenBank / RefSeq; format: GenBank
- Menganalisis model gen pada genom
  Sumber: Ensembl; format: GFF3/GTF + FASTA
- Menganalisis posisi atom
  Sumber: PDB; format: PDBx/mmCIF
- Mengolah variasi genom
  Sumber: Ensembl atau sumber terkait; format: VCF
- Membaca bukti fungsi protein
  Sumber: UniProtKB; format: TSV / JSON / XML

Contoh FASTA, dicetak saja tanpa membuat berkas:
>DEMO_UNIPROT_A protein sintetis
MAKGF
FASTA tidak memuat koordinat atom atau bukti fungsi yang lengkap.
Analisis genom juga harus mencocokkan assembly dan sistem koordinat.

====================================================================
5. Catatan reproduksibilitas
====================================================================
- dataset: Demo luring database biologis
- versi_dataset: 1.0
- asal: Literal Python sintetis; bukan unduhan database
- tanggal_pengambilan: Tidak berlaku: tidak ada akses jaringan
- assembly: Tidak tersedia: contoh tidak memodelkan genom
- koordinat_struktur: Posisi protein
```

</details>
