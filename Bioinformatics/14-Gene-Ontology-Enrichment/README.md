# Gene Ontology & Pathway Enrichment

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

> **Inti materi:** Gene Ontology dan pathway enrichment membantu mengubah daftar gen menjadi hipotesis tentang fungsi biologis, proses seluler, dan jalur molekuler yang berkaitan dengan suatu kondisi.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Membedakan Gene Ontology, pathway, anotasi fungsional, dan analisis enrichment.
- Menentukan input, identitas gen, serta *background* yang sesuai untuk pertanyaan biologis.
- Menjelaskan prinsip *over-representation analysis* dan analisis pengayaan berbasis peringkat.
- Menafsirkan ukuran efek, nilai $p$, dan FDR tanpa menyamakan pengayaan dengan aktivasi jalur.
- Mengevaluasi bias anotasi, redundansi istilah, dan keterbatasan kesimpulan biologis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Dari gen individual menuju fungsi biologis

Analisis RNA-seq sering menghasilkan banyak gen yang berbeda ekspresi. Membahas setiap gen secara terpisah menyulitkan kita melihat pola yang melibatkan banyak komponen sel.

Analisis enrichment menanyakan apakah anggota kelompok fungsi tertentu muncul lebih sering daripada yang diharapkan, atau terkonsentrasi pada bagian tertentu dari daftar gen berperingkat. Hasilnya merupakan ringkasan statistik untuk membangun hipotesis, bukan bukti langsung tentang mekanisme penyebab.

Tiga komponen perlu dibedakan: **anotasi** menghubungkan gen dengan pengetahuan biologis; **gene set** mengumpulkan gen berdasarkan kriteria tertentu; **enrichment** menguji hubungan gene set tersebut dengan hasil eksperimen.

### 2. Gene Ontology: kosakata terstruktur tentang fungsi

**Gene Ontology atau GO** menyediakan istilah terstandar untuk mendeskripsikan fungsi produk gen. GO mencakup tiga aspek:

- **Molecular Function (MF):** aktivitas molekuler, misalnya aktivitas kinase atau pengikatan DNA.
- **Biological Process (BP):** proses biologis yang melibatkan aktivitas terkoordinasi, misalnya replikasi DNA.
- **Cellular Component (CC):** lokasi atau kompleks tempat produk gen berfungsi, misalnya ribosom atau membran mitokondria.

GO tersusun sebagai *directed acyclic graph* atau DAG, bukan pohon sederhana. Satu istilah dapat memiliki beberapa induk, sehingga sebuah fungsi dapat ditempatkan dalam lebih dari satu konteks biologis.

Hubungan antarterm memiliki makna berbeda, seperti `is_a`, `part_of`, dan `regulates`. Pewarisan anotasi harus mengikuti aturan relasi yang sesuai; anotasi pada suatu proses tidak boleh sembarangan dipindahkan melalui semua jenis hubungan.

### 3. Anotasi GO dan kekuatan bukti

Anotasi menghubungkan produk gen dengan istilah GO berdasarkan bukti tertentu. Bukti tersebut dapat berasal dari eksperimen, inferensi komputasional, kesamaan sekuens, atau pendekatan kurasi lainnya.

Kode bukti menjelaskan dasar anotasi, tetapi bukan skala mutu universal. Anotasi eksperimental pun perlu dibaca sesuai konteks spesies, jaringan, dan kondisi percobaan.

Gen tanpa anotasi tidak berarti tidak memiliki fungsi. Selain itu, gen yang banyak diteliti cenderung mempunyai anotasi lebih lengkap, sehingga hasil enrichment dapat mencerminkan sebagian bias pengetahuan yang tersedia.

### 4. Pathway dan perbedaannya dengan GO

**Pathway** biasanya menggambarkan sekumpulan komponen dan hubungan yang terlibat dalam proses tertentu. Contohnya adalah reaksi metabolik, transduksi sinyal, atau respons imun.

Sumber seperti Reactome dan KEGG menyediakan representasi jalur biologis, tetapi cakupan serta cara mendefinisikan jalurnya berbeda. GO Biological Process lebih menekankan klasifikasi proses, sedangkan pathway sering menyediakan konteks interaksi atau urutan reaksi.

Banyak metode enrichment memperlakukan pathway hanya sebagai daftar anggota gen. Dalam pendekatan ini, arah interaksi, posisi protein, dan hubungan aktivasi atau inhibisi tidak otomatis diperhitungkan.

### 5. Over-representation analysis

**Over-representation analysis atau ORA** menguji apakah sebuah gene set terlalu banyak terwakili dalam daftar gen terpilih. Daftar ini dapat berupa gen berbeda ekspresi, gen dengan varian tertentu, atau protein yang terdeteksi dalam eksperimen.

Misalkan:

- $N$: jumlah gen dalam *background*.
- $K$: jumlah gen background yang termasuk gene set.
- $n$: jumlah gen terpilih.
- $k$: jumlah gen terpilih yang termasuk gene set.

Jika pemilihan gen dianggap acak terhadap keanggotaan gene set, jumlah tumpang tindih dapat dimodelkan dengan distribusi hipergeometrik. Untuk menguji pengayaan:

$$
P(X \geq k)=
\sum_{i=k}^{\min(K,n)}
\frac{\binom{K}{i}\binom{N-K}{n-i}}
{\binom{N}{n}}
$$

Uji Fisher satu sisi pada tabel kontingensi yang sesuai memberikan pengujian ekuivalen. Ukuran efek sederhana yang dapat dilaporkan adalah *fold enrichment*:

$$
\text{Fold enrichment}=\frac{k/n}{K/N}
$$

Nilai lebih dari satu menunjukkan proporsi anggota gene set lebih besar dalam daftar terpilih daripada dalam background. Namun, ukuran efek harus dibaca bersama jumlah gen pendukung dan ketidakpastian statistiknya.

### 6. Background adalah bagian dari hipotesis

Background seharusnya mencerminkan gen yang memang berpeluang masuk ke daftar terpilih. Dalam RNA-seq, pilihan yang umum adalah gen yang lolos penyaringan relevan dan benar-benar diuji dalam analisis diferensial.

Menggunakan seluruh gen dalam genom dapat menyesatkan jika banyak gen tidak mungkin terdeteksi pada eksperimen. Misalnya, jaringan tertentu memang tidak mengekspresikan sebagian besar gen dari proses yang hanya terjadi pada jaringan lain.

Kesalahan background juga terjadi ketika daftar target menggunakan satu jenis pengenal, sedangkan background menggunakan jenis lainnya. Semua himpunan harus dipetakan secara konsisten, dibatasi pada organisme yang sama, dan diperiksa duplikasinya.

### 7. Analisis berbasis peringkat: GSEA

**Gene Set Enrichment Analysis atau GSEA** menggunakan daftar gen berperingkat, bukan hanya gen yang melewati ambang signifikansi. Peringkat dapat dibentuk dari statistik uji bertanda yang merangkum arah serta kekuatan bukti perubahan ekspresi.

Secara konseptual, algoritme menelusuri daftar dari atas ke bawah. Skor berjalan meningkat ketika menemukan anggota gene set dan menurun ketika melewati gen di luar gene set; penyimpangan terbesar digunakan untuk membentuk *enrichment score*.

Normalisasi menghasilkan *normalized enrichment score* atau NES untuk membantu perbandingan hasil. Signifikansi bergantung pada prosedur pembentukan distribusi nol, termasuk apakah permutasi dilakukan terhadap label sampel atau menggunakan pendekatan berbasis gen.

Permutasi label harus menghormati desain eksperimen, misalnya pasangan sampel atau blok. Gen yang membentuk *leading edge* membantu mengidentifikasi anggota yang paling mendorong pengayaan, tetapi bukan otomatis penyebab utama perubahan biologis.

### 8. Multiple testing, redundansi, dan interpretasi

Pengujian ratusan atau ribuan gene set menghasilkan masalah multiple testing. Karena itu, hasil biasanya dikoreksi, misalnya dengan prosedur Benjamini–Hochberg untuk mengendalikan FDR.

FDR tidak berarti setiap temuan dengan nilai tersesuaikan 0,05 mempunyai peluang salah tepat 5%. Interpretasinya berkaitan dengan proporsi penemuan palsu yang diharapkan dalam kumpulan penolakan, di bawah asumsi prosedur.

GO dan pathway memiliki banyak anggota yang tumpang tindih. Beberapa istilah signifikan dapat didorong oleh kelompok gen yang sama, sehingga jumlah istilah signifikan tidak sama dengan jumlah mekanisme biologis independen.

**Miskonsepsi umum:** “Pathway yang diperkaya pasti aktif.”

**Koreksi:** Pengayaan menunjukkan pola keanggotaan atau distribusi peringkat. Kesimpulan aktivasi memerlukan informasi tambahan, seperti arah perubahan komponen, hubungan regulasi, fosforilasi protein, atau pengukuran aktivitas.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan pendekatan

| Aspek | ORA | Analisis berbasis peringkat |
|---|---|---|
| Input utama | Daftar gen terpilih dan background | Daftar gen dengan skor |
| Pertanyaan | Apakah anggota gene set terlalu banyak dalam daftar? | Apakah anggota gene set terkonsentrasi pada bagian tertentu dari peringkat? |
| Ambang seleksi gen | Biasanya diperlukan | Tidak memerlukan ambang DEG |
| Informasi arah | Perlu pemisahan atau desain khusus | Dapat tercermin dalam skor bertanda |
| Kelemahan utama | Sensitif terhadap ambang dan background | Sensitif terhadap skor, korelasi, dan metode distribusi nol |
| Hasil penting | Tumpang tindih, ukuran efek, nilai tersesuaikan | ES/NES, nilai tersesuaikan, leading edge |

### Alur analisis yang dapat direproduksi

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Hasil analisis gen"]
    B --> C["Periksa ID dan organisme"]
    C --> D{"Bentuk input"}
    D --> E["Gen terpilih dan background"]
    D --> F["Gen berperingkat"]
    G["Anotasi GO atau pathway"] --> H["ORA"]
    G --> I["Analisis berbasis peringkat"]
    E --> H
    F --> I
    H --> J["Koreksi multiple testing"]
    I --> J
    J --> K["Tinjau gen pendukung"]
    K --> L["Ringkas fungsi terkait"]
    L --> M["Hipotesis dan validasi"]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah; simpul menunjukkan keputusan atau tahap pengolahan, sedangkan panah menunjukkan ketergantungan input. Dua cabang membedakan ORA dan analisis berbasis peringkat, yang sama-sama memerlukan anotasi. Diagram menyederhanakan proses nyata: pemeriksaan mutu dan revisi pemetaan sering dilakukan berulang.

<a id="materi-4"></a>

## Contoh Konkret

### Input: eksperimen RNA-seq hipotetis

Misalkan sebuah eksperimen membandingkan sel yang diberi perlakuan dengan kontrol. Setelah penyaringan, terdapat **1.000 gen yang diuji**, dan **100 gen meningkat ekspresinya** berdasarkan kriteria yang ditetapkan sebelum enrichment.

Dalam contoh simulasi ini, sebuah gene set bertema respons stres memiliki **80 anggota** dalam background. Dari 100 gen terpilih, **20 gen** merupakan anggota gene set tersebut; semua angka berikut hanya untuk latihan, bukan hasil studi nyata.

### Langkah 1: pastikan pemetaan konsisten

Gunakan pengenal gen yang sama pada hasil RNA-seq dan anotasi. Hapus duplikat secara terkontrol, periksa pemetaan satu-ke-banyak, dan catat gen yang gagal dipetakan.

Jika anotasi hanya mencakup sebagian gen yang diuji, tentukan apakah semesta analisis dibatasi pada gen yang dapat dipetakan. Keputusan ini harus diterapkan konsisten pada target dan background serta dilaporkan.

### Langkah 2: susun tabel kontingensi

| Status gen | Anggota gene set | Bukan anggota | Total |
|---|---:|---:|---:|
| Terpilih | 20 | 80 | 100 |
| Tidak terpilih | 60 | 840 | 900 |
| Total | 80 | 920 | 1.000 |

Di bawah model nol, tumpang tindih yang diharapkan adalah:

$$
E[X]=n\frac{K}{N}=100\times\frac{80}{1000}=8
$$

Tumpang tindih yang diamati adalah 20, sehingga:

$$
\text{Fold enrichment}=\frac{20/100}{80/1000}=2{,}5
$$

### Langkah 3: hitung statistik dan koreksi seluruh pengujian

Kode berikut menghitung nilai $p$ untuk satu gene set. Pada analisis sebenarnya, koreksi FDR dilakukan terhadap seluruh kumpulan pengujian yang didefinisikan dalam analisis, bukan hanya istilah yang tampak menarik.

```python
from scipy.stats import hypergeom
from statsmodels.stats.multitest import multipletests

N, K, n, k = 1000, 80, 100, 20

p_value = hypergeom.sf(k - 1, N, K, n)
fold_enrichment = (k / n) / (K / N)

print(f"Fold enrichment: {fold_enrichment:.2f}")
print(f"p-value: {p_value:.3g}")

# Setelah semua gene set diuji:
# p_values = [...]
# rejected, p_adj, _, _ = multipletests(
#     p_values, alpha=0.05, method="fdr_bh"
# )
```

### Hasil dan interpretasi biologis

Hasil yang langsung diketahui adalah tumpang tindih 20 gen dibandingkan ekspektasi 8 gen, dengan *fold enrichment* 2,5. Nilai $p$ diperoleh dari kode; status signifikansi setelah koreksi belum dapat ditentukan tanpa hasil seluruh pengujian.

Jika tetap signifikan setelah koreksi, hasil mendukung keterkaitan perlakuan dengan peningkatan ekspresi gen yang dianotasi pada respons stres. Kesimpulan tersebut tidak membuktikan bahwa seluruh respons stres aktif atau bahwa perlakuan bekerja langsung pada jalur itu.

Selanjutnya, periksa identitas 20 gen, konsistensi perubahan antarreplikasi, dan apakah hasil didominasi satu keluarga gen. Validasi dapat berupa pengukuran protein, penanda seluler, atau perturbasi komponen yang relevan.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Keterkaitan dengan topik sebelumnya

Pada **RNA-seq**, enrichment merangkum hasil ekspresi diferensial dan melengkapi pembahasan gen individual. Pengetahuan tentang **multiple testing dan FDR** diperlukan kembali karena pengujian berpindah dari tingkat gen ke tingkat gene set.

Pada **variant calling**, gen yang membawa varian dapat dianalisis secara fungsional, tetapi peluang ditemukannya varian dipengaruhi panjang gen, cakupan, dan strategi seleksi. ORA sederhana tidak selalu cukup jika bias tersebut kuat.

**HMM, anotasi domain, dan prediksi struktur protein** dapat membantu menyusun hipotesis fungsi protein. Namun, kemiripan domain atau struktur tidak otomatis membenarkan seluruh anotasi proses biologis karena fungsi juga bergantung pada konteks seluler.

### Reproduksibilitas dan pelaporan

Catat organisme, versi genom, jenis pengenal, sumber anotasi, tanggal atau versi gene set, metode statistik, dan definisi background. Perubahan anotasi dapat mengubah hasil meskipun data ekspresinya sama.

Laporan sebaiknya menyertakan ukuran gene set, jumlah gen tumpang tindih, ukuran efek, nilai $p$ tersesuaikan, serta gen pendukung. Ringkasan fungsi membantu komunikasi, tetapi hasil lengkap tetap perlu tersedia agar seleksi interpretasi dapat ditinjau.

<a id="materi-6"></a>

## Ringkasan

- GO mengklasifikasikan fungsi, proses, dan komponen seluler; pathway memberi konteks komponen serta hubungan biologis.
- ORA menguji keterwakilan berlebih pada daftar terpilih, sedangkan pendekatan berbasis peringkat memanfaatkan distribusi skor gen.
- Background, pemetaan pengenal, dan cakupan anotasi merupakan bagian mendasar dari desain analisis.
- FDR, ukuran efek, redundansi istilah, dan gen pendukung harus dipertimbangkan bersama.
- Enrichment menghasilkan hipotesis biologis yang perlu diperiksa dengan data dan eksperimen tambahan.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan Molecular Function, Biological Process, dan Cellular Component menggunakan satu contoh untuk masing-masing.
2. Mengapa seluruh gen genom tidak selalu menjadi background yang tepat untuk ORA pada RNA-seq?
3. Jika $N=2.000$, $K=200$, $n=100$, dan $k=25$, hitung tumpang tindih yang diharapkan serta *fold enrichment*.
4. Mengapa dua puluh istilah GO signifikan belum tentu menunjukkan dua puluh mekanisme biologis independen?
5. Sebuah analisis berbasis peringkat menghasilkan NES positif untuk jalur pensinyalan. Informasi apa yang diperlukan sebelum menyimpulkan bahwa jalur tersebut aktif?

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Gene Ontology Consortium:** dokumentasi ontologi, anotasi, relasi antarterm, dan kode bukti.
- **Reactome:** dokumentasi pathway, keanggotaan komponen, dan analisis pathway.
- **KEGG:** sumber untuk memahami representasi jalur metabolik dan pensinyalan.
- **Gene Set Enrichment Analysis dan MSigDB:** dokumentasi metode GSEA, statistik hasil, serta koleksi gene set.
- **Bioconductor:** dokumentasi paket analisis fungsional seperti `clusterProfiler`, `topGO`, dan `fgsea`.
- **UniProt:** anotasi fungsi protein dan bukti pendukung untuk meninjau gen yang mendorong hasil enrichment.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/14-Gene-Ontology-Enrichment/main.py`

<details><summary>Contoh output</summary>

```text
Background: 60 gen yang dapat diuji eksperimen.
Daftar terpilih: 10 gen; ID unik dan konsisten.
Gen terpilih: G01, G02, G03, G04, G05, G06, G07, G15, G24, G40
Gen background tanpa anotasi contoh: 23.
Gen tanpa anotasi tetap dipertahankan dalam background.
Pada data nyata, background bukan otomatis semua gen genom.

1. OVER-REPRESENTATION ANALYSIS (ORA)
H0: daftar berukuran n dipilih acak dari N gen background.
Uji hipergeometrik satu sisi: p = P(X >= overlap teramati).
K = ukuran gene set; k = overlap; E[k] = n*K/N.
Fold = k/E[k]; BH = p terkoreksi Benjamini-Hochberg.

Istilah              Jenis      K   k   E[k]   Fold          p         BH
----------------------------------------------------------------------------------
Sinyal A             Pathway    8   7   1.33   5.25   2.36e-06   1.65e-05
Respons stres        GO-BP     10   7   1.67   4.20   3.19e-05   0.000112
Respons seluler      GO-BP     18   8   3.00   2.67   0.000527    0.00123
Aktivitas kinase     GO-MF      8   4   1.33   3.00     0.0209     0.0293
Membran              GO-CC      8   4   1.33   3.00     0.0209     0.0293
Perbaikan DNA        GO-BP      6   2   1.00   2.00      0.259      0.303
Metabolisme B        Pathway   11   0   1.83   0.00          1          1

Ambang BH <= 0.05: 5 dari 7 gene set.
- Sinyal A: overlap G01, G02, G03, G04, G05, G06, G15
- Respons stres: overlap G01, G02, G03, G04, G05, G06, G07
- Respons seluler: overlap G01, G02, G03, G04, G05, G06, G07, G15
- Aktivitas kinase: overlap G01, G02, G03, G15
- Membran: overlap G02, G04, G06, G24
BH bukan probabilitas bahwa satu hasil tertentu adalah salah.
Kontrol FDR BH memiliki asumsi ketergantungan antarpengujian.

2. ILUSTRASI ANALISIS BERBASIS PERINGKAT
Gunakan seluruh gen berperingkat, bukan hanya daftar lolos ambang.
Peringkat sintetis ini sengaja menempatkan gen terpilih di atas.
Set contoh: Respons stres
Running-sum naik 1/K pada anggota dan turun 1/(N-K) pada nonanggota.
ES tak berbobot = +0.940; ekstrem pada peringkat 13.
ES positif: anggota cenderung berada di bagian atas peringkat.
Ini statistik deskriptif, bukan NES atau nilai p GSEA.
Inferensi memerlukan skema permutasi yang sesuai desain eksperimen.

3. INTERPRETASI DAN KETERBATASAN
- Fold adalah ukuran efek; p juga dipengaruhi ukuran sampel/gene set.
- Pengayaan tidak membuktikan aktivasi, inhibisi, atau kausalitas.
- Daftar naik dan turun sebaiknya ditafsirkan secara terpisah.
- GO berupa DAG; istilah berkerabat dapat berbagi banyak gen.
- Relasi is_a, par
```

</details>
