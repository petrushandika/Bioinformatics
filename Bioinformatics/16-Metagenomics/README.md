# Metagenomik & Analisis Mikrobioma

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

> **Inti materi:** Metagenomik dan analisis mikrobioma memungkinkan kita mempelajari komposisi serta potensi fungsi komunitas mikroorganisme tanpa harus membiakkan setiap anggotanya.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Membedakan analisis gen penanda, metagenomik shotgun, dan metatranskriptomik berdasarkan pertanyaan biologisnya.
- Menyusun alur analisis komunitas mikroba dari desain penelitian hingga interpretasi taksonomi dan fungsi.
- Menjelaskan diversitas alfa, diversitas beta, serta konsekuensi sifat komposisional data mikrobioma.
- Memilih pendekatan statistik dengan mempertimbangkan kontaminasi, perancu, dan pengujian berganda.
- Menghubungkan hasil profil komunitas, perakitan genom, dan anotasi fungsi secara kritis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Mikrobiota, mikrobioma, dan metagenom

**Mikrobiota** adalah komunitas mikroorganisme pada suatu lingkungan, misalnya usus, tanah, atau air laut. **Mikrobioma** sering digunakan lebih luas untuk mencakup mikroorganisme, materi genetiknya, dan konteks lingkungannya; penggunaan istilah ini dapat berbeda antarpublikasi.

**Metagenom** adalah kumpulan materi genetik komunitas yang diperoleh langsung dari sampel lingkungan. Analisisnya membantu menjawab dua pertanyaan besar: “organisme apa yang terdeteksi?” dan “potensi fungsi apa yang dikodekan komunitas tersebut?”

Unit pengamatan harus jelas sejak awal. Sampel tinja, misalnya, merupakan representasi tertentu dari ekosistem usus, bukan pengukuran sempurna seluruh mikroorganisme di semua bagian usus.

### 2. Memilih pendekatan sekuensing

**Sekuensing amplicon gen penanda** menargetkan wilayah tertentu melalui PCR. Contohnya adalah gen 16S rRNA untuk bakteri dan arkea, serta wilayah ITS untuk jamur; cakupan aktual tetap bergantung pada primer yang digunakan.

Pendekatan ini cocok untuk survei komposisi komunitas, tetapi dipengaruhi bias primer dan jumlah salinan gen penanda. Resolusi identifikasi juga bergantung pada wilayah yang disekuensing dan basis data, sehingga identifikasi spesies tidak selalu dapat diandalkan.

**Metagenomik shotgun** menyekuensing DNA sampel secara lebih menyeluruh tanpa menargetkan satu gen penanda. Data dapat digunakan untuk profil taksonomi, identifikasi gen, rekonstruksi jalur metabolik, dan perakitan genom, tetapi kebutuhan komputasi serta gangguan DNA inang dapat lebih besar.

**Metatranskriptomik** mempelajari RNA komunitas dan lebih dekat pada aktivitas transkripsi saat pengambilan sampel. Namun, kelimpahan transkrip tetap bukan pengukuran langsung laju reaksi metabolik.

### 3. Desain penelitian dan kendali mutu

Sumber variasi teknis dapat muncul saat pengambilan sampel, penyimpanan, ekstraksi DNA, pembuatan pustaka, dan sekuensing. Karena itu, kelompok biologis sebaiknya tidak sepenuhnya berimpit dengan batch laboratorium.

Gunakan replikasi biologis dan catat metadata seperti lokasi, waktu, diet, penggunaan antibiotik, serta metode ekstraksi. Untuk pengambilan sampel berulang, identitas individu harus dipertahankan agar analisis tidak menganggap semua sampel saling independen.

Kontrol negatif membantu mendeteksi kontaminasi reagen atau proses, terutama pada sampel biomassa rendah. Komunitas standar dengan komposisi diketahui dapat membantu mengevaluasi bias dan konsistensi alur kerja.

Kendali mutu mencakup pemeriksaan kualitas basa, adaptor, panjang baca, serta kemungkinan DNA inang. Pada sampel manusia, penghilangan baca inang juga penting untuk privasi, meskipun penyaringan komputasional tidak menjamin seluruh DNA manusia telah terhapus.

### 4. Dari baca sekuensing ke profil komunitas

Pada data amplicon, proses *denoising* dapat menghasilkan **amplicon sequence variants** atau ASV. ASV merepresentasikan varian sekuens pada wilayah yang dianalisis, bukan otomatis spesies biologis; chimera juga perlu dideteksi dan disingkirkan.

Pendekatan lain mengelompokkan sekuens menjadi **operational taxonomic units** atau OTU berdasarkan ambang kemiripan tertentu. ASV dan OTU merupakan unit operasional yang tidak boleh langsung disamakan dengan jumlah spesies.

Pada shotgun, klasifikasi dapat memakai pencocokan *k-mer*, penjajaran, atau gen penanda spesifik kelompok. Hasil dipengaruhi algoritme dan kelengkapan basis data; sekuens yang tidak terklasifikasi tidak selalu berarti berkualitas buruk.

Tabel hasil biasanya memiliki fitur sebagai baris dan sampel sebagai kolom. Fitur tersebut dapat berupa ASV, takson, gen, atau jalur metabolik, dengan nilai berupa hitungan maupun estimasi kelimpahan.

### 5. Data mikrobioma bersifat komposisional

Jumlah baca biasanya dibatasi oleh kapasitas sekuensing, bukan ditetapkan oleh jumlah sel dalam sampel. Karena itu, peningkatan proporsi satu takson dapat membuat proporsi takson lain menurun meskipun jumlah absolutnya tetap.

Untuk hitungan fitur $x_{ij}$ pada sampel $j$, kelimpahan relatifnya adalah:

$$
p_{ij}=\frac{x_{ij}}{\sum_k x_{kj}}
$$

Nilai ini menggambarkan bagian dari total fitur yang diukur. Nilai tersebut tidak otomatis sama dengan proporsi sel karena ekstraksi, amplifikasi, ukuran genom, dan jumlah salinan gen dapat memengaruhi hasil.

Pendekatan berbasis rasio, termasuk transformasi *centered log-ratio* atau CLR, sering digunakan:

$$
\operatorname{clr}(x_i)=\log\left(\frac{x_i}{g(x)}\right)
$$

Di sini $g(x)$ adalah rerata geometrik fitur dalam satu sampel. CLR memerlukan nilai positif; penanganan nol harus dipilih secara hati-hati karena penambahan pseudocount dapat memengaruhi hasil, terutama untuk fitur langka.

**Miskonsepsi umum:** “Jika proporsi bakteri A turun, jumlah bakteri A pasti turun.”  
**Koreksi:** Penurunan proporsi dapat terjadi karena takson lain bertambah; penilaian kelimpahan absolut memerlukan informasi tambahan, misalnya qPCR, penghitungan sel, atau standar internal yang tervalidasi.

### 6. Diversitas alfa dan beta

**Diversitas alfa** menggambarkan keragaman dalam satu sampel. Kekayaan fitur menghitung banyaknya fitur yang terdeteksi, sedangkan indeks Shannon mempertimbangkan kekayaan dan kemerataan:

$$
H=-\sum_i p_i\ln p_i
$$

Untuk $p_i=0$, kontribusinya didefinisikan sebagai nol. Kekayaan teramati sangat sensitif terhadap kedalaman sekuensing, sehingga perbedaan jumlah baca harus diperhatikan sebelum membandingkan sampel.

**Diversitas beta** menggambarkan perbedaan antarsampel. Bray–Curtis mempertimbangkan perbedaan kelimpahan, Jaccard menekankan kehadiran–ketiadaan, sedangkan UniFrac menggabungkan informasi filogenetik.

PCoA memvisualisasikan matriks jarak, sedangkan PCA bekerja pada matriks fitur dengan geometri Euclidean. PCA dapat digunakan setelah transformasi yang sesuai, misalnya CLR, tetapi tidak boleh dipertukarkan begitu saja dengan PCoA.

### 7. Pengujian statistik dan interpretasi asosiasi

PERMANOVA sering digunakan untuk menguji hubungan antara faktor penelitian dan variasi komposisi komunitas berdasarkan jarak. Interpretasinya perlu disertai pemeriksaan dispersi karena perbedaan penyebaran kelompok dapat memengaruhi hasil.

Skema permutasi harus mengikuti desain penelitian, termasuk pembatasan yang sesuai untuk data berpasangan atau berulang. Umur, diet, obat, lokasi, dan batch dapat menjadi perancu yang perlu dipertimbangkan.

Analisis kelimpahan diferensial mencari fitur yang berasosiasi dengan kondisi setelah mempertimbangkan karakteristik data. Metode seperti ANCOM-BC atau ALDEx2 menggunakan pendekatan berbeda; pemilihannya harus sesuai asumsi, desain, dan tujuan analisis.

Koreksi pengujian berganda, misalnya pengendalian *false discovery rate*, tetap diperlukan. Signifikansi statistik tidak otomatis menunjukkan efek besar, kegunaan klinis, atau hubungan sebab-akibat.

### 8. Fungsi komunitas dan genom hasil metagenom

Pada shotgun, baca dapat dianalisis langsung atau dirakit menjadi contig. Gen yang diprediksi kemudian dianotasi untuk membentuk profil keluarga gen dan jalur metabolik.

Contig juga dapat dikelompokkan melalui *binning* menjadi **metagenome-assembled genomes** atau MAG. Pengelompokan biasanya memanfaatkan komposisi sekuens, kedalaman cakupan, dan pola cakupan antarsampel.

MAG perlu dievaluasi kelengkapan, kontaminasi, dan kemungkinan salah perakitan. Satu MAG bukan jaminan genom lengkap dari satu strain, terutama pada komunitas dengan organisme yang berkerabat dekat.

Prediksi fungsi dari 16S merupakan inferensi berdasarkan kerabat referensi, bukan pengukuran langsung gen sampel. Bahkan pada shotgun, keberadaan gen menunjukkan **potensi fungsi**, bukan bukti bahwa fungsi tersebut sedang aktif.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan pendekatan

| Aspek | Amplicon gen penanda | Shotgun metagenomik | Metatranskriptomik |
|---|---|---|---|
| Materi utama | Wilayah DNA target | DNA komunitas | RNA komunitas |
| Pertanyaan utama | Komposisi kelompok target | Komposisi dan potensi fungsi | Pola transkripsi komunitas |
| Hasil umum | Tabel ASV atau OTU | Profil takson, gen, contig, MAG | Profil transkrip dan fungsi |
| Batas penting | Bias primer dan resolusi penanda | Kompleksitas data dan ketergantungan referensi | RNA labil dan pemrosesan lebih menantang |
| Interpretasi fungsi | Tidak langsung | Potensi yang dikodekan DNA | Aktivitas transkripsi, bukan fluks metabolik |

### Alur analisis utama

```mermaid
flowchart TD
    A[Desain dan metadata] --> B[Sampling dan kontrol]
    B --> C[Ekstraksi dan sekuensing]
    C --> D[Kendali mutu]
    D --> E{Jenis data}
    E --> F[Amplicon]
    E --> G[Shotgun]
    F --> H[Denoising dan chimera]
    H --> I[Tabel ASV dan taksonomi]
    G --> J[Profil baca]
    G --> K[Assembly dan binning]
    J --> L[Profil takson dan fungsi]
    K --> M[Contig dan MAG]
    I --> N[Analisis statistik]
    L --> N
    M --> N
    N --> O[Interpretasi dan validasi]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dari perencanaan hingga validasi. Simpul persegi menunjukkan kegiatan atau hasil, sedangkan simpul belah ketupat memisahkan jalur berdasarkan jenis data; jalur shotgun dapat dijalankan secara paralel. Diagram menyederhanakan proses karena analisis nyata sering membutuhkan pemeriksaan ulang dan tidak selalu mencakup perakitan.

<a id="materi-4"></a>

## Contoh Konkret

### Pertanyaan dan input

Sebuah studi hipotetis ingin menilai apakah komposisi mikrobiota tinja berbeda antara kelompok pembanding dan kelompok dengan konsumsi serat lebih tinggi. Berikut data sintetis empat sampel shotgun pada tingkat genus; angka adalah baca yang terklasifikasi, bukan jumlah sel.

| Genus | Pembanding 1 | Pembanding 2 | Serat 1 | Serat 2 |
|---|---:|---:|---:|---:|
| Bacteroides | 600 | 550 | 300 | 350 |
| Prevotella | 200 | 250 | 500 | 450 |
| Faecalibacterium | 100 | 100 | 100 | 100 |
| Roseburia | 100 | 100 | 100 | 100 |
| **Total** | **1.000** | **1.000** | **1.000** | **1.000** |

Metadata yang diperlukan meliputi kelompok, umur, penggunaan antibiotik, waktu pengambilan, dan batch ekstraksi. Dua sampel per kelompok di sini hanya cukup untuk demonstrasi perhitungan, bukan kesimpulan populasi yang kuat.

### Langkah analisis

1. Periksa kualitas baca, kontaminasi, dan proporsi baca inang.
2. Lakukan klasifikasi taksonomi memakai prosedur serta basis data yang konsisten.
3. Bentuk tabel fitur dan periksa kedalaman sekuensing.
4. Hitung kelimpahan relatif, diversitas alfa, dan jarak antarsampel.
5. Pada studi memadai, gunakan model yang mempertimbangkan perancu dan koreksi pengujian berganda.

Kode berikut menghitung proporsi dan jarak Bray–Curtis. Penggunaan proporsi di sini bertujuan membandingkan komposisi; ini bukan rekomendasi normalisasi universal untuk semua analisis.

```python
import pandas as pd
from scipy.spatial.distance import braycurtis

counts = pd.DataFrame(
    {
        "Pembanding_1": [600, 200, 100, 100],
        "Pembanding_2": [550, 250, 100, 100],
        "Serat_1": [300, 500, 100, 100],
        "Serat_2": [350, 450, 100, 100],
    },
    index=["Bacteroides", "Prevotella",
           "Faecalibacterium", "Roseburia"],
)

relative = counts.div(counts.sum(axis=0), axis=1)
distance = braycurtis(
    relative["Pembanding_1"],
    relative["Serat_1"],
)

print(relative.round(2))
print(f"Bray-Curtis: {distance:.2f}")
```

### Hasil dan interpretasi biologis

Proporsi *Bacteroides* adalah 60% pada Pembanding 1 dan 30% pada Serat 1, sedangkan *Prevotella* masing-masing 20% dan 50%. Jarak Bray–Curtis kedua sampel adalah 0,30, yang merangkum perbedaan komposisi berdasarkan fitur pada tabel.

Pola tersebut konsisten dengan asosiasi antara kelompok diet dan komposisi komunitas, tetapi tidak membuktikan bahwa serat menyebabkan perubahan tersebut. Data ini juga tidak menunjukkan penurunan absolut *Bacteroides* atau peningkatan produksi metabolit tertentu.

Untuk menguji fungsi, penelitian dapat menambahkan profil gen metabolik dan pengukuran metabolit. Pengamatan pada tingkat genus tetap tidak boleh digeneralisasi ke semua spesies atau strain di dalamnya.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Integrasi dengan materi sebelumnya

- **RNA-seq dan ekspresi diferensial:** metatranskriptomik menggunakan gagasan serupa, tetapi mencakup banyak organisme dengan kelimpahan berbeda. Perubahan transkrip dapat mencerminkan perubahan jumlah organisme maupun regulasi gen.
- **Genome assembly:** perakitan metagenom menghadapi cakupan tidak merata, pengulangan, dan strain berkerabat dekat. Contig kemudian dapat dikelompokkan menjadi MAG.
- **Variant calling:** analisis variasi komunitas memerlukan kehati-hatian karena pemetaan silang antarspesies atau strain dapat menyerupai variasi biologis.
- **GO dan pathway enrichment:** anotasi gen membantu merangkum fungsi, tetapi hasil dipengaruhi kelengkapan referensi dan pilihan latar belakang analisis.
- **Clustering dan PCA:** pengelompokan sampel bergantung pada transformasi, jarak, dan penyaringan fitur. Pemisahan visual bukan bukti statistik dengan sendirinya.
- **Single-cell RNA-seq:** kedua bidang menghadapi data jarang dan efek batch, tetapi nol pada mikrobioma dapat mencerminkan ketidakhadiran, keterbatasan deteksi, atau proses teknis.

### Reprodusibilitas dan validasi

Simpan versi perangkat lunak, versi basis data, parameter, metadata, serta keputusan penyaringan. Perubahan basis data dapat mengubah label taksonomi meskipun baca input tetap sama.

Pada pemodelan prediktif, pisahkan data pelatihan dan pengujian sebelum melakukan seleksi fitur. Sampel dari individu yang sama harus ditangani agar tidak menimbulkan kebocoran informasi antarkelompok evaluasi.

<a id="materi-6"></a>

## Ringkasan

- Amplicon menargetkan penanda tertentu; shotgun mempelajari DNA komunitas; metatranskriptomik mempelajari transkrip.
- Kontrol, metadata, dan desain penelitian sama pentingnya dengan algoritme.
- Kelimpahan relatif bersifat komposisional dan tidak langsung menunjukkan jumlah sel.
- Diversitas alfa merangkum keragaman dalam sampel, sedangkan diversitas beta membandingkan sampel.
- Asosiasi taksonomi dan potensi fungsi perlu dibedakan dari kausalitas serta aktivitas metabolik aktual.
- Assembly, MAG, dan analisis fungsi memperluas interpretasi, tetapi memerlukan evaluasi mutu yang ketat.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Kapan Anda memilih amplicon 16S dibandingkan shotgun? Jelaskan keuntungan dan batas masing-masing untuk pertanyaan tersebut.
2. Mengapa penurunan proporsi suatu takson tidak selalu berarti penurunan jumlah absolutnya? Berikan contoh numerik sederhana.
3. Apa perbedaan kekayaan fitur, indeks Shannon, dan jarak Bray–Curtis?
4. Sebuah PCoA memisahkan dua kelompok, tetapi seluruh sampel kelompok pertama diekstraksi pada batch berbeda dari kelompok kedua. Mengapa interpretasi biologisnya bermasalah?
5. Shotgun mendeteksi gen suatu jalur metabolik. Bukti tambahan apa yang diperlukan sebelum menyimpulkan bahwa aktivitas jalur tersebut meningkat?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi QIIME 2:** alur analisis amplicon, metadata, diversitas, dan pelacakan provenance.
- **Dokumentasi mothur:** pengolahan sekuens gen penanda dan analisis ekologi komunitas.
- **NCBI Sequence Read Archive dan NCBI Taxonomy:** penyimpanan data sekuensing serta kerangka klasifikasi taksonomi.
- **Dokumentasi Kraken 2, MetaPhlAn, dan HUMAnN:** contoh pendekatan profil taksonomi dan fungsi metagenom.
- **Dokumentasi ANCOM-BC dan ALDEx2:** analisis kelimpahan diferensial dengan perhatian pada karakteristik data komposisional.
- **Brock Biology of Microorganisms:** dasar mikrobiologi dan ekologi mikroba.
- **Biological Diversity: Frontiers in Measurement and Assessment:** konsep pengukuran serta interpretasi keanekaragaman hayati.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/16-Metagenomics/main.py`

<details><summary>Contoh output</summary>

```text
komunitas.
Mikrobioma: mikroorganisme, materi genetik, dan konteks lingkungan.

Memilih pendekatan:
- Amplicon 16S/ITS: survei komposisi; bias primer/salinan gen.
- Shotgun DNA: profil taksonomi dan potensi fungsi yang dikodekan.
- Metatranskriptomik RNA: transkripsi, bukan laju metabolisme.

Demo: QC sederhana -> pencocokan referensi -> profil -> diversitas.
Referensi buatan; pencocokan eksak tidak memodelkan galat sekuensing.

Usus_1
  Baca masuk=18; gagal QC=2; lolos QC=16
  Terklasifikasi unik=15; ambigu=0; tidak terklasifikasi=1
  Proporsi berikut hanya memakai baca terklasifikasi unik:
    Takson_A:  8 baca ( 53.3%)
    Takson_B:  4 baca ( 26.7%)
    Takson_C:  2 baca ( 13.3%)
    Takson_D:  1 baca (  6.7%)
  Richness=4; Shannon=1.137; Simpson (1-D)=0.622
  Jumlah taksa efektif berdasarkan Shannon=3.12

Usus_2
  Baca masuk=18; gagal QC=0; lolos QC=18
  Terklasifikasi unik=17; ambigu=0; tidak terklasifikasi=1
  Proporsi berikut hanya memakai baca terklasifikasi unik:
    Takson_A:  3 baca ( 17.6%)
    Takson_B:  8 baca ( 47.1%)
    Takson_C:  5 baca ( 29.4%)
    Takson_D:  1 baca (  5.9%)
  Richness=4; Shannon=1.187; Simpson (1-D)=0.657
  Jumlah taksa efektif berdasarkan Shannon=3.28

Kontrol_negatif
  Baca masuk=4; gagal QC=0; lolos QC=4
  Terklasifikasi unik=3; ambigu=0; tidak terklasifikasi=1
  Proporsi berikut hanya memakai baca terklasifikasi unik:
    Takson_A:  0 baca (  0.0%)
    Takson_B:  0 baca (  0.0%)
    Takson_C:  0 baca (  0.0%)
    Takson_D:  3 baca (100.0%)
  Richness=1; Shannon=-0.000; Simpson (1-D)=0.000
  Jumlah taksa efektif berdasarkan Shannon=1.00

DIVERSITAS BETA
Bray-Curtis proporsi Usus_1 vs Usus_2 = 0.365
Rentang 0–1: 0 = profil sama; 1 = tanpa taksa bersama.
Ini jarak deskriptif, bukan bukti perbedaan kelompok signifikan.

KONTROL NEGATIF
Taksa terdeteksi pada kontrol: Takson_D
Tandai untuk investigasi; jangan otomatis hapus atau kurangi hitungan.
Periksa biomassa, prevalensi antar-kontrol, batch, dan data kuantitatif.

SIFAT KOMPOSISIONAL
Contoh terpisah dengan kelimpahan absolut hipotetis:
  Awal: {'A': 10, 'B': 10}, proporsi A=50%
  Akhir: {'A': 10, 'B': 30}, proporsi A=25%
A tetap 10, tetapi proporsinya turun karena B bertambah.
Hitungan baca sendiri bukan pengukuran kelimpahan absolut.

INTERPRETASI DAN LANGKAH LANJUT
- Gunakan replikasi biologis; dua sampel demo tidak cukup untuk inferensi.
- Seimbangkan batch; catat diet, antibiotik, waktu, dan identitas individu.
- Data berulang dari individu yang sama tidak saling
```

</details>
