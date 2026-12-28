# Variant Calling & Anotasi Varian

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

> **Inti materi:** Variant calling dan anotasi varian mengubah data sekuensing menjadi daftar perubahan genom yang dapat diteliti untuk memahami keragaman biologis, mekanisme penyakit, dan fungsi gen.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan perbedaan antara bukti dari read, pemanggilan genotipe, anotasi fungsi, dan interpretasi biologis.
- Menguraikan alur analisis varian dari data sekuensing hingga daftar kandidat yang telah dikendalikan mutunya.
- Membaca informasi utama dalam berkas VCF, termasuk alel, genotipe, kedalaman baca, dan kualitas.
- Menilai sumber kesalahan serta memilih strategi penyaringan sesuai desain penelitian.
- Mengintegrasikan anotasi varian dengan frekuensi populasi, transkrip, dan bukti biologis secara kritis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Apa yang disebut varian?

**Varian** adalah perbedaan sekuens terhadap suatu genom referensi. Referensi merupakan koordinat pembanding, bukan genom yang selalu “normal”, paling umum, atau paling sehat.

**Single-nucleotide variant** atau SNV merupakan perubahan satu nukleotida. **Insertion–deletion** atau indel merupakan penyisipan atau penghilangan nukleotida; sedangkan **structural variant** mencakup perubahan lebih besar, seperti delesi, duplikasi, inversi, dan translokasi. Batas ukuran operasional dapat berbeda antarpipeline.

Istilah **SNP** umumnya digunakan untuk variasi satu nukleotida yang dibahas sebagai polimorfisme populasi. Namun, keberadaan suatu posisi dalam basis data variasi tidak membuktikan bahwa variannya umum maupun tidak berbahaya.

Varian **germline** berasal dari garis keturunan dan dapat diwariskan. Varian **somatik** muncul pada sebagian sel tubuh, misalnya pada tumor atau mosaikisme; membedakannya membutuhkan desain sampling dan model analisis yang sesuai.

### 2. Dari read menjadi kandidat varian

Pada alur berbasis referensi, read terlebih dahulu diperiksa kualitasnya, lalu disejajarkan ke genom referensi. Hasil alignment biasanya disimpan sebagai SAM, BAM, atau CRAM; CRAM sering membutuhkan referensi yang sesuai untuk decoding.

Caller mengevaluasi bukti pada suatu wilayah: basa yang diamati, kualitas basa, posisi pada read, orientasi read, dan kepastian alignment. Sejumlah caller melakukan **local assembly** untuk membentuk kandidat haplotipe, terutama ketika terdapat indel atau beberapa perubahan berdekatan.

Tidak semua mismatch merupakan varian biologis. Kesalahan sekuensing, kontaminasi, daerah berulang, paralog, dan alignment yang keliru dapat menghasilkan pola yang menyerupai varian.

Penanganan duplikat juga bergantung pada protokol. Pada data tertentu, read dengan koordinat sama dapat berasal dari amplifikasi PCR; pada eksperimen berbasis UMI, pengelompokan molekul sebaiknya memanfaatkan informasi UMI, bukan koordinat saja.

### 3. Model probabilistik dan pemanggilan genotipe

Untuk lokus diploid bialelik, kandidat genotipe umumnya adalah homozigot referensi, heterozigot, dan homozigot alternatif. Caller menilai seberapa sesuai data read dengan setiap kandidat.

Secara konseptual, pendekatan Bayesian dapat ditulis sebagai:

$$
P(G \mid D) =
\frac{P(D \mid G)P(G)}
{\sum_{G'}P(D \mid G')P(G')}
$$

Di sini, $G$ adalah genotipe dan $D$ adalah data pengamatan. **Likelihood** $P(D \mid G)$ mengukur kesesuaian data dengan genotipe, sedangkan **prior** $P(G)$ memuat asumsi awal yang digunakan model.

Kualitas sering dinyatakan pada skala Phred:

$$
Q = -10\log_{10}(p)
$$

Jika $p$ adalah probabilitas kesalahan, nilai $Q$ yang lebih besar menyatakan kesalahan yang diperkirakan lebih kecil. Namun, maknanya bergantung pada jenis skor dan kalibrasi model: kualitas basa, kualitas pemetaan, dan kualitas genotipe bukan ukuran yang sama.

Konsep Hidden Markov Model yang telah dipelajari relevan karena beberapa caller menggunakan model seperti **Pair-HMM** untuk menghitung kemungkinan read terhadap haplotipe kandidat. Tidak semua caller menggunakan model atau implementasi yang sama.

### 4. Membaca VCF dengan benar

**Variant Call Format** atau VCF menyimpan varian, anotasi tingkat lokus, dan informasi per sampel. Arti tag perlu diperiksa pada header karena sebagian tag bersifat khusus perangkat lunak.

Kolom `REF` berisi alel referensi, sedangkan `ALT` berisi satu atau lebih alel alternatif. Pada genotipe `GT`, angka `0` merujuk ke `REF`, angka `1` ke alel alternatif pertama, dan seterusnya.

Genotipe `0/1` berarti heterozigot tanpa informasi fase. Genotipe `0|1` menyatakan informasi fase, tetapi penafsiran hubungan fase antarlokus harus memperhatikan blok atau *phase set* yang tersedia.

Koordinat `POS` dalam VCF berbasis satu. Banyak format interval, termasuk BED, menggunakan koordinat awal berbasis nol; kekeliruan konversi dapat menyebabkan anotasi bergeser satu basa.

Untuk indel, urutan `REF` dan `ALT` biasanya menyertakan basa jangkar. Representasi berbeda dapat menggambarkan kejadian biologis yang sama, terutama pada daerah berulang.

### 5. Pengendalian mutu dan normalisasi

Pemeriksaan mutu mencakup kedalaman, kualitas pemetaan, kualitas genotipe, bias strand, dukungan alel, dan pola kesalahan menurut posisi pada read. Kedalaman tinggi tidak otomatis menjamin kebenaran jika semua read berasal dari alignment yang salah.

Untuk lokus bialelik, keseimbangan alel dapat diringkas sebagai:

$$
AB = \frac{AD_{\mathrm{ALT}}}
{AD_{\mathrm{REF}} + AD_{\mathrm{ALT}}}
$$

Pada heterozigot diploid tanpa perubahan jumlah salinan, nilai ini sering diharapkan mendekati $0{,}5$. Namun, sampling, bias pemetaan, mosaikisme, kemurnian tumor, dan perubahan jumlah salinan dapat mengubahnya.

**Normalisasi** membantu menyamakan representasi varian melalui pemangkasan alel bersama, penempatan indel secara konsisten, dan penanganan situs multialelik. Pemecahan situs multialelik harus mempertahankan konsistensi genotipe serta anotasi yang bergantung pada alel.

Ambang penyaringan tidak universal. Nilai yang sesuai untuk genom germline berkedalaman tinggi belum tentu sesuai untuk panel tumor, organisme poliploid, atau data berkedalaman rendah.

### 6. Anotasi: dari koordinat menuju konteks biologis

Anotasi menambahkan informasi tentang lokasi varian, gen, transkrip, konsekuensi sekuens, frekuensi populasi, dan bukti klinis. Perangkat yang umum digunakan mencakup Ensembl Variant Effect Predictor, SnpEff, dan ANNOVAR.

Konsekuensi bergantung pada transkrip. Varian yang sama dapat berada pada ekson pengode protein dalam satu transkrip, tetapi pada intron atau daerah tak ditranslasi dalam transkrip lain.

Contoh kategori konsekuensi meliputi *synonymous*, *missense*, *stop gained*, *frameshift*, dan perubahan pada lokasi splicing. Kategori ini menjelaskan konsekuensi sekuens yang diprediksi, bukan secara otomatis tingkat keparahan penyakit.

Anotasi harus menggunakan rakitan genom yang cocok, misalnya GRCh37 atau GRCh38 untuk manusia. Versi transkrip dan basis data juga perlu dicatat agar hasil dapat direproduksi.

### 7. Interpretasi dan miskonsepsi umum

Prioritisasi menggabungkan mutu teknis, frekuensi populasi, pola pewarisan, kesesuaian fenotipe, dan bukti fungsi. Varian langka tidak otomatis patogen, sedangkan varian umum tetap dapat berperan pada sifat kompleks atau risiko penyakit tertentu.

Prediksi dampak protein, konservasi evolusioner, dan struktur protein dapat mendukung hipotesis. Namun, pemetaan pada struktur AlphaFold bukan bukti tunggal bahwa varian merusak fungsi, terutama pada wilayah dengan keyakinan struktur rendah.

**Miskonsepsi umum:** “Varian yang mendapat label *high impact* pasti menyebabkan penyakit.”  
**Koreksi:** Label tersebut biasanya merupakan kategori konsekuensi yang diprediksi perangkat anotasi. Kesimpulan klinis memerlukan penilaian bukti tambahan dan tidak boleh ditentukan hanya dari satu label.

<a id="materi-3"></a>

## Tabel dan Diagram

### Informasi penting dalam VCF

| Elemen | Makna | Hal yang perlu diwaspadai |
|---|---|---|
| `CHROM`, `POS` | Kromosom dan posisi awal varian | Harus sesuai rakitan genom |
| `REF`, `ALT` | Alel referensi dan alternatif | `ALT` dapat memuat beberapa alel |
| `QUAL` | Kualitas tingkat situs menurut caller | Bukan kualitas genotipe setiap sampel |
| `FILTER` | Status penyaringan | `PASS` berarti lolos filter yang diterapkan, bukan pasti benar |
| `INFO` | Anotasi tingkat situs atau alel | Definisi tag terdapat pada header |
| `GT` | Genotipe sampel | Interpretasinya bergantung pada ploidi |
| `DP` | Kedalaman menurut definisi tag | Dapat berbeda antarlevel dan perangkat |
| `AD` | Kedalaman dukungan tiap alel | Tidak selalu berjumlah sama dengan `DP` |
| `GQ` | Kualitas genotipe | Tidak setara dengan `QUAL` |

### Alur analisis varian

```mermaid
flowchart TD
    A[Read sekuensing] --> B[QC dan alignment]
    B --> C[Pemeriksaan BAM atau CRAM]
    C --> D[Pemanggilan varian]
    D --> E[Normalisasi dan penyaringan]
    E --> F[Anotasi]
    F --> G[Prioritisasi biologis]
    G --> H[Validasi sesuai tujuan]
    C --> I[Evaluasi masalah teknis]
    I --> B
```

**Cara membaca diagram:** Alur utama bergerak dari atas ke bawah, dari read mentah hingga validasi kandidat. Setiap simpul mewakili kelompok pekerjaan, sedangkan cabang evaluasi menunjukkan bahwa masalah teknis dapat mengharuskan analisis ulang. Diagram menyederhanakan praktik sebenarnya: strategi germline, somatik, dan structural variant dapat memerlukan alur berbeda.

<a id="materi-4"></a>

## Contoh Konkret

### Input: satu kandidat SNV

Misalkan penelitian germline menggunakan data DNA diploid dari satu individu. Setelah alignment dan pemanggilan varian, diperoleh rekaman berikut; seluruh identitas lokus dan anotasi gen dalam contoh ini bersifat ilustratif.

```text
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	Sampel_A
chrContoh	1001	.	A	G	120	PASS	.	GT:AD:DP:GQ	0/1:18,20:38:99
```

Read mendukung alel referensi `A` sebanyak 18 dan alel alternatif `G` sebanyak 20. Nilai ini merupakan bukti pengamatan, bukan langsung bukti perubahan fungsi gen.

### Langkah analisis

1. **Periksa kesesuaian referensi.** Pastikan posisi 1001 pada referensi yang digunakan memang memiliki basa `A`.
2. **Tinjau alignment.** Periksa kualitas pemetaan, distribusi dukungan pada kedua orientasi read, dan apakah wilayahnya berulang.
3. **Baca genotipe.** `0/1` menunjukkan pemanggilan heterozigot, dengan `GQ=99` sebagai kualitas genotipe menurut model caller.
4. **Hitung keseimbangan alel.** Nilainya $20/(18+20) \approx 0{,}526$, yang konsisten dengan dugaan heterozigot diploid.
5. **Lakukan anotasi.** Misalkan transkrip ilustratif tertentu menempatkan varian pada kodon pengode protein, dengan perubahan `GAA` menjadi `GGA`.
6. **Tambahkan bukti lain.** Periksa frekuensi populasi, transkrip alternatif, hubungan gen dengan fenotipe, serta bukti fungsi.

Potongan Python berikut membaca elemen dasar satu rekaman tersebut:

```python
record = (
    "chrContoh\t1001\t.\tA\tG\t120\tPASS\t.\t"
    "GT:AD:DP:GQ\t0/1:18,20:38:99"
)

fields = record.split("\t")
sample = dict(zip(fields[8].split(":"), fields[9].split(":")))
ref_depth, alt_depth = map(int, sample["AD"].split(","))
total = ref_depth + alt_depth

allele_balance = alt_depth / total if total else None
print("Genotipe:", sample["GT"])
print("Keseimbangan alel:", allele_balance)
```

Kode ini hanya cocok untuk contoh bialelik sederhana dengan nilai lengkap. Untuk VCF nyata, gunakan parser seperti `pysam` atau `cyvcf2` agar metadata, nilai hilang, banyak sampel, dan alel kompleks ditangani dengan benar.

### Hasil dan interpretasi biologis

Perubahan kodon `GAA` menjadi `GGA` memprediksi perubahan glutamat menjadi glisin pada transkrip ilustratif tersebut. Konsekuensinya adalah **missense**, bukan frameshift, karena tidak terjadi penyisipan atau penghilangan basa.

Bukti teknis mendukung kandidat heterozigot, tetapi hasil ini belum membuktikan dampak terhadap fungsi protein atau penyakit. Prioritisasi selanjutnya memerlukan konteks residu, ekspresi gen, fenotipe, pewarisan, dan kemungkinan validasi yang sesuai tujuan penelitian.

Jika sumber frekuensi tidak melaporkan varian tersebut, tuliskan bahwa varian “tidak ditemukan dalam sumber yang diperiksa”. Jangan menyamakannya dengan frekuensi populasi nol atau menyimpulkan bahwa varian pasti baru.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Statistik dan multiple testing

Variant calling menggunakan ketidakpastian probabilistik, sedangkan studi asosiasi menguji hubungan varian dengan fenotipe. Keduanya saling berkaitan, tetapi skor kualitas pemanggilan bukan nilai-$p$ asosiasi.

Koreksi false discovery rate relevan ketika banyak hipotesis biologis diuji, misalnya dalam studi asosiasi atau pengujian fungsi berskala besar. Penyaringan VCF tidak boleh disamakan begitu saja dengan prosedur pengendalian FDR.

### Genome assembly dan model sekuens

Kualitas referensi memengaruhi kemampuan mendeteksi varian, terutama pada daerah berulang dan struktur genom kompleks. Variasi yang tidak terwakili dengan baik dalam referensi dapat menyebabkan bias alignment dan kehilangan alel.

Konsep assembly juga muncul dalam caller yang merakit haplotipe lokal. Pendekatan ini membantu membedakan sejumlah konfigurasi perubahan yang sulit dijelaskan hanya melalui mismatch per posisi.

### RNA-seq dan struktur protein

RNA-seq dapat memberikan bukti ekspresi alel, perubahan splicing, atau ekspresi gen terkait. Namun, calling dari RNA memerlukan perhatian terhadap splice junction, ekspresi yang tidak merata, RNA editing, dan ekspresi spesifik alel.

Prediksi struktur protein dapat membantu mengusulkan mekanisme, misalnya perubahan pada situs aktif atau antarmuka interaksi. Interpretasinya tetap harus mempertimbangkan isoform, keyakinan struktur, dinamika protein, dan bukti eksperimental.

<a id="materi-6"></a>

## Ringkasan

- Variant calling menyimpulkan keberadaan alel dan genotipe dari bukti sekuensing yang mengandung ketidakpastian.
- Anotasi menghubungkan varian dengan gen, transkrip, konsekuensi sekuens, dan sumber bukti lainnya.
- Kualitas basa, pemetaan, situs, dan genotipe mengukur hal berbeda dan tidak boleh dipertukarkan.
- Normalisasi, kesesuaian referensi, serta pencatatan versi perangkat dan basis data penting untuk reproduktibilitas.
- Konsekuensi sekuens dan prediksi komputasional merupakan bahan interpretasi, bukan kesimpulan klinis otomatis.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan antara `QUAL`, `GQ`, dan `DP`. Mengapa kedalaman tinggi belum cukup untuk menjamin bahwa suatu varian benar?
2. Sebuah lokus memiliki `AD=24,6`. Hitung keseimbangan alelnya dan sebutkan tiga kemungkinan penjelasan biologis atau teknis untuk hasil tersebut.
3. Mengapa satu varian dapat memperoleh anotasi *missense* pada satu transkrip tetapi intronik pada transkrip lain?
4. Rancang pemeriksaan untuk kandidat indel pada daerah berulang, mulai dari representasi VCF hingga peninjauan alignment.
5. Suatu varian langka diprediksi merusak protein dan ditemukan pada pasien. Bukti tambahan apa yang dibutuhkan sebelum menghubungkannya dengan penyakit?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Spesifikasi Variant Call Format dari proyek hts-specs:** struktur VCF, definisi kolom, dan representasi genotipe.
- **Dokumentasi GATK:** konsep pemanggilan germline dan somatik, pengendalian mutu, serta keterbatasan penerapan alur.
- **Dokumentasi Ensembl Variant Effect Predictor:** konsekuensi varian, pemilihan transkrip, dan anotasi tambahan.
- **NCBI dbSNP dan ClinVar:** identitas variasi serta interpretasi klinis yang disertai bukti dan status peninjauan.
- **UniProt dan Protein Data Bank:** konteks fungsi protein dan struktur eksperimental untuk interpretasi varian.
- **Pedoman ACMG/AMP tentang interpretasi varian sekuens:** kerangka penilaian bukti klinis; gunakan bersama pembaruan dan spesifikasi yang relevan.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/13-Variant-Calling/main.py`

<details><summary>Contoh output</summary>

```text
=== VARIANT CALLING & ANOTASI VARIAN: DATA SINTETIS ===
Referensi demo: ATGGAATTTCCGGCTTGGCAAGGTAACTAAACCGTA
Koordinat 1-based; TX_DEMO memiliki CDS 1–30 pada strand positif.
Referensi adalah pembanding, bukan definisi alel sehat/normal.
QC read: BQ >= 20, MQ >= 30, duplikat ditolak.
Setiap observasi yang dipakai diasumsikan independen.

Lokus  6: read awal=22, dipakai=20, dibuang= 2; A:10, C:0, G:10, T:0
  Posterior [0/0, 0/1, 1/1] = 0.0000, 1.0000, 0.0000
  Anotasi: synonymous; TX_DEMO(+), kodon 2: GAA>GAG, asam amino E2E
Lokus  8: read awal=22, dipakai=20, dibuang= 2; A:0, C:20, G:0, T:0
  Posterior [0/0, 0/1, 1/1] = 0.0000, 0.0000, 1.0000
  Anotasi: missense; TX_DEMO(+), kodon 3: TTT>TCT, asam amino F3S
Lokus 17: read awal=18, dipakai=18, dibuang= 0; A:9, C:0, G:9, T:0
  Posterior [0/0, 0/1, 1/1] = 0.0000, 1.0000, 0.0000
  Anotasi: stop_gained; TX_DEMO(+), kodon 6: TGG>TAG, asam amino W6*
Lokus 24: read awal=20, dipakai=20, dibuang= 0; A:0, C:2, G:0, T:18
  Posterior [0/0, 0/1, 1/1] = 0.0115, 0.9885, 0.0000
  Anotasi: synonymous; TX_DEMO(+), kodon 8: GGT>GGC, asam amino G8G
Lokus 31: read awal= 4, dipakai= 4, dibuang= 0; A:2, C:0, G:2, T:0
  Posterior [0/0, 0/1, 1/1] = 0.0000, 1.0000, 0.0000
  Anotasi: outside_CDS; di luar CDS; bukan bukti tanpa fungsi
Lokus 34: read awal=18, dipakai=10, dibuang= 8; A:0, C:0, G:10, T:0
  Tidak ada kandidat ALT setelah QC; tidak diterbitkan.

=== TABEL BERGAYA VCF (BUKAN BERKAS VCF LENGKAP) ===
GT: 0=REF, 1=ALT; '/' berarti fase haplotipe tidak diketahui.
DP: kedalaman setelah QC; AD: jumlah REF,ALT; GQ/QUAL: skala Phred.
POPAF: frekuensi populasi rekaan; '.' berarti tidak diketahui.
ANN: konsekuensi pada transkrip demo; PASS: lolos heuristik QC.
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	SAMPEL
demo	6	.	A	G	337.5	PASS	ANN=synonymous;POPAF=0.12	GT:DP:AD:GQ	0/1:20:10,10:334.5
demo	8	.	T	C	795.4	PASS	ANN=missense;POPAF=0.003	GT:DP:AD:GQ	1/1:20:0,20:60.2
demo	17	.	G	A	303.8	PASS	ANN=stop_gained;POPAF=1e-05	GT:DP:AD:GQ	0/1:18:9,9:300.7
demo	24	.	T	C	19.4	LowGQ;LowAltFraction;AlleleImbalance;AltOneStrand	ANN=synonymous;POPAF=0.04	GT:DP:AD:GQ	0/1:20:18,2:19.4
demo	31	.	A	G	67.5	LowDP	ANN=outside_CDS;POPAF=.	GT:DP:AD:GQ	0/1:4:2,2:64.5

Ringkasan: 5 kandidat SNV; 3 lolos QC.

=== BATASAN DAN INTERPRETASI ===
1. Bukti read -> posterior genotipe -> anotasi -> interpretasi berbeda.
2. QUAL/GQ bergantung model dan prior; tinggi bukan berarti patogen.
3. Anotasi stop_gained atau varian langka tidak membuktikan penyakit.
4. Frekue
```

</details>
