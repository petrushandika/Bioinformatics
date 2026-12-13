# Analisis Filogenetik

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

> **Inti materi:** Analisis filogenetik membantu kita menyimpulkan hubungan evolusioner berdasarkan data biologis, sekaligus menilai seberapa kuat data mendukung hubungan tersebut.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menjelaskan komponen pohon filogenetik, termasuk akar, cabang, simpul, klad, dan dukungan cabang.
- Menyiapkan data sekuens yang sesuai untuk inferensi filogenetik dengan memperhatikan homologi, ortologi, dan kualitas alignment.
- Membandingkan prinsip metode berbasis jarak, maximum parsimony, maximum likelihood, dan inferensi Bayesian.
- Membangun pohon sederhana menggunakan Python serta menafsirkan hasil dan keterbatasannya.
- Membedakan pohon gen dari pohon spesies dan mengenali sumber ketidakpastian analisis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Filogenetik sebagai inferensi sejarah evolusi

Filogenetik adalah kajian hubungan evolusioner antarentitas biologis, misalnya spesies, populasi, atau salinan gen. Analisis filogenetik menggunakan karakter yang diamati saat ini untuk menyimpulkan sejarah percabangan yang tidak dapat diamati secara langsung.

Karakter tersebut dapat berupa posisi nukleotida, asam amino, atau ciri morfologi. Dalam bioinformatika, input yang umum adalah **multiple sequence alignment** atau MSA, karena setiap kolomnya dimaksudkan mewakili posisi yang berasal dari posisi leluhur yang sama.

Pohon yang dihasilkan merupakan **hipotesis evolusioner**, bukan rekaman sejarah yang pasti. Hasilnya bergantung pada pemilihan sekuens, kualitas alignment, metode inferensi, dan asumsi model.

### 2. Komponen pohon dan cara menafsirkannya

**Ujung pohon**, disebut *tip* atau daun, mewakili unit yang dianalisis. Unit ini dapat berupa spesies, isolat, atau sekuens gen; karena itu, label ujung harus dibaca sesuai konteks data.

**Simpul internal** merepresentasikan nenek moyang bersama yang diinferensikan atau, pada pohon tanpa akar, titik hubungan antarpercabangan. **Cabang** menghubungkan simpul, sedangkan **topologi** menjelaskan pola hubungan tanpa harus memperhatikan panjang cabang.

Pada pohon berakar, dua kelompok yang berbagi nenek moyang bersama paling dekat disebut **kelompok saudara**. Sebuah **klad** atau kelompok monofiletik mencakup satu nenek moyang bersama beserta seluruh keturunannya.

Urutan label dari atas ke bawah bukan ukuran kekerabatan. Cabang dapat diputar mengelilingi simpul tanpa mengubah topologi, sehingga kedekatan visual ujung tidak selalu berarti kedekatan evolusioner.

### 3. Akar, panjang cabang, dan waktu

**Pohon tanpa akar** menunjukkan pola hubungan, tetapi tidak menentukan arah evolusi. **Pohon berakar** menambahkan posisi akar sehingga hubungan nenek moyang dan keturunan dapat ditafsirkan.

Akar sering ditentukan menggunakan **outgroup**, yaitu takson di luar kelompok utama yang dianalisis atau *ingroup*. Outgroup perlu cukup dekat agar sekuens masih dapat disejajarkan secara andal, tetapi memang berada di luar ingroup berdasarkan pengetahuan independen.

Pada **filogram**, panjang cabang biasanya merepresentasikan jumlah perubahan evolusioner, misalnya substitusi per situs. Pada **kladogram**, panjang cabang tidak harus memiliki arti kuantitatif.

Panjang cabang bukan otomatis waktu. Penafsiran waktu memerlukan analisis jam molekuler dan informasi kalibrasi yang sesuai.

### 4. Memilih sekuens yang layak dibandingkan

Analisis filogenetik memerlukan sekuens **homolog**, yaitu sekuens yang berbagi asal-usul evolusioner. Dua jenis homolog penting adalah **ortolog**, yang berpisah akibat spesiasi, dan **paralog**, yang berpisah akibat duplikasi gen.

Untuk menyimpulkan hubungan spesies, gen ortolog umumnya lebih sesuai dibandingkan campuran ortolog dan paralog. Jika paralog tercampur tanpa dikenali, percabangan yang ditemukan dapat mencerminkan duplikasi gen, bukan pemisahan spesies.

BLAST membantu menemukan kandidat homolog, tetapi kemiripan tinggi saja tidak membuktikan ortologi. Evaluasi dapat membutuhkan informasi domain protein, posisi genom, jumlah salinan gen, dan pohon gen.

Pemilihan jenis data juga penting. Sekuens protein sering membantu untuk perbandingan yang lebih jauh, sedangkan DNA dapat menyediakan variasi tambahan untuk kelompok yang berkerabat dekat; keduanya tetap memiliki keterbatasan.

### 5. Alignment adalah hipotesis homologi posisi

Setiap kolom MSA menyatakan bahwa karakter pada posisi tersebut layak dibandingkan secara evolusioner. Jika alignment keliru, metode filogenetik dapat memperlakukan posisi yang tidak homolog sebagai bukti hubungan.

Periksa daerah dengan banyak gap, ujung sekuens yang tidak lengkap, bagian berkompleksitas rendah, dan wilayah yang sangat ambigu. Pemangkasan dapat mengurangi kesalahan, tetapi penghapusan berlebihan juga dapat membuang sinyal evolusioner.

Untuk DNA pengode protein, alignment berbasis translasi sering berguna: protein disejajarkan terlebih dahulu, kemudian posisi asam amino dipetakan kembali ke kodon. Pendekatan ini membantu mempertahankan kerangka baca.

### 6. Metode inferensi dan model evolusi

**Metode berbasis jarak**, seperti Neighbor Joining atau NJ, merangkum perbedaan pasangan sekuens menjadi matriks jarak. Metode ini relatif cepat, tetapi peringkasan tersebut tidak mempertahankan seluruh informasi pola per kolom.

**Maximum parsimony** mencari pohon yang memerlukan perubahan karakter paling sedikit. Metode ini tidak mensyaratkan model substitusi eksplisit, tetapi dapat terpengaruh oleh perubahan berulang dan fenomena *long-branch attraction*.

**Maximum likelihood** atau ML mencari pohon dan parameter yang membuat alignment teramati paling mungkin menurut model evolusi:

$$
(\hat{T},\hat{\theta})=\arg\max_{T,\theta}P(D\mid T,\theta)
$$

Di sini, $D$ adalah alignment, $T$ mencakup topologi dan panjang cabang, sedangkan $\theta$ adalah parameter model. Likelihood bukan probabilitas bahwa pohon tersebut benar.

**Inferensi Bayesian** menggabungkan likelihood dengan prior untuk memperkirakan distribusi posterior pohon dan parameter:

$$
P(T,\theta\mid D)\propto P(D\mid T,\theta)\,P(T,\theta)
$$

Hasil Bayesian memerlukan pemeriksaan konvergensi dan kecukupan pengambilan sampel. Metode yang kompleks tidak otomatis mengatasi input yang salah atau model yang tidak sesuai.

### 7. Mengapa model substitusi diperlukan?

Perbedaan yang terlihat tidak selalu sama dengan jumlah perubahan yang pernah terjadi. Satu posisi dapat mengalami substitusi berulang, termasuk kembali ke keadaan awal, sehingga sebagian perubahan tidak terlihat.

Model seperti **Jukes–Cantor**, **HKY**, atau **GTR** menggambarkan proses substitusi DNA dengan asumsi berbeda. Analisis juga dapat memperhitungkan variasi laju antarsitus dan menggunakan partisi, misalnya berdasarkan gen atau posisi kodon.

Sebagai ilustrasi, koreksi Jukes–Cantor menghubungkan proporsi perbedaan teramati $p$ dengan jarak $d$:

$$
d=-\frac{3}{4}\ln\left(1-\frac{4p}{3}\right)
$$

Model ini mengasumsikan frekuensi keempat basa sama dan laju substitusi antarbasa setara. Rumus tersebut bukan pilihan universal dan tidak dapat digunakan secara langsung ketika $p\geq0{,}75$.

### 8. Dukungan cabang dan ketidakpastian

Pada **bootstrap nonparametrik**, kolom alignment disampel ulang dengan pengembalian untuk membuat alignment replikasi. Pohon dibangun dari setiap replikasi, kemudian frekuensi kemunculan suatu kelompok atau pemisahan dicatat.

Dukungan bootstrap menunjukkan kestabilan hasil terhadap pengambilan ulang karakter dengan prosedur analisis yang digunakan. Nilai tersebut bukan probabilitas langsung bahwa suatu klad benar.

Probabilitas posterior Bayesian juga tidak identik dengan dukungan bootstrap. Keduanya berasal dari prosedur dan asumsi berbeda sehingga tidak boleh dipertukarkan begitu saja.

Dukungan tinggi tidak meniadakan bias sistematis. Alignment yang salah, komposisi basa yang sangat berbeda, atau model yang tidak sesuai dapat menghasilkan dukungan tinggi bagi hubungan yang keliru.

### 9. Pohon gen, pohon spesies, dan miskonsepsi umum

Pohon satu gen tidak selalu sama dengan pohon spesies. Perbedaan dapat muncul akibat duplikasi dan kehilangan gen, transfer gen horizontal, rekombinasi, atau *incomplete lineage sorting*.

**Miskonsepsi umum:** organisme yang bercabang lebih dekat ke akar adalah organisme “lebih primitif” atau nenek moyang langsung organisme lain. **Koreksi:** ujung pohon biasanya mewakili garis keturunan yang disampel, bukan nenek moyang langsung; posisi percabangan tidak memberikan peringkat kemajuan evolusioner.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan pendekatan inferensi

| Pendekatan | Dasar analisis | Kelebihan utama | Keterbatasan penting |
|---|---|---|---|
| UPGMA | Pengelompokan berdasarkan jarak | Sederhana dan menghasilkan pohon berakar | Mengasumsikan laju evolusi yang sesuai dengan jarak ultrametrik |
| Neighbor Joining | Matriks jarak | Cepat; tidak mensyaratkan laju evolusi sama | Sensitif terhadap kualitas estimasi jarak |
| Maximum parsimony | Jumlah perubahan minimum | Prinsip mudah dipahami | Rentan terhadap perubahan berulang dan long-branch attraction |
| Maximum likelihood | Likelihood alignment menurut model | Memanfaatkan pola karakter dan model eksplisit | Pencarian pohon dapat membutuhkan komputasi besar |
| Bayesian | Distribusi posterior berdasarkan likelihood dan prior | Mengintegrasikan ketidakpastian parameter | Memerlukan pemeriksaan konvergensi dan pengaruh prior |

### Alur kerja analisis

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Pilih takson dan gen"]
    B --> C["Periksa homologi"]
    C --> D["Bangun MSA"]
    D --> E["Evaluasi alignment"]
    E --> F["Pilih metode dan model"]
    F --> G["Inferensi pohon"]
    G --> H["Uji dukungan"]
    H --> I["Tentukan akar"]
    I --> J["Interpretasi biologis"]
    E --> K["Revisi data"]
    K --> B
```

**Cara membaca diagram:** Alur utama bergerak dari atas ke bawah, dari pertanyaan biologis menuju interpretasi. Setiap simpul mewakili tahap analisis, sedangkan jalur revisi menunjukkan bahwa masalah alignment dapat mengharuskan pemilihan ulang data. Diagram menyederhanakan proses nyata: penentuan outgroup sebaiknya direncanakan sejak awal, dan evaluasi metode dapat memerlukan beberapa putaran.

### Contoh pembacaan topologi berakar

```mermaid
flowchart TD
    R["Akar"] --> O["Outgroup O"]
    R --> I["Leluhur ingroup"]
    I --> X["Leluhur A dan B"]
    I --> Y["Leluhur C dan D"]
    X --> A["Takson A"]
    X --> B["Takson B"]
    Y --> C["Takson C"]
    Y --> D["Takson D"]
```

**Cara membaca diagram:** Arah ke bawah menunjukkan hubungan dari leluhur menuju keturunan; simpul internal merepresentasikan leluhur bersama yang diinferensikan. A dan B adalah kelompok saudara, demikian pula C dan D, sedangkan O berada di luar ingroup. Diagram ini hanya menggambarkan topologi: panjang garis tidak menyatakan waktu, jumlah substitusi, atau besarnya dukungan.

<a id="materi-4"></a>

## Contoh Konkret

### Pertanyaan dan input

Misalkan kita ingin mengetahui pengelompokan empat sekuens homolog. Untuk latihan komputasi, gunakan alignment DNA **simulasi** sepanjang 20 nukleotida berikut; data ini bukan sekuens organisme nyata.

| Label | Sekuens |
|---|---|
| A | `ATGCTACGTTACGATCGTAA` |
| B | `ATGCTACGTTACGATCGTAG` |
| C | `ATGCCACATTACGATGGTCC` |
| D | `ATGCCACATTACGATGGTCT` |

Input dianggap sudah sejajar dan tidak mengandung gap. Dalam penelitian, alignment perlu dibangun dan diperiksa terlebih dahulu, bukan sekadar menyamakan panjang sekuens.

### Langkah analisis dengan Biopython

Kode berikut menghitung jarak berbasis proporsi ketidakcocokan, lalu membangun pohon NJ. Biopython harus sudah tersedia pada lingkungan Python.

```python
from Bio.Align import MultipleSeqAlignment
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio.Phylo.TreeConstruction import DistanceCalculator, DistanceTreeConstructor
from Bio import Phylo

sequences = {
    "A": "ATGCTACGTTACGATCGTAA",
    "B": "ATGCTACGTTACGATCGTAG",
    "C": "ATGCCACATTACGATGGTCC",
    "D": "ATGCCACATTACGATGGTCT",
}

alignment = MultipleSeqAlignment([
    SeqRecord(Seq(seq), id=name)
    for name, seq in sequences.items()
])

distances = DistanceCalculator("identity").get_distance(alignment)
tree = DistanceTreeConstructor().nj(distances)

print(distances)
Phylo.write(tree, "pohon_nj.nwk", "newick")
```

Untuk alignment tanpa gap ini, jarak dihitung sebagai:

$$
p=\frac{\text{jumlah posisi berbeda}}{\text{jumlah posisi dibandingkan}}
$$

Model `"identity"` tidak mengoreksi substitusi berulang. Berkas Newick menyimpan topologi dan panjang cabang, bukan gambar pohon.

### Hasil dan interpretasi

A dan B berbeda pada satu dari 20 posisi, sehingga jaraknya $0{,}05$; hal yang sama berlaku bagi C dan D. Pohon NJ menghasilkan pemisahan yang mengelompokkan A–B pada satu sisi dan C–D pada sisi lainnya.

Hasil tersebut konsisten dengan kedekatan relatif dalam masing-masing pasangan. Namun, pohon NJ ini tidak berakar, sehingga arah evolusi dan kelompok yang bercabang terlebih dahulu belum dapat ditentukan.

Kesimpulan biologis tetap sangat terbatas karena datanya pendek dan disimulasikan. Analisis ini belum mencakup pemilihan model substitusi, bootstrap, atau pengujian apakah pohon gen mewakili hubungan spesies.

### Pengembangan untuk analisis nyata

Gunakan sekuens homolog yang telah diperiksa, sampling takson yang memadai, serta outgroup yang beralasan. Selanjutnya, bandingkan hasil dengan analisis ML menggunakan perangkat seperti IQ-TREE atau RAxML-NG, lalu evaluasi dukungan cabang dan sensitivitas terhadap pilihan alignment.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

Filogenetik menghubungkan keterampilan sebelumnya menjadi satu alur analisis. Data sekuensing menyediakan bahan awal, BLAST membantu menemukan homolog, MSA menetapkan perbandingan posisi, dan Python mendukung otomatisasi serta pemeriksaan konsistensi data.

Dalam genomika komparatif, filogenetik membantu menelusuri duplikasi gen dan mengevaluasi kelompok ortolog. Dalam epidemiologi molekuler, pohon membantu menilai hubungan antarisolat, tetapi kedekatan sekuens saja tidak membuktikan penularan langsung atau arah penularannya.

Reproduksibilitas memerlukan pencatatan nomor akses sekuens, versi perangkat lunak, parameter alignment, model evolusi, perlakuan gap, metode rooting, dan prosedur dukungan cabang. Simpan juga alignment akhir dan berkas pohon agar hasil dapat diperiksa ulang.

<a id="materi-6"></a>

## Ringkasan

- Pohon filogenetik adalah hipotesis hubungan evolusioner berdasarkan data dan asumsi tertentu.
- Homologi, pemilihan ortolog, dan kualitas MSA menentukan keandalan analisis.
- Topologi, akar, panjang cabang, dan dukungan cabang menyampaikan informasi yang berbeda.
- NJ, parsimony, ML, dan Bayesian memiliki prinsip serta keterbatasan masing-masing.
- Dukungan tinggi bukan jaminan kebenaran, dan pohon satu gen belum tentu mewakili pohon spesies.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Apa perbedaan informasi yang diberikan oleh pohon berakar dan pohon tanpa akar? Jelaskan peran outgroup.
2. Mengapa mencampurkan ortolog dan paralog dapat menyesatkan inferensi hubungan spesies?
3. Dua sekuens tanpa gap berbeda pada 12 dari 200 posisi. Hitung jarak proporsi perbedaannya dan jelaskan mengapa nilai itu dapat meremehkan jumlah substitusi sebenarnya.
4. Suatu klad memiliki dukungan bootstrap tinggi. Mengapa hasil tersebut tetap perlu dievaluasi terhadap kualitas alignment dan kesesuaian model?
5. Pada contoh Python, apa dampak penambahan sekuens kelima yang sangat divergen? Rancang pemeriksaan sebelum memasukkannya ke analisis utama.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Felsenstein, *Inferring Phylogenies*.** Dasar teori inferensi pohon, model evolusi, dan evaluasi ketidakpastian.
- **Yang, *Molecular Evolution: A Statistical Approach*.** Pendalaman pendekatan statistik dalam evolusi molekuler.
- **Biopython Tutorial & Cookbook.** Pengelolaan alignment, matriks jarak, dan pohon melalui modul `Bio.Phylo`.
- **NCBI Bookshelf.** Sumber buku dan bab pengantar tentang evolusi molekuler serta filogenetik.
- **Dokumentasi resmi IQ-TREE.** Praktik pemilihan model, inferensi maximum likelihood, dan evaluasi dukungan cabang.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/06-Phylogenetics/main.py`

<details><summary>Contoh output</summary>

```text
AGCTAAGCCGGTTAGCCTTAATCGGTTAA
Gen_B2   ATGTATGTACGAGTTAGTTAGCTAAGCCGGTTAGCCTTAATCGGTTAC

1. MATRIKS JARAK p
Jarak p = jumlah posisi berbeda / jumlah posisi alignment.
              Gen_A1    Gen_A2    Gen_B1    Gen_B2
Gen_A1        0.0000    0.0417    0.1458    0.1875
Gen_A2        0.0417    0.0000    0.1875    0.1667
Gen_B1        0.1458    0.1875    0.0000    0.0417
Gen_B2        0.1875    0.1667    0.0417    0.0000

2. POHON UPGMA DAN DUKUNGAN KLAD
Bootstrap: 300 ulangan; seed=2026 agar dapat direproduksi.
Akar (ditentukan oleh asumsi UPGMA, bukan oleh outgroup)
|-- Klad {Gen_A1, Gen_A2}; bootstrap=97.3%; panjang cabang=0.0651
|   |-- Gen_A1; panjang cabang=0.0208
|   `-- Gen_A2; panjang cabang=0.0208
`-- Klad {Gen_B1, Gen_B2}; bootstrap=97.3%; panjang cabang=0.0651
    |-- Gen_B1; panjang cabang=0.0208
    `-- Gen_B2; panjang cabang=0.0208

Newick (panjang cabang saja, tanpa label bootstrap):
((Gen_A1:0.020833,Gen_A2:0.020833):0.065104,(Gen_B1:0.020833,Gen_B2:0.020833):0.065104);

3. CARA MEMBACA HASIL
- Klad {Gen_A1, Gen_A2} muncul pada 292/300 ulangan (97.3%).
- Klad {Gen_B1, Gen_B2} muncul pada 292/300 ulangan (97.3%).
- Daun = sekuens gen; simpul internal = leluhur bersama terinferensi.
- Klad mencakup satu leluhur bersama beserta seluruh keturunannya.
- Dua anak dari simpul yang sama adalah kelompok saudara.
- Memutar urutan anak pada simpul tidak mengubah hubungan evolusioner.
- Panjang cabang adalah estimasi perubahan per situs, bukan waktu.
- Bootstrap mengukur kestabilan terhadap resampling situs; bukan
  probabilitas bahwa suatu klad benar. Dukungan akar tidak diuji.
- Jarak seri dipecahkan menurut label; ini dapat memengaruhi bootstrap.

4. PERBANDINGAN PRINSIP METODE
- Berbasis jarak: merangkum perbedaan sekuens menjadi matriks;
  UPGMA menggabungkan klaster terdekat dan mengasumsikan jam molekuler.
- Maximum parsimony: memilih pohon dengan perubahan karakter tersedikit.
- Maximum likelihood: mencari pohon/parameter yang memaksimalkan
  peluang data di bawah model evolusi yang dipilih.
- Bayesian: menggabungkan likelihood dan prior untuk menyimpulkan
  distribusi posterior pohon/parameter, bukan hanya satu pohon.

5. KETERBATASAN DAN PRAKTIK BAIK
- Ini hipotesis pohon gen, bukan otomatis pohon spesies.
- Duplikasi gen, transfer horizontal, rekombinasi, dan incomplete
  lineage sorting dapat membuat sejarah gen berbeda dari spesies.
- Kesamaan panjang tidak membuktikan alignment benar atau ortologi;
  periksa asal gen, domain, alignment, dan
```

</details>
