# Prediksi Struktur Protein & AlphaFold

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

> **Inti materi:** Prediksi struktur protein menghubungkan sekuens asam amino dengan bentuk tiga dimensi untuk membantu memahami fungsi, merancang eksperimen, dan menilai hipotesis biologis secara kritis.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menjelaskan hubungan antara sekuens, struktur tiga dimensi, dan fungsi protein.
- Membedakan pemodelan berbasis templat, pengenalan lipatan, dan pendekatan pembelajaran mendalam.
- Menjelaskan prinsip kerja AlphaFold serta perbedaan cakupan AlphaFold 2 dan AlphaFold 3.
- Membaca pLDDT dan PAE tanpa menyamakannya dengan bukti eksperimental atau probabilitas kebenaran.
- Menyusun alur analisis struktur prediksi yang dapat direproduksi dan mempertimbangkan keterbatasan biologis.

<a id="materi-2"></a>

## Konsep Utama

### 1. Dari sekuens menuju struktur dan fungsi

Protein tersusun atas rantai asam amino yang dapat membentuk struktur tiga dimensi. Struktur primer adalah urutan asam amino; struktur sekunder mencakup heliks alfa dan lembar beta; struktur tersier adalah susunan tiga dimensi suatu rantai; sedangkan struktur kuartener menjelaskan organisasi beberapa subunit.

Bentuk protein memengaruhi pengikatan molekul, katalisis, interaksi antarmolekul, dan kestabilan. Namun, protein bukan benda kaku: satu sekuens dapat menempati beberapa konformasi yang bergantung pada lingkungan dan keadaan biologisnya.

Struktur juga dipengaruhi oleh pH, membran, ion, ligan, modifikasi pascatranslasi, dan pasangan interaksi. Karena itu, prediksi dari sekuens saja tidak selalu menggambarkan keadaan aktif atau keadaan yang dominan di dalam sel.

### 2. Struktur eksperimental dan struktur prediksi

Struktur eksperimental diperoleh melalui metode seperti kristalografi sinar-X, mikroskopi elektron kriogenik, dan spektroskopi NMR. Model atomiknya dibangun serta dievaluasi berdasarkan data pengukuran, tetapi tetap dapat mengandung ketidakpastian, bagian yang tidak teramati, atau pengaruh kondisi eksperimen.

Struktur prediksi dihasilkan melalui komputasi berdasarkan sekuens dan informasi pendukung. AlphaFold Protein Structure Database menyediakan model prediksi, sedangkan PDB terutama menyimpan struktur yang ditentukan melalui eksperimen.

Perbedaan asal data harus dipertahankan dalam laporan. Kalimat “model memprediksi kedua residu berdekatan” lebih tepat daripada “kedua residu terbukti berinteraksi” jika belum tersedia validasi tambahan.

### 3. Pendekatan utama prediksi struktur

**Pemodelan homologi** menggunakan struktur protein homolog sebagai templat. Tahap pentingnya meliputi pencarian templat, penyelarasan sekuens, pembangunan model, dan evaluasi. Kualitas model sangat dipengaruhi oleh kesesuaian templat dan ketepatan penyelarasan, terutama di sekitar insersi atau delesi.

**Pengenalan lipatan atau threading** menilai kecocokan sekuens terhadap lipatan yang telah diketahui. Pendekatan ini dapat membantu ketika kemiripan sekuens rendah, tetapi hubungan struktural masih mungkin terdeteksi.

**Pendekatan de novo atau berbasis fisika** mengeksplorasi konformasi dengan fungsi energi dan strategi pencarian. Istilah *de novo* perlu digunakan hati-hati: model pembelajaran mendalam dapat memprediksi tanpa templat dekat, tetapi tetap belajar dari struktur yang tersedia selama pelatihan.

**Pembelajaran mendalam** mempelajari hubungan kompleks antara sekuens, evolusi, dan geometri protein. AlphaFold merupakan contoh penting, tetapi keluaran model tetap harus diperiksa dalam konteks biologis.

### 4. Informasi evolusi dan multiple sequence alignment

*Multiple sequence alignment* atau MSA menyelaraskan banyak sekuens yang berkerabat. Posisi yang terkonservasi dapat menunjukkan kendala fungsional atau struktural, sedangkan perubahan yang berkorelasi antarkolom dapat membantu mengungkap hubungan spasial.

Misalnya, perubahan pada satu posisi dapat diikuti perubahan kompensatoris pada posisi lain agar pengemasan protein tetap sesuai. Namun, korelasi tidak selalu berarti kontak langsung karena juga dapat dipengaruhi kekerabatan evolusioner atau hubungan tidak langsung.

Materi Hidden Markov Model sebelumnya relevan di sini. Profil sekuens membantu menemukan homolog yang jauh dan membangun kumpulan sekuens informatif; manfaat MSA bergantung pada keragaman, cakupan, serta ketepatan penjajarannya, bukan hanya jumlah sekuens.

### 5. Prinsip kerja AlphaFold 2

Secara konseptual, AlphaFold 2 mengolah sekuens target, MSA, dan informasi templat jika tersedia. Jaringan membangun representasi hubungan antarresidu, lalu menghasilkan koordinat tiga dimensi melalui modul struktur.

Proses *recycling* memasukkan kembali representasi dan prediksi sebelumnya untuk memperbaiki hasil. Ini bukan simulasi lengkap proses pelipatan protein sepanjang waktu, melainkan proses inferensi struktur oleh model terlatih.

AlphaFold 2 terutama dikenal untuk prediksi struktur protein. AlphaFold-Multimer memperluas pendekatan tersebut untuk kompleks protein, tetapi ketepatan setiap rantai tidak otomatis menjamin ketepatan antarmukanya.

### 6. Apa yang berbeda pada AlphaFold 3?

AlphaFold 3 memperluas cakupan pemodelan ke kompleks yang dapat mencakup protein, asam nukleat, molekul kecil, ion, dan komponen termodifikasi. Sistem ini menggunakan pendekatan difusi untuk menghasilkan koordinat atom.

Perluasan cakupan bukan jaminan bahwa semua interaksi diprediksi benar. Posisi ligan, orientasi antarmolekul, keadaan kimia, dan relevansi biologis kompleks masih memerlukan evaluasi.

Saat melaporkan analisis, sebutkan versi model, implementasi atau layanan, tanggal penggunaan, dan jenis input. Jangan memperlakukan semua keluaran bernama “AlphaFold” seolah-olah berasal dari metode dan kemampuan yang identik.

### 7. Membaca kepercayaan model: pLDDT dan PAE

**pLDDT** merupakan skor kepercayaan lokal dengan rentang 0–100. Skor ini berkaitan dengan perkiraan kualitas lingkungan struktural lokal, bukan probabilitas bahwa seluruh struktur benar.

Pedoman pembacaan yang umum adalah:

- **Lebih dari 90:** kepercayaan lokal sangat tinggi.
- **70–90:** umumnya dapat dipercaya pada tingkat lokal.
- **50–70:** kepercayaan rendah; interpretasi perlu hati-hati.
- **Kurang dari 50:** kepercayaan sangat rendah; dapat berkaitan dengan ketakteraturan intrinsik atau kurangnya informasi.

Batas tersebut adalah pedoman, bukan hukum universal. pLDDT rendah tidak membuktikan ketakteraturan, sedangkan pLDDT tinggi tidak membuktikan bahwa konformasi tersebut sesuai keadaan biologis yang sedang diteliti.

**Predicted Aligned Error** atau PAE memperkirakan kesalahan posisi suatu residu ketika struktur disejajarkan berdasarkan residu lain, biasanya dalam ångström. Matriks ini membantu menilai seberapa yakin model terhadap posisi relatif domain atau rantai.

Dua domain dapat memiliki pLDDT tinggi tetapi PAE antardomain tinggi. Artinya, bentuk internal masing-masing domain mungkin meyakinkan, sedangkan orientasi relatifnya masih tidak pasti; PAE juga tidak harus simetris.

### 8. Evaluasi struktur dan miskonsepsi umum

Jika struktur pembanding tersedia, kesesuaian dapat diperiksa menggunakan RMSD, TM-score, atau lDDT. RMSD sensitif terhadap penyelarasan dan bagian yang dibandingkan, sehingga satu angka saja tidak cukup untuk menilai seluruh model.

Untuk $N$ pasangan atom yang bersesuaian setelah superposisi, RMSD dihitung sebagai:

$$
\mathrm{RMSD}=
\sqrt{\frac{1}{N}\sum_{i=1}^{N}
\left\|\mathbf{x}_i-\mathbf{y}_i\right\|^2}
$$

Tanpa struktur pembanding, periksa kepercayaan prediksi, geometri stereokimia, benturan atom, serta konsistensi dengan anotasi dan eksperimen. Geometri yang baik diperlukan, tetapi tidak membuktikan lipatan atau fungsi yang benar.

**Miskonsepsi umum:** “pLDDT 95 berarti struktur memiliki peluang 95% untuk benar.”

**Koreksi:** pLDDT bukan persentase probabilitas kebenaran dan bukan p-value. Skor ini menilai kepercayaan lokal menurut model; tidak secara langsung memvalidasi fungsi, orientasi domain, atau keadaan aktif protein.

<a id="materi-3"></a>

## Tabel dan Diagram

| Informasi | Pertanyaan yang dijawab | Batas interpretasi |
|---|---|---|
| Sekuens FASTA | Protein mana yang dimodelkan? | Harus memeriksa isoform dan cakupan sekuens |
| MSA | Informasi evolusi apa yang tersedia? | Penyelarasan salah dapat menyesatkan |
| Templat | Adakah struktur terkait yang membantu? | Templat dapat mewakili keadaan biologis berbeda |
| pLDDT | Seberapa meyakinkan struktur lokal? | Bukan bukti fungsi atau keakuratan global |
| PAE | Seberapa pasti posisi relatif bagian struktur? | Bukan pengukuran langsung dinamika |
| RMSD | Seberapa berbeda koordinat dari pembanding? | Bergantung pada pasangan atom dan superposisi |
| Validasi eksperimen | Apakah hipotesis sesuai pengukuran? | Kesimpulan bergantung pada jenis eksperimen |

```mermaid
flowchart TD
    A["Sekuen target"] --> B["Periksa identitas dan cakupan"]
    B --> C["Cari homolog dan templat"]
    C --> D["Prediksi struktur"]
    D --> E["Periksa pLDDT dan PAE"]
    E --> F["Periksa geometri dan anotasi"]
    F --> G["Susun hipotesis biologis"]
    G --> H["Rancang validasi eksperimen"]
    H --> I["Perbarui interpretasi"]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, mulai dari penentuan sekuens hingga pembaruan interpretasi berdasarkan eksperimen. Setiap simpul menunjukkan tahap analisis, bukan komponen jaringan saraf. Diagram menyederhanakan proses nyata yang dapat berulang; pencarian homolog dan penggunaan templat juga bergantung pada metode yang dipilih.

<a id="materi-4"></a>

## Contoh Konkret

### Kasus: kandidat enzim dengan dua domain

Contoh berikut bersifat hipotetis, bukan hasil pengukuran protein tertentu. Kita memiliki protein bakteri sepanjang 240 residu yang diduga merupakan enzim berdasarkan anotasi homolog.

**Input:** sekuens FASTA yang telah diverifikasi, anotasi UniProt jika tersedia, serta keluaran prediksi berupa struktur dan data kepercayaan. Tujuannya adalah menilai apakah model cukup mendukung pemilihan residu untuk mutagenesis.

### Langkah analisis

1. **Periksa sekuens.** Pastikan identitas protein, organisme, panjang, dan kelengkapannya. Catat apakah ada peptida sinyal, segmen transmembran, atau bagian yang sengaja dipotong.
2. **Cari konteks biologis.** Gunakan homolog dan profil domain untuk menilai dugaan fungsi. Periksa apakah residu yang diduga penting terkonservasi.
3. **Jalankan atau ambil prediksi.** Simpan struktur, pLDDT, PAE, versi metode, dan parameter penting. Jika memakai model basis data, cocokkan sekuens model dengan sekuens target.
4. **Evaluasi lokal dan antardomain.** Periksa domain, penghubung antardomain, ujung rantai, dan residu kandidat situs aktif.
5. **Bandingkan dengan bukti lain.** Tinjau struktur homolog, kebutuhan kofaktor, lokasi seluler, serta kemungkinan oligomerisasi.

### Potongan kode: merangkum pLDDT

Pada berkas PDB keluaran AlphaFold 2 tertentu, pLDDT disimpan dalam kolom yang biasanya digunakan untuk faktor B. Kode berikut menggunakan Biopython dan hanya mengambil satu nilai per residu melalui atom karbon alfa.

```python
from Bio.PDB import PDBParser

# Gunakan hanya jika dokumentasi file menyatakan kolom B berisi pLDDT.
structure = PDBParser(QUIET=True).get_structure("model", "model.pdb")
model = structure[0]

scores = []
for chain in model:
    for residue in chain:
        if residue.id[0] == " " and "CA" in residue:
            score = residue["CA"].get_bfactor()
            scores.append(score)
            if score < 70:
                print(chain.id, residue.id[1], round(score, 1))

if scores:
    print("Jumlah residu:", len(scores))
    print("Rata-rata pLDDT:", round(sum(scores) / len(scores), 1))
```

Jangan menerapkan asumsi ini pada PDB eksperimental: faktor B eksperimental bukan pLDDT. Rata-rata pLDDT juga dapat menyembunyikan penghubung atau situs penting yang berkualitas rendah, sehingga pemeriksaan per residu tetap diperlukan.

### Hasil dan interpretasi biologis

Misalkan kedua domain menunjukkan pLDDT tinggi, penghubungnya rendah, dan PAE antardomain tinggi. Hasil ini mendukung penggunaan bentuk lokal domain sebagai dasar hipotesis, tetapi belum mendukung kesimpulan kuat mengenai orientasi kedua domain.

Jika kandidat situs aktif berada pada satu domain yang meyakinkan dan residunya terkonservasi, mutagenesis dapat diprioritaskan di sana. Sebaliknya, kantong yang hanya terbentuk akibat pertemuan dua domain perlu diperlakukan lebih hati-hati karena orientasi antardomain belum pasti.

Penurunan aktivitas mutan tidak otomatis membuktikan peran katalitik: mutasi juga dapat mengganggu pelipatan atau kestabilan. Karena itu, uji aktivitas sebaiknya disertai kontrol ekspresi, kelarutan, atau kestabilan protein yang sesuai.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Integrasi sekuens, basis data, dan struktur

FASTA menjadi titik awal prediksi, sedangkan UniProt membantu menghubungkan sekuens dengan fungsi dan anotasi. PDB menyediakan struktur pembanding, dan Ensembl dapat membantu menelusuri transkrip atau isoform untuk organisme yang dicakupnya.

Keterampilan SQL berguna untuk menghubungkan tabel protein, model struktur, skor kepercayaan, dan hasil eksperimen. Gunakan pengenal yang konsisten serta pemetaan penomoran residu, terutama jika model berasal dari konstruk terpotong atau isoform berbeda.

### Statistik dan reproduktibilitas

Statistik dengan R dapat digunakan untuk merangkum kepercayaan per domain atau membandingkan kelompok protein. Namun, pLDDT bukan p-value, dan residu bertetangga bukan pengamatan independen yang boleh diperlakukan sembarangan dalam uji statistik.

Untuk reproduktibilitas, simpan sekuens input, checksum berkas, versi perangkat lunak, konfigurasi, tanggal basis data, dan seed jika relevan. Simpan pula keluaran kepercayaan: berkas koordinat saja tidak cukup untuk merekonstruksi seluruh dasar interpretasi.

<a id="materi-6"></a>

## Ringkasan

- Prediksi struktur menghasilkan model yang berguna untuk menyusun hipotesis, bukan pengganti otomatis eksperimen.
- AlphaFold memanfaatkan pola yang dipelajari dari data struktur dan informasi input; hasilnya bukan simulasi lengkap pelipatan protein.
- pLDDT menilai kepercayaan lokal, sedangkan PAE membantu menilai kepastian posisi relatif bagian struktur.
- Model harus dibaca bersama identitas sekuens, anotasi domain, geometri, keadaan biologis, dan bukti independen.
- Pelaporan metode serta keterbatasan merupakan bagian penting analisis, bukan sekadar pelengkap.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan pemodelan homologi, threading, dan prediksi berbasis pembelajaran mendalam. Mengapa ketersediaan templat yang baik tetap berguna?
2. Sebuah protein memiliki dua domain dengan pLDDT tinggi, tetapi PAE antardomain tinggi. Kesimpulan apa yang dapat dan tidak dapat dibuat?
3. Mengapa pLDDT rendah pada ujung rantai tidak cukup untuk membuktikan adanya daerah tidak teratur secara intrinsik? Sebutkan dua penjelasan alternatif.
4. Anda ingin memilih residu untuk mutagenesis berdasarkan struktur prediksi. Uraikan informasi tambahan dan kontrol eksperimen yang diperlukan agar perubahan aktivitas tidak salah ditafsirkan.
5. Rancang skema tabel SQL sederhana untuk menyimpan identitas protein, versi model, dan kepercayaan per residu. Jelaskan cara menangani beberapa isoform dan beberapa prediksi untuk protein yang sama.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Jumper dan kolega, “Highly accurate protein structure prediction with AlphaFold,” Nature, 2021.** Bacaan utama untuk prinsip dan evaluasi AlphaFold 2.
- **Abramson dan kolega, “Accurate structure prediction of biomolecular interactions with AlphaFold 3,” Nature, 2024.** Pengenalan cakupan dan pendekatan AlphaFold 3.
- **AlphaFold Protein Structure Database, dokumentasi dan panduan kepercayaan model.** Berguna untuk memahami pLDDT, PAE, dan penggunaan model basis data.
- **RCSB PDB dan PDB-101.** Materi pengantar struktur makromolekul, metode eksperimen, dan pembacaan model struktur.
- **UniProt, dokumentasi anotasi protein.** Pendamping untuk memeriksa fungsi, domain, isoform, dan fitur sekuens.
- **Branden dan Tooze, *Introduction to Protein Structure*.** Dasar lipatan, domain, dan hubungan struktur–fungsi protein.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Bioinformatics/10-Protein-Structure-Prediction/main.py`

<details><summary>Contoh output</summary>

```text
pLDDT, skala 0–100 ---
Rerata seluruh rantai: 82.5
Rerata global dapat menyembunyikan wilayah berkepercayaan rendah.
Bagian A     | residu  1–10 | rerata  94.0 | sangat tinggi
Penghubung   | residu 11–16 | rerata  47.5 | sangat rendah
Bagian B     | residu 17–26 | rerata  92.0 | sangat tinggi

Residu penghubung secara individual:
  11 G: pLDDT=45.0 (sangat rendah)
  12 S: pLDDT=46.5 (sangat rendah)
  13 G: pLDDT=48.0 (sangat rendah)
  14 S: pLDDT=49.5 (sangat rendah)
  15 G: pLDDT=51.0 (rendah)
  16 S: pLDDT=45.0 (sangat rendah)

--- Kepercayaan posisi relatif: PAE, satuan Å ---
Rerata PAE di dalam A: 2.55 Å
Rerata PAE di dalam B: 2.55 Å
Rerata PAE antara A dan B: 17.60 Å
Interpretasi contoh: A dan B memiliki kepercayaan lokal tinggi,
tetapi posisi/orientasi relatif keduanya lebih tidak pasti.
PAE bukan jarak antarresidu atau ukuran kekuatan interaksi.
PAE(i, j) memperkirakan kesalahan posisi residu i ketika struktur
diselaraskan pada residu j; PAE nyata tidak harus simetris.

--- Dari sekuens ke struktur dan fungsi ---
Primer: urutan residu; sekunder: heliks/lembar; tersier: bentuk
satu rantai; kuartener: organisasi beberapa subunit.
Bentuk membantu menjelaskan pengikatan dan katalisis, tetapi protein
bersifat dinamis serta dipengaruhi pH, ligan, membran, dan pasangan.

--- Pendekatan prediksi ---
Homologi    : memakai templat homolog dan penyelarasan sekuens.
Threading   : menilai kecocokan sekuens dengan lipatan yang dikenal.
Berbasis fisika: mencari konformasi memakai fungsi energi.
Deep learning : belajar hubungan sekuens, evolusi, dan geometri.
Tanpa templat dekat tidak berarti tanpa pengetahuan hasil pelatihan.

--- AlphaFold 2 dibanding AlphaFold 3 ---
AF2: terutama struktur protein; mengolah sekuens, informasi evolusi
dari MSA, dan templat bila tersedia. Representasi residu/pasangan
diperbarui dan prediksi disempurnakan melalui recycling.
AF3: cakupan meluas ke kompleks protein, asam nukleat, ligan,
ion, dan modifikasi tertentu; menggunakan pendekatan difusi
untuk menghasilkan koordinat. Bukan simulasi dinamika sel.

--- Batas interpretasi ---
* pLDDT bukan persentase peluang bahwa model benar.
* pLDDT rendah dapat mencerminkan fleksibilitas, ketakteraturan,
  kurangnya konteks biologis, atau keterbatasan pemodelan.
* pLDDT tinggi tidak membuktikan fungsi, interaksi, atau keadaan aktif.
* Struktur prediksi berbeda asalnya dari struktur eksperimental.
  Struktur eksperimental pun memiliki ketidakpastian.
* PDB terutama mengarsipkan struktur berbasi
```

</details>
