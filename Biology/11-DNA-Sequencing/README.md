# Sekuensing DNA & NGS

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

</details>
<!-- LESSON-NAV:END -->

> **Inti materi:** Sekuensing DNA dan NGS memungkinkan kita membaca informasi genetik secara massal, tetapi kesimpulan biologisnya bergantung pada kualitas eksperimen, analisis komputasi, dan penilaian ketidakpastian.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan prinsip sekuensing DNA serta perbedaan Sanger, NGS pembacaan pendek, dan sekuensing pembacaan panjang.
- Menguraikan alur kerja dari sampel DNA hingga sekuens atau daftar varian.
- Menginterpretasikan *read*, skor kualitas, kedalaman cakupan, dan proporsi alel.
- Mengenali format data utama serta sumber kesalahan dalam analisis sekuensing.
- Menghubungkan hasil komputasi dengan interpretasi biologis yang didukung bukti.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa yang sebenarnya dibaca oleh sekuensing?

Sekuensing DNA menentukan urutan basa A, C, G, dan T dalam molekul DNA. Mesin tidak langsung menghasilkan “gen” atau “diagnosis”, melainkan sinyal fisik yang diterjemahkan menjadi urutan basa melalui proses *base calling*.

Hasil pembacaan satu fragmen disebut *read*. Sebuah dataset dapat berisi banyak read yang berasal dari posisi berbeda, dengan sebagian wilayah DNA terwakili berkali-kali dan wilayah lainnya kurang terwakili.

Read biasanya ditulis dalam arah $5'$ ke $3'$. Karena DNA beruntai ganda, read dapat berasal dari salah satu orientasi; perangkat lunak harus memperhitungkan pasangan komplemen dan *reverse complement* ketika mencari kecocokan.

### 2. Sanger, NGS, dan pembacaan panjang

**Sekuensing Sanger** menggunakan penghentian pemanjangan DNA oleh dideoksinukleotida. Fragmen dengan panjang berbeda dipisahkan, lalu sinyal fluoresens digunakan untuk menentukan urutan basa.

Sanger sesuai untuk membaca target tertentu, seperti produk PCR atau konstruksi plasmid. Namun, pendekatan ini kurang efisien untuk memproses sangat banyak fragmen sekaligus dibandingkan teknologi sekuensing paralel.

**Next-generation sequencing**, atau NGS, umumnya merujuk pada sekuensing banyak molekul secara paralel. Pada teknologi *sequencing by synthesis* seperti Illumina, penambahan nukleotida dipantau melalui siklus pembacaan sinyal.

**Sekuensing pembacaan panjang**, seperti PacBio dan Oxford Nanopore, dapat membaca molekul yang lebih panjang daripada platform pembacaan pendek. PacBio memantau sintesis DNA, sedangkan nanopore mendeteksi perubahan arus listrik ketika molekul melewati pori.

Istilah “NGS” tidak selalu digunakan secara seragam: beberapa sumber membedakan teknologi pembacaan panjang sebagai generasi ketiga. Karena itu, menyebut platform, jenis read, dan karakteristik datanya lebih informatif daripada hanya menyebut “NGS”.

### 3. Dari sampel menjadi pustaka sekuensing

Tahap awal mencakup ekstraksi DNA serta pemeriksaan jumlah, kemurnian, dan integritasnya. DNA yang terdegradasi, kontaminan, atau campuran organisme dapat memengaruhi hasil sejak sebelum mesin dijalankan.

DNA kemudian disiapkan menjadi **pustaka sekuensing** (*sequencing library*). Bergantung pada protokol, tahap ini dapat mencakup fragmentasi, perbaikan ujung, penambahan adaptor, pemilihan ukuran, dan amplifikasi.

Adaptor menyediakan bagian yang dikenali oleh sistem sekuensing. **Indeks sampel** memungkinkan beberapa sampel digabungkan dalam satu proses, lalu dipisahkan secara komputasi melalui *demultiplexing*.

Sebagian protokol memakai PCR, sementara yang lain tidak. PCR dapat menimbulkan bias representasi dan duplikasi, sehingga banyak read belum tentu berarti banyak molekul DNA asli yang independen.

### 4. Single-end dan paired-end

Pada **single-end sequencing**, satu ujung fragmen dibaca. Pada **paired-end sequencing**, kedua ujung fragmen yang sama dibaca dan menghasilkan dua read yang berpasangan, sering disebut R1 dan R2.

Informasi pasangan membantu pemetaan, terutama di wilayah yang sulit dipetakan dengan satu read saja. Jarak dan orientasi pasangan juga berguna untuk mendeteksi perubahan struktur genom.

Panjang read berbeda dari panjang fragmen pustaka. Dua read paired-end dapat bertumpang tindih, memiliki bagian tengah yang tidak terbaca, atau mencakup hampir seluruh fragmen, bergantung pada ukuran fragmennya.

### 5. Kualitas basa dan probabilitas kesalahan

Setiap basa biasanya disertai skor kualitas Phred, yang menyatakan estimasi probabilitas kesalahan pemanggilan basa:

$$
Q=-10\log_{10}(P_{\text{error}})
$$

Sebaliknya:

$$
P_{\text{error}}=10^{-Q/10}
$$

Sebagai contoh, Q20 menyatakan estimasi peluang kesalahan $0{,}01$, sedangkan Q30 menyatakan $0{,}001$. Skor ini bersifat logaritmik: kenaikan 10 satuan berarti estimasi probabilitas kesalahan turun sepuluh kali.

Kualitas basa berbeda dari **kualitas pemetaan**, yang menilai ketidakpastian penempatan read pada referensi. Basa berkualitas tinggi tetap dapat berada pada read yang salah dipetakan, misalnya karena wilayah genom yang berulang.

### 6. Kedalaman dan keluasan cakupan

**Kedalaman cakupan** (*depth*) adalah jumlah basa hasil pembacaan yang menutupi suatu posisi. Jika satu posisi ditutupi oleh 30 pengamatan basa, kedalamannya disebut 30×.

Perkiraan kedalaman rata-rata adalah:

$$
C=\frac{NL}{G}
$$

Di sini, $N$ adalah jumlah read, $L$ panjang rata-rata read, dan $G$ panjang wilayah yang dianalisis. Untuk paired-end, jumlah basa dari kedua ujung perlu dihitung; jika panjang read bervariasi, gunakan total panjang seluruh read sebagai pembilang.

**Keluasan cakupan** (*breadth*) adalah proporsi wilayah yang memenuhi ambang kedalaman tertentu. Rata-rata 30× tidak menjamin semua posisi mencapai 30× karena distribusi read tidak seragam.

Perhitungan tersebut juga belum memperhitungkan duplikasi, read di luar target, pemetaan ambigu, atau bagian pasangan yang bertumpang tindih. Untuk analisis varian, dukungan dari molekul independen sering lebih penting daripada jumlah read mentah.

### 7. Pemetaan, perakitan, dan deteksi varian

Dalam **pemetaan berbasis referensi**, read disejajarkan terhadap genom acuan. Pendekatan ini memudahkan identifikasi substitusi basa, insersi, delesi, dan jenis variasi lain melalui metode analisis yang sesuai.

Dalam **perakitan de novo**, read disusun menjadi sekuens lebih panjang tanpa menjadikan genom acuan sebagai kerangka utama. Hasil awal berupa *contig*; penyusunan lanjutan dapat menghasilkan *scaffold* dengan bantuan informasi tambahan.

Deteksi varian bukan sekadar mencari basa yang berbeda dari referensi. Algoritme juga mempertimbangkan kualitas, kedalaman, pola kesalahan, konteks sekuens, dan asumsi seperti ploidi.

Genom referensi adalah titik acuan koordinat, bukan jaminan bahwa basa referensi merupakan alel paling umum atau “normal”. Perbedaan terhadap referensi juga tidak otomatis memiliki dampak biologis.

### 8. Miskonsepsi umum: lebih banyak read pasti menyelesaikan semua masalah

**Miskonsepsi:** Jika jumlah read ditambah terus, semua hasil akan menjadi benar.

**Koreksi:** Tambahan data membantu mengurangi ketidakpastian acak, tetapi tidak otomatis menghilangkan bias sistematis. Kontaminasi, amplifikasi tidak merata, referensi yang kurang sesuai, dan pemetaan salah dapat tetap menghasilkan kesimpulan keliru meskipun kedalamannya tinggi.

Desain eksperimen, kontrol kualitas, serta kesesuaian teknologi dengan pertanyaan biologis tetap menentukan. Read pendek tambahan, misalnya, belum tentu menyelesaikan daerah berulang yang membutuhkan informasi rentang panjang.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan pendekatan sekuensing

| Aspek | Sanger | NGS pembacaan pendek | Sekuensing pembacaan panjang |
|---|---|---|---|
| Strategi umum | Membaca target secara individual | Membaca banyak fragmen secara paralel | Membaca banyak molekul dengan rentang lebih panjang |
| Kegunaan umum | Pemeriksaan target atau konstruksi DNA | Analisis varian skala besar dan banyak sampel | Perakitan genom, wilayah berulang, variasi struktural |
| Keunggulan | Praktis untuk target terbatas | Kapasitas tinggi dan alur analisis mapan | Menghubungkan wilayah yang sulit dijangkau read pendek |
| Keterbatasan | Kurang efisien untuk banyak target | Pemetaan ambigu pada wilayah tertentu | Kebutuhan sampel dan profil kesalahan bergantung platform |

Tidak ada teknologi yang terbaik untuk semua kebutuhan. Pemilihan bergantung pada tujuan, kualitas sampel, anggaran, dan jenis variasi yang ingin ditemukan.

### Alur kerja analisis

```mermaid
flowchart TD
    A[Sampel DNA] --> B[Ekstraksi dan QC]
    B --> C[Pembuatan pustaka]
    C --> D[Sekuensing]
    D --> E[Base calling]
    E --> F[Read dan kualitas]
    F --> G[QC dan praproses]
    G --> H{Strategi analisis}
    H --> I[Pemetaan ke referensi]
    H --> J[Perakitan de novo]
    I --> K[Deteksi varian]
    J --> L[Evaluasi rakitan]
    K --> M[Anotasi dan interpretasi]
    L --> M
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dari sampel fisik menuju interpretasi biologis. Simpul persegi menunjukkan tahap kerja, sedangkan simpul keputusan menunjukkan pilihan strategi analisis. Diagram menyederhanakan proses nyata: pemeriksaan kualitas berlangsung berulang, kedua strategi dapat digabungkan, dan tidak semua proyek bertujuan mendeteksi varian.

### Format berkas utama

| Format | Isi utama | Peran |
|---|---|---|
| FASTA | Identitas dan sekuens | Referensi atau hasil perakitan |
| FASTQ | Identitas, sekuens, dan kualitas basa | Penyimpanan read |
| SAM/BAM/CRAM | Alignment dan informasi terkait | Analisis pemetaan |
| VCF | Varian serta informasi genotipe dan kualitas | Pelaporan dan anotasi varian |

CRAM dapat memerlukan sekuens referensi yang sesuai untuk dekode, bergantung pada cara penyimpanannya. Nama berkas saja tidak cukup: versi referensi dan metadata analisis harus dicatat.

<a id="materi-4"></a>

## Contoh Konkret

### Input: dataset simulasi panel DNA manusia

Misalkan kita menganalisis wilayah target sepanjang 100.000 basa dari sampel manusia diploid. Dataset simulasi berisi 10.000 pasangan read, masing-masing terdiri atas dua read sepanjang 150 basa.

Total basa mentahnya adalah:

$$
10.000\times2\times150=3.000.000
$$

Dengan asumsi seluruh basa berasal dari wilayah target, kedalaman nominalnya:

$$
C=\frac{3.000.000}{100.000}=30\times
$$

Ini merupakan perkiraan awal, bukan kedalaman aktual setiap posisi.

### Langkah 1: membaca dan memeriksa FASTQ

Satu record FASTQ ilustratif dapat berbentuk:

```text
@read_demo
ACGTTGCA
+
IIIIIIII
```

Baris kedua berisi delapan basa, sedangkan baris keempat berisi delapan karakter kualitas. Dalam pengodean Phred+33, karakter `I` merepresentasikan Q40; contoh pendek ini hanya menjelaskan struktur berkas, bukan panjang read dataset tadi.

Pemeriksaan awal mencakup kualitas per posisi, adaptor tersisa, distribusi panjang, dan indikasi kontaminasi. Pemotongan read dilakukan jika diperlukan, karena pemotongan berlebihan dapat mengurangi informasi untuk pemetaan.

### Langkah 2: pemetaan dan evaluasi

Read dipetakan ke versi genom referensi yang telah ditentukan. Setelah itu, diperiksa proporsi pemetaan, distribusi kedalaman, pasangan read, dan duplikasi sesuai jenis pustakanya.

Misalkan suatu posisi memiliki 30 pengamatan yang lolos pemeriksaan: 18 mendukung A dan 12 mendukung G. Untuk contoh ini, diasumsikan dukungan tersebut berasal dari molekul independen, bukan pembacaan berulang molekul yang sama.

### Langkah 3: hasil kandidat varian

Jika basa referensinya A, proporsi alel alternatif G adalah:

$$
\text{VAF}=\frac{12}{18+12}=0{,}40
$$

Hasilnya adalah kandidat substitusi A menjadi G dengan *variant allele fraction* 40%. Pelaporan sebenarnya memerlukan kromosom, posisi, versi referensi, kualitas panggilan, serta informasi penyaringan.

### Interpretasi biologis

Pada sampel diploid tanpa perubahan jumlah salinan atau campuran sel yang relevan, proporsi tersebut dapat konsisten dengan kandidat heterozigot. Proporsi tidak harus tepat 50% karena ada variasi pengambilan sampel dan kemungkinan bias teknis.

Namun, VAF 40% saja belum membuktikan genotipe ataupun dampak fungsional. Kita masih perlu memeriksa kualitas pemetaan, dukungan kedua orientasi, konteks wilayah berulang, dan anotasi; bila hasil dipakai untuk keputusan penting, diperlukan prosedur validasi yang sesuai.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Statistika dan probabilitas

Jumlah read pendukung alel dapat dimodelkan secara sederhana menggunakan distribusi binomial:

$$
X\sim\operatorname{Binomial}(n,p)
$$

Untuk heterozigot ideal tanpa bias, $p$ mendekati $0{,}5$. Akan tetapi, duplikasi dan bias alel dapat melanggar asumsi independensi maupun peluang yang sama, sehingga model sederhana perlu digunakan secara hati-hati.

Statistika deskriptif membantu merangkum kedalaman, panjang read, dan kualitas. Median, kuartil, serta distribusi sering lebih informatif daripada rata-rata saja karena dapat memperlihatkan wilayah yang kurang terwakili.

### Pemrograman dan penanganan kesalahan

List comprehension dapat membantu menghitung panjang sekuens, sedangkan fungsi lambda dapat dipakai untuk mengurutkan varian berdasarkan atribut tertentu. Untuk dataset besar, pemrosesan bertahap lebih sesuai daripada memuat seluruh FASTQ ke memori.

Penanganan kesalahan perlu mencakup record FASTQ tidak lengkap, jumlah karakter kualitas yang tidak cocok, berkas hilang, dan ketidaksesuaian referensi. Kesalahan tidak boleh sekadar diabaikan; program perlu memberikan pesan yang membantu pelacakan masalah.

### Matriks dan alur komputasi

Data kedalaman dapat disusun menjadi matriks dengan baris sebagai sampel dan kolom sebagai wilayah genom. Representasi ini mendukung perbandingan cakupan dan pencarian sampel dengan pola tidak biasa.

Perangkat yang umum dijumpai antara lain FastQC untuk pemeriksaan kualitas, Cutadapt untuk pemotongan adaptor, BWA atau minimap2 untuk pemetaan sesuai jenis data, SAMtools untuk pengolahan alignment, dan GATK untuk berbagai analisis varian. Pemilihan alat, versi, parameter, serta referensi harus dicatat agar analisis dapat direproduksi.

<a id="materi-6"></a>

## Ringkasan

- Sekuensing menghasilkan read dan estimasi kualitas, bukan interpretasi biologis secara langsung.
- Teknologi berbeda memiliki kekuatan dan keterbatasan yang harus disesuaikan dengan tujuan penelitian.
- Kedalaman rata-rata tidak menjamin cakupan merata atau dukungan molekul independen.
- Kualitas basa, kualitas pemetaan, bias pustaka, dan kontaminasi perlu dinilai bersama.
- Kandidat varian membutuhkan pemeriksaan teknis dan anotasi sebelum diberi makna biologis.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan read, fragmen pustaka, dan pasangan read. Mengapa panjang read tidak selalu sama dengan panjang fragmen?
2. Berapa probabilitas kesalahan yang dinyatakan oleh Q20 dan Q30? Mengapa skor kualitas disebut berskala logaritmik?
3. Sebuah dataset berisi 20.000 pasangan read, masing-masing dua read sepanjang 100 basa, untuk target 200.000 basa. Hitung kedalaman nominalnya dan sebutkan tiga alasan kedalaman aktual dapat berbeda.
4. Pada posisi referensi C, sebanyak 21 pengamatan mendukung C dan 9 mendukung T. Hitung VAF, lalu jelaskan mengapa angka tersebut belum cukup untuk menetapkan genotipe atau dampak biologis.
5. Anda perlu menganalisis wilayah genom yang mengandung pengulangan panjang. Bandingkan manfaat menambah jumlah read pendek dengan menggunakan read panjang, serta jelaskan informasi tambahan yang diperlukan untuk memilih pendekatan.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **NCBI:** materi tentang sekuensing, Sequence Read Archive, dan pengelolaan data genom.
- **Dokumentasi Illumina, PacBio, dan Oxford Nanopore:** prinsip teknologi, persiapan pustaka, dan karakteristik data masing-masing platform.
- **Dokumentasi SAMtools dan spesifikasi SAM/BAM, CRAM, serta VCF:** struktur berkas dan pengolahan data sekuensing.
- **Dokumentasi GATK:** konsep serta praktik analisis varian, dengan memperhatikan jenis sampel dan asumsi alurnya.
- **Ensembl:** penggunaan genom referensi dan anotasi untuk menafsirkan lokasi serta konsekuensi kandidat varian.
- **Brown, *Genomes*:** dasar organisasi genom dan pendekatan analisis genom.
