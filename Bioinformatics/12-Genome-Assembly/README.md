# Genome Assembly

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

> **Inti materi:** Genome assembly menyusun potongan hasil sekuensing menjadi representasi genom yang memungkinkan kita mempelajari gen, variasi struktural, dan organisasi materi genetik.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan perbedaan *read*, contig, scaffold, dan genom tingkat kromosom.
- Menguraikan prinsip perakitan berbasis overlap dan graf de Bruijn.
- Mengidentifikasi pengaruh coverage, galat sekuensing, repetisi, dan heterozigositas terhadap hasil assembly.
- Mengevaluasi assembly menggunakan ukuran kontinuitas, kelengkapan, dan ketepatan.
- Merancang alur kerja assembly sederhana sesuai karakteristik data dan tujuan biologis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa yang dimaksud dengan genome assembly?

**Genome assembly** adalah proses merekonstruksi sekuens genom dari fragmen hasil sekuensing yang disebut *reads*. Rekonstruksi diperlukan karena teknologi sekuensing umumnya tidak membaca seluruh kromosom dalam satu pengukuran.

Pada **de novo assembly**, susunan genom ditentukan terutama dari hubungan antarbaca tanpa menggunakan genom referensi sebagai kerangka utama. Sebaliknya, pendekatan berbantuan referensi menggunakan genom yang sudah tersedia untuk membantu penempatan atau penyusunan sekuens.

Pemetaan reads ke referensi bukanlah hal yang sama dengan de novo assembly. Pemetaan menanyakan “di mana read ini cocok pada referensi?”, sedangkan assembly menanyakan “susunan sekuens apa yang paling konsisten dengan reads ini?”.

### 2. Tingkatan hasil: dari reads hingga kromosom

**Contig** adalah sekuens kontinu yang dibentuk dari bukti keterhubungan reads, tanpa celah yang sengaja disisipkan. **Scaffold** menghubungkan beberapa contig dengan urutan dan orientasi tertentu, tetapi dapat menyisakan celah yang biasanya direpresentasikan dengan karakter `N`.

Assembly tingkat kromosom menempatkan sebagian besar sekuens ke unit yang mewakili kromosom. Namun, istilah tersebut tidak otomatis berarti semua celah tertutup atau seluruh daerah repetitif terselesaikan.

Genom biologis juga tidak selalu dapat diwakili oleh satu urutan sederhana. Pada organisme diploid, dua salinan kromosom dapat memiliki variasi; assembly dapat menggabungkan keduanya menjadi representasi mosaik atau memisahkannya sebagai haplotipe.

### 3. Jenis data sekuensing dan konsekuensinya

**Short reads** memiliki panjang relatif pendek dan, pada platform yang umum digunakan, akurasi per basa tinggi. Data ini berguna untuk banyak kebutuhan, tetapi sering tidak dapat menjembatani repetisi yang lebih panjang daripada informasi penghubung yang tersedia.

**Long reads** dapat melintasi repetisi dan menghubungkan daerah unik di kedua sisinya. Profil galat dan akurasinya bergantung pada teknologi serta pemrosesan; long reads modern tidak boleh dianggap selalu berakurasi rendah.

Pada data **paired-end**, kedua ujung suatu fragmen DNA dibaca. Informasi pasangan dan distribusi panjang fragmen membantu menghubungkan sekuens, tetapi tidak menghilangkan seluruh ambiguitas repetisi.

Pemilihan data harus mengikuti pertanyaan biologis. Perakitan genom bakteri kecil, genom tumbuhan poliploid, dan komunitas mikroba memerlukan strategi yang berbeda.

### 4. Coverage: banyaknya dukungan data

Coverage rata-rata berbasis basa dapat diperkirakan dengan:

$$
C = \frac{\sum_{i=1}^{N} L_i}{G}
$$

Di sini, $L_i$ adalah panjang read ke-$i$, $N$ jumlah reads, dan $G$ ukuran genom yang diperkirakan. Jika semua reads memiliki panjang sama, persamaan menjadi $C = NL/G$.

Sebagai ilustrasi, satu juta reads sepanjang 150 basa untuk genom berukuran lima juta basa memberikan coverage teoritis $30\times$. Pada data paired-end, kedua ujung dihitung sebagai reads terpisah jika menggunakan definisi ini.

Coverage rata-rata bukan jaminan bahwa setiap posisi memiliki dukungan sama. Bias GC, duplikasi, kontaminasi, dan variasi jumlah salinan dapat menghasilkan daerah dengan kedalaman sangat rendah atau sangat tinggi.

Bedakan pula **depth of coverage**, yaitu kedalaman pembacaan, dari **breadth of coverage**, yaitu proporsi wilayah target yang tercakup. Keduanya membantu menilai kecukupan data, tetapi menjawab pertanyaan berbeda.

### 5. Dua pendekatan utama penyusunan genom

#### Pendekatan berbasis overlap

Pendekatan *overlap–layout–consensus* mencari bagian tumpang tindih antarbaca, menentukan susunannya, lalu menghasilkan sekuens konsensus. Dalam representasi graf sederhana, reads menjadi simpul dan overlap menjadi hubungan antarsimpul.

Pendekatan ini cocok untuk memahami bagaimana reads panjang dapat menjembatani wilayah kompleks. Banyak assembler long-read modern memakai variasi graf overlap atau *string graph*, bukan implementasi OLC sederhana secara harfiah.

#### Pendekatan graf de Bruijn

Graf de Bruijn memecah reads menjadi potongan sepanjang $k$, yang disebut **k-mer**. Salah satu representasinya menggunakan $(k-1)$-mer sebagai simpul dan k-mer sebagai sisi yang menghubungkan prefiks dengan sufiksnya.

Sebagai contoh, k-mer `ATG` menghubungkan simpul `AT` dan `TG`. Reads yang berbagi k-mer berkontribusi pada struktur graf yang sama, sehingga pola keterhubungan lokal dapat diringkas.

Nilai $k$ kecil meningkatkan peluang hubungan antarsekuens, tetapi lebih mudah menyatukan repetisi. Nilai $k$ besar dapat membantu membedakan sekuens, tetapi memerlukan dukungan data yang memadai dan dibatasi panjang reads.

Assembler nyata juga membersihkan graf, menilai dukungan coverage, dan menangani percabangan. Karena itu, assembly bukan sekadar menelusuri seluruh k-mer secara mekanis.

### 6. Mengapa assembly sulit?

**Repetisi** menyebabkan satu pola sekuens cocok pada beberapa lokasi genom. Tanpa reads atau informasi jarak yang menjembatani repetisi tersebut, assembler mungkin tidak dapat menentukan susunan yang benar.

**Galat sekuensing** dapat menciptakan k-mer palsu dan cabang pendek pada graf. Sebaliknya, variasi biologis nyata juga dapat menghasilkan percabangan, sehingga pembersihan agresif berisiko menghapus informasi penting.

**Heterozigositas** dapat membentuk jalur alternatif yang mewakili dua alel. Pada genom poliploid atau metagenom, masalah bertambah karena terdapat lebih banyak salinan homolog atau organisme dengan tingkat kelimpahan berbeda.

Kontaminasi juga dapat ikut terakit menjadi contig. Namun, komposisi basa atau coverage yang tidak biasa hanya merupakan petunjuk awal, bukan bukti tunggal bahwa sekuens harus dibuang.

### 7. Konsensus, polishing, dan phasing

Setelah struktur assembly terbentuk, **polishing** memperbaiki kesalahan basa dan indel menggunakan bukti reads. Polishing tidak otomatis memperbaiki kesalahan struktural besar, seperti penyambungan dua wilayah yang seharusnya terpisah.

**Phasing** bertujuan mengelompokkan varian menurut haplotipe asalnya. Pada organisme diploid, assembly terfase berusaha mempertahankan perbedaan kedua salinan kromosom, bukan meratakannya menjadi satu konsensus.

Data Hi-C, informasi parental, atau teknologi pemetaan jarak jauh dapat membantu penempatan dan pemisahan sekuens. Masing-masing tetap memiliki bias dan memerlukan pemeriksaan kualitas.

### 8. Evaluasi: kontinuitas bukan segalanya

**N50** adalah panjang contig pada titik ketika akumulasi panjang contig, setelah diurutkan dari terbesar, mencapai setidaknya 50% panjang total assembly. **L50** adalah jumlah contig yang diperlukan untuk mencapai titik tersebut.

Untuk panjang contig ilustratif 8, 5, 4, dan 3 Mb, total assembly adalah 20 Mb. Dua contig pertama mencapai 13 Mb, sehingga N50 adalah 5 Mb dan L50 adalah 2.

Metrik **NG50** memakai ukuran genom target sebagai penyebut, bukan panjang total assembly. Jika ukuran genom target tidak diketahui dengan baik, interpretasinya juga terbatas.

Evaluasi perlu mencakup kesalahan basa, kesalahan struktural, kelengkapan gen, representasi k-mer, dan kontaminasi. BUSCO menilai keberadaan ortolog konservatif, sedangkan pendekatan berbasis k-mer dapat menilai kelengkapan serta konsistensi assembly terhadap reads yang sesuai.

**Miskonsepsi umum:** “Assembly dengan N50 tertinggi pasti paling benar.”

**Koreksi:** Salah sambung dapat menghasilkan contig panjang dan meningkatkan N50. Assembly yang baik harus kontinu sekaligus akurat, lengkap, dan sesuai dengan karakter biologis sampel.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan komponen utama

| Komponen | Makna | Batas interpretasi |
|---|---|---|
| Read | Fragmen hasil sekuensing | Dapat mengandung galat |
| Contig | Sekuens kontinu hasil perakitan | Dapat mengandung salah sambung |
| Scaffold | Susunan contig dengan informasi hubungan | Dapat memiliki celah |
| Coverage | Dukungan jumlah basa terhadap ukuran genom | Rata-rata menyembunyikan ketidakmerataan |
| N50 | Ringkasan kontinuitas assembly | Tidak mengukur ketepatan |
| Kelengkapan gen | Representasi gen yang diharapkan | Tidak menjamin wilayah non-gen lengkap |
| Polishing | Perbaikan konsensus sekuens | Bukan pengganti validasi struktur |

### Alur kerja assembly

```mermaid
flowchart TD
    A[Tujuan dan sampel] --> B[Ekstraksi DNA]
    B --> C[Sekuensing]
    C --> D[QC reads]
    D --> E[Pilih strategi assembly]
    E --> F[Bangun contig]
    F --> G[Polishing]
    G --> H[Scaffolding bila tersedia]
    H --> I[Evaluasi terpadu]
    I --> J{Memadai?}
    J -->|Ya| K[Anotasi dan analisis]
    J -->|Tidak| L[Tinjau data dan parameter]
    L --> D
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah; simpul persegi menunjukkan kegiatan, sedangkan simpul keputusan menunjukkan evaluasi kelayakan hasil. Cabang “Tidak” mengembalikan analisis ke peninjauan data, bukan otomatis mengulang sekuensing. Diagram menyederhanakan praktik nyata: polishing dan scaffolding dapat dilakukan berulang atau dalam urutan berbeda sesuai perangkat lunak.

<a id="materi-4"></a>

## Contoh Konkret

### Input: dua reads sederhana

Misalkan tersedia dua reads buatan, `ATGCA` dan `GCACT`, dari satu daerah genom. Untuk latihan ini, kita mengasumsikan reads bebas galat, berasal dari orientasi yang sama, dan tidak menghadapi repetisi lain.

Tujuannya adalah menyusun sekuens kontinu yang menjelaskan keduanya. Contoh ini sengaja kecil agar hubungan antara overlap dan k-mer mudah diperiksa.

### Langkah 1: identifikasi overlap

Akhir read pertama dan awal read kedua berbagi sekuens `GCA`. Jika overlap tersebut benar, kedua reads mendukung sekuens gabungan `ATGCACT`.

Overlap tidak boleh langsung dianggap unik pada genom nyata. Sekuens yang sama dapat muncul di banyak lokasi, sehingga diperlukan konteks tambahan.

### Langkah 2: bentuk k-mer

Dengan $k=3$, read pertama menghasilkan `ATG`, `TGC`, dan `GCA`. Read kedua menghasilkan `GCA`, `CAC`, dan `ACT`; k-mer `GCA` memiliki dua kemunculan dalam data.

Kode berikut menghitung k-mer dan menampilkan sisi graf de Bruijn. Kode ini merupakan demonstrasi konsep, bukan assembler lengkap.

```python
from collections import Counter

reads = ["ATGCA", "GCACT"]
k = 3

counts = Counter(
    read[i:i + k]
    for read in reads
    for i in range(len(read) - k + 1)
)

for kmer, count in sorted(counts.items()):
    print(
        f"prefiks={kmer[:-1]}, "
        f"sufiks={kmer[1:]}, jumlah={count}"
    )
```

### Langkah 3: periksa jalur graf

```mermaid
flowchart TD
    A[AT] -->|ATG| B[TG]
    B -->|TGC| C[GC]
    C -->|GCA; dukungan 2| D[CA]
    D -->|CAC| E[AC]
    E -->|ACT| F[CT]
```

**Cara membaca diagram:** Ikuti alur dari simpul `AT` menuju `CT`; simpul menyatakan 2-mer dan label sisi menyatakan 3-mer. Sekuens diperoleh dengan menuliskan simpul awal lalu menambahkan basa terakhir dari setiap sisi yang dilalui. Diagram menggabungkan k-mer identik sebagai satu sisi dengan hitungan dukungan dan mengabaikan galat, orientasi balik-komplemen, serta percabangan.

### Hasil dan interpretasi biologis

Hasil latihan adalah satu contig, `ATGCACT`, sepanjang tujuh basa. Dukungan dua kali untuk `GCA` berasal dari overlap kedua reads, bukan bukti bahwa genom memiliki dua salinan daerah tersebut.

Secara biologis, contoh ini hanya menunjukkan rekonstruksi segmen lokal. Kita belum dapat menyimpulkan fungsi gen, kelengkapan genom, atau ketiadaan variasi dari dua reads tersebut.

Pada proyek nyata, langkah selanjutnya adalah memetakan kembali reads, memeriksa dukungan sambungan, dan mengevaluasi assembly secara menyeluruh. Penilaian juga harus mempertimbangkan apakah data cukup untuk membedakan kemungkinan susunan alternatif.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Dari assembly menuju anotasi dan RNA-seq

Assembly menyediakan koordinat untuk prediksi gen, anotasi elemen berulang, dan analisis variasi. Assembly yang memecah satu gen menjadi beberapa contig dapat membuat anotasi tampak kehilangan atau menggandakan gen.

Dalam RNA-seq, kualitas genom referensi memengaruhi pemetaan reads dan kuantifikasi ekspresi. Gen yang hilang, terduplikasi secara artifisial, atau salah dirakit dapat mengganggu interpretasi ekspresi diferensial.

### Hubungan dengan HMM dan prediksi struktur protein

HMM digunakan dalam berbagai tugas anotasi, termasuk pengenalan keluarga protein dan pemodelan struktur gen. Assembly yang benar membantu menyediakan sekuens masukan yang utuh untuk analisis tersebut.

Kesalahan indel pada daerah pengode dapat mengubah kerangka baca dan menghasilkan protein prediksi yang keliru. Prediksi struktur seperti AlphaFold tidak menggantikan pemeriksaan validitas sekuens hasil assembly.

### Hubungan dengan statistik dan R

Statistik membantu merangkum distribusi panjang contig, coverage, dan kualitas antarsampel. R dapat digunakan untuk visualisasi serta pelaporan, tetapi keputusan kualitas sebaiknya menggabungkan beberapa indikator yang saling melengkapi.

N50 bukan p-value, dan skor kelengkapan bukan probabilitas bahwa assembly benar. Jika hasil assembly dipakai untuk menguji banyak hipotesis biologis, prinsip multiple testing dan FDR tetap diperlukan pada tahap pengujian tersebut.

<a id="materi-6"></a>

## Ringkasan

- Genome assembly merekonstruksi genom dari reads; de novo assembly berbeda dari pemetaan ke referensi.
- Repetisi, galat, heterozigositas, dan coverage tidak merata merupakan sumber utama kesulitan.
- Pendekatan overlap dan graf de Bruijn merepresentasikan hubungan sekuens dengan cara berbeda.
- Contig panjang tidak otomatis benar; evaluasi harus mencakup kontinuitas, ketepatan, kelengkapan, dan kontaminasi.
- Assembly yang baik menjadi dasar analisis gen, ekspresi, variasi, dan evolusi yang lebih dapat dipercaya.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan read, contig, dan scaffold. Mengapa scaffold tingkat kromosom masih dapat mengandung celah?
2. Sebuah proyek menghasilkan 800.000 reads dengan panjang rata-rata 150 basa untuk genom berukuran 4 juta basa. Hitung coverage teoritis dan sebutkan dua penyebab coverage aktual tidak merata.
3. Untuk contig sepanjang 12, 7, 6, dan 5 Mb, hitung N50 serta L50. Mengapa kedua ukuran tersebut belum cukup untuk menentukan kualitas assembly?
4. Uraikan pengaruh pemilihan $k$ kecil dan besar pada graf de Bruijn. Bagaimana repetisi dan galat sekuensing dapat memengaruhi struktur graf?
5. Dua assembly memiliki N50 berbeda: assembly A lebih tinggi, tetapi menunjukkan lebih banyak salah sambung dan gen hilang. Bukti tambahan apa yang perlu diperiksa sebelum memilih assembly untuk analisis biologis?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **NCBI Assembly dan NCBI Datasets:** sumber untuk memahami metadata, tingkat assembly, dan akses genom publik.
- **Dokumentasi SPAdes:** contoh strategi assembly berbasis graf de Bruijn dan penggunaan data short-read.
- **Dokumentasi Flye:** pengantar praktis assembly menggunakan long reads.
- **Dokumentasi QUAST:** penjelasan metrik evaluasi assembly dan perbandingan terhadap referensi.
- **Dokumentasi BUSCO:** interpretasi kelengkapan berdasarkan ortolog konservatif dan pemilihan kelompok garis keturunan.
- **Dokumentasi Merqury:** evaluasi assembly berbasis k-mer, termasuk kelengkapan dan estimasi kualitas konsensus.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/12-Genome-Assembly/main.py`

<details><summary>Contoh output</summary>

```text
GENOME ASSEMBLY — simulasi kecil dan deterministik
Read = fragmen hasil sekuensing; contig = sekuens tanpa celah.
Scaffold = contig yang diurutkan/diorientasikan, bisa dipisahkan N.
Tingkat kromosom tidak otomatis berarti semua celah tertutup.

Genom simulasi      : ATGCGATACCTGACTGACGTTAGC (24 bp)
Jumlah reads        : 31, masing-masing 10 bp
Coverage rata-rata  : 12.92x
Coverage = jumlah seluruh basa read / ukuran genom.
Contoh read bersih  : CGATACCTGA
Read dengan galat   : CGATCCCTGA

Penyaringan k-mer   : k=5, dukungan minimal=2
K-mer unik          : 24
K-mer dipertahankan : 19
Reads lolos         : 30/31
Dukungan rendah bisa berarti galat, tetapi juga variasi biologis asli.

=== Overlap greedy pada reads lolos ===
Contig 01 | 24 bp | ATGCGATACCTGACTGACGTTAGC
Jumlah contig       : 1
Total panjang       : 24 bp
N50                 : 24 bp
K-mer referensi ada : 100.0% (kelengkapan lokal)
Contig cocok eksak  : 1/1
Kecocokan eksak di atas hanya memeriksa orientasi forward.
Kelengkapan k-mer tidak membuktikan urutan global sudah benar.

=== Unitig graf de Bruijn setelah penyaringan ===
Contig 01 | 13 bp | ATGCGATACCTGA
Contig 02 | 10 bp | TGACGTTAGC
Contig 03 |  7 bp | TGACTGA
Contig 04 |  5 bp | CTGAC
Jumlah contig       : 4
Total panjang       : 35 bp
N50                 : 10 bp
K-mer referensi ada : 100.0% (kelengkapan lokal)
Contig cocok eksak  : 4/4
Kecocokan eksak di atas hanya memeriksa orientasi forward.
Kelengkapan k-mer tidak membuktikan urutan global sudah benar.

=== Interpretasi dan batasan ===
- Overlap greedy memilih kecocokan lokal terbaik; tidak selalu optimal.
- Graf memakai simpul (k-1)-mer dan sisi k-mer; cabang memutus unitig.
- Reads panjang dapat menjembatani repetisi; graf k kecil pada demo
  ini membuang sebagian informasi keterhubungan dalam satu read.
- Total panjang unitig bisa menghitung ulang basa pada batas lintasan;
  jangan menganggapnya sebagai estimasi langsung ukuran genom.
- N50 mengukur kontinuitas, bukan kelengkapan atau ketepatan.
- Coverage rendah memutus assembly; galat menciptakan cabang semu.
- Repetisi dan heterozigositas dapat membuat lintasan alternatif.
- Penyaringan agresif dapat menghilangkan alel atau sekuens langka.
- Scaffold tidak dibuat: tidak ada bukti pasangan atau jarak antarkontig.
- Demo mengasumsikan satu orientasi dan overlap eksak; data nyata
  memerlukan penanganan reverse complement, galat, dan haplotipe.

Alur kerja: pilih data sesuai tujuan -> QC -> koreksi/penyaringan
-> assembly -> evalua
```

</details>
