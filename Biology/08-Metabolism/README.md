<a id="top"></a>

# Metabolisme Seluler (Glikolisis & Respirasi)

[Beranda](../../README.md) · [← Enzim](../07-Enzyme/README.md) · [Evolusi →](../09-Evolution/README.md)

> **Inti bab:** Telusuri karbon, elektron, dan ATP secara terpisah untuk memahami hubungan respirasi dan fermentasi.

<details>
<summary>Daftar isi</summary>

- [Gambaran dan Cara Belajar](#bagian-1)
- [Tujuan Pembelajaran](#bagian-2)
- [Konsep Utama](#bagian-3)
  - [1. Metabolisme: menghubungkan materi, energi, dan kerja sel](#konsep-1)
  - [2. Reaksi redoks dan pembawa elektron](#konsep-2)
  - [3. Glikolisis: dari glukosa menjadi piruvat](#konsep-3)
  - [4. Nasib piruvat: oksidasi atau fermentasi](#konsep-4)
  - [5. Siklus asam sitrat: pusat oksidasi dan penyedia bahan biosintesis](#konsep-5)
  - [6. Rantai transpor elektron dan kemiosmosis](#konsep-6)
  - [7. Hasil ATP dan perbedaan jenis respirasi](#konsep-7)
- [Ringkasan Konsep](#bagian-4)
- [Contoh Konkret](#bagian-5)
- [Hubungan dengan Bioinformatika](#bagian-6)
- [Ringkasan](#bagian-7)
- [Pertanyaan Latihan](#bagian-8)
- [Bacaan Lanjutan](#bagian-9)

</details>

<a id="bagian-1"></a>

## Gambaran dan Cara Belajar

Telusuri karbon, elektron, dan ATP dari glukosa hingga respirasi atau fermentasi. Gunakan tabel hasil per glukosa bersama diagram jalur; bedakan kapasitas metabolik yang diprediksi dari fluks yang diukur.

<a id="bagian-2"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menjelaskan hubungan antara katabolisme, transfer elektron, pembentukan gradien proton, dan sintesis ATP.
- Menguraikan tahapan glikolisis, oksidasi piruvat, siklus asam sitrat, serta fosforilasi oksidatif.
- Menelusuri perubahan karbon dan pembawa elektron selama pemecahan satu molekul glukosa.
- Membedakan respirasi aerob, respirasi anaerob, dan fermentasi.
- Menghubungkan data gen, protein, dan metabolit dengan analisis jalur metabolisme secara kritis.

<a id="bagian-3"></a>

## Konsep Utama

<a id="konsep-1"></a>

### 1. Metabolisme: menghubungkan materi, energi, dan kerja sel

**Metabolisme** adalah keseluruhan reaksi kimia dalam sel. Reaksi tersebut membentuk jaringan yang saling terhubung, bukan sekadar daftar jalur terpisah.

- **Katabolisme** memecah molekul menjadi komponen lebih sederhana dan menyediakan energi serta bahan antara.
- **Anabolisme** menyusun molekul kompleks, seperti protein dan asam nukleat, dengan menggunakan energi dan bahan baku.

Glukosa merupakan salah satu sumber energi penting, tetapi bukan satu-satunya. Asam lemak dan beberapa asam amino juga dapat masuk ke jalur metabolisme energi.

Sel tidak langsung mengubah seluruh energi glukosa menjadi ATP dalam satu reaksi. Energi dilepaskan bertahap dan sebagian ditangkap melalui **ATP**, **NADH**, serta pembawa elektron lainnya. Sebagian energi juga terlepas sebagai panas.

ATP menghubungkan reaksi penghasil energi dengan proses yang memerlukan energi, misalnya transport aktif dan biosintesis. Hidrolisis ATP memiliki perubahan energi bebas yang menguntungkan dalam kondisi seluler. Namun, ungkapan “energi dilepaskan karena ikatan ATP diputus” kurang tepat: pemutusan ikatan memerlukan energi, sedangkan keuntungan energi bersih berasal dari keseluruhan perubahan reaktan menjadi produk yang lebih stabil.

Seperti telah dipelajari pada topik enzim, enzim mempercepat reaksi dengan menurunkan energi aktivasi, tetapi **tidak mengubah perubahan energi bebas atau posisi kesetimbangan reaksi**.

<a id="konsep-2"></a>

### 2. Reaksi redoks dan pembawa elektron

Pemecahan glukosa melibatkan reaksi **oksidasi–reduksi**, disingkat redoks:

- **Oksidasi:** pelepasan elektron.
- **Reduksi:** penerimaan elektron.

Ketika senyawa karbon dioksidasi, elektronnya dapat dipindahkan ke pembawa seperti NAD⁺:

**NAD⁺ + 2 elektron + H⁺ → NADH**

NADH kemudian dapat menyumbangkan elektron ke sistem lain dan kembali menjadi NAD⁺. FAD juga berperan sebagai pembawa elektron, tetapi dalam banyak enzim FAD terikat erat pada protein, tidak bergerak bebas seperti NAD⁺.

Hal pentingnya adalah bahwa **NADH bukan ATP**. NADH menyimpan daya reduksi yang dapat digunakan untuk mendukung produksi ATP melalui rantai transpor elektron.

Pada respirasi aerob, aliran elektron akhirnya menuju oksigen. Secara keseluruhan, oksidasi sempurna glukosa dapat ditulis:

**C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O**

Persamaan ini merangkum banyak reaksi dan tidak memperlihatkan seluruh zat antara maupun tahapan pembentukan ATP.

<a id="konsep-3"></a>

### 3. Glikolisis: dari glukosa menjadi piruvat

**Glikolisis** berlangsung di sitosol dan mengubah satu glukosa berkarbon enam menjadi dua piruvat, masing-masing berkarbon tiga. Jalur ini terdiri atas sepuluh reaksi enzimatik dan tidak menggunakan oksigen secara langsung.

Glikolisis memiliki dua fase utama:

1. **Fase investasi energi:** dua ATP digunakan untuk memfosforilasi senyawa antara.
2. **Fase penghasilan energi:** terbentuk empat ATP dan dua NADH.

Hasil bersih per glukosa adalah:

- 2 piruvat;
- 2 ATP bersih;
- 2 NADH.

ATP pada glikolisis terbentuk melalui **fosforilasi tingkat substrat**, yaitu pemindahan langsung gugus fosfat dari zat antara berenergi tinggi ke ADP. Mekanisme ini berbeda dari sintesis ATP yang digerakkan gradien proton.

Tiga enzim penting dalam pengaturan glikolisis adalah:

- **Heksokinase**, atau glukokinase pada jaringan tertentu: memfosforilasi glukosa.
- **Fosfofruktokinase-1 atau PFK-1:** mengubah fruktosa-6-fosfat menjadi fruktosa-1,6-bisfosfat.
- **Piruvat kinase:** menghasilkan piruvat dan ATP dari fosfoenolpiruvat.

PFK-1 merupakan titik kendali utama. Pada banyak jaringan mamalia, ATP tinggi menekan aktivitasnya, sedangkan AMP menandakan kebutuhan energi dan mendorong aktivitasnya. Pengaturan rinci bergantung pada jaringan dan kondisi fisiologis.

Glikolisis tidak menghasilkan CO₂. Keenam atom karbon glukosa masih terdapat dalam dua piruvat.

<a id="konsep-4"></a>

### 4. Nasib piruvat: oksidasi atau fermentasi

Nasib piruvat bergantung pada organisme, jenis sel, ketersediaan oksigen, serta kapasitas metabolisme.

Dalam sel eukariotik yang melakukan respirasi aerob, piruvat masuk ke mitokondria dan diubah oleh **kompleks piruvat dehidrogenase**:

**Piruvat + CoA + NAD⁺ → asetil-KoA + CO₂ + NADH + H⁺**

Setiap piruvat menghasilkan satu asetil-KoA berkarbon dua. Karena satu glukosa menghasilkan dua piruvat, tahap ini menghasilkan dua asetil-KoA, dua CO₂, dan dua NADH.

Reaksi tersebut merupakan penghubung utama antara glikolisis dan siklus asam sitrat. Pada sel hewan, konversi piruvat menjadi asetil-KoA secara fisiologis tidak dapat dibalik melalui reaksi yang sama.

Jika oksidasi NADH melalui rantai transpor elektron tidak memadai, sel tertentu menggunakan **fermentasi** untuk meregenerasi NAD⁺:

- **Fermentasi laktat:** piruvat direduksi menjadi laktat, misalnya pada eritrosit dan otot dalam kondisi tertentu.
- **Fermentasi alkohol:** piruvat diubah menjadi asetaldehida dan CO₂, lalu asetaldehida direduksi menjadi etanol, misalnya pada ragi.

Fungsi utama fermentasi adalah **menyediakan kembali NAD⁺ agar glikolisis berlanjut**, bukan menghasilkan banyak ATP tambahan. Pada kedua contoh tersebut, hasil ATP bersih dari pemecahan glukosa tetap dua ATP, berasal dari glikolisis.

Fermentasi juga tidak selalu berarti lingkungan sama sekali tanpa oksigen; pada beberapa sel, fermentasi berlangsung meskipun oksigen tersedia.

<a id="konsep-5"></a>

### 5. Siklus asam sitrat: pusat oksidasi dan penyedia bahan biosintesis

**Siklus asam sitrat**, juga disebut siklus Krebs atau siklus TCA, berlangsung terutama di matriks mitokondria pada eukariota. Salah satu enzimnya, suksinat dehidrogenase, berada pada membran dalam mitokondria.

Asetil-KoA menyumbangkan gugus asetil berkarbon dua yang bergabung dengan oksaloasetat berkarbon empat, membentuk sitrat berkarbon enam. Melalui serangkaian reaksi, oksaloasetat dibentuk kembali.

Per asetil-KoA, hasil utamanya adalah:

- 3 NADH;
- 1 ekuivalen FADH₂;
- 1 GTP atau ATP, bergantung pada enzim dan organisme;
- 2 CO₂.

Karena ada dua asetil-KoA per glukosa, hasil tersebut dikalikan dua. GTP dapat digunakan untuk membentuk ATP sehingga biasanya dihitung sebagai satu ekuivalen ATP.

Penyebutan FADH₂ di sini merupakan pencatatan ekuivalen reduksi: pada reaksi suksinat dehidrogenase, FAD terikat pada enzim dan elektronnya diteruskan menuju ubikuinon.

Dua CO₂ yang dilepaskan pada putaran pertama tidak harus berasal dari dua karbon asetil yang baru masuk. Penelusuran atom karbon memerlukan perhatian pada susunan zat antara dan putaran siklus berikutnya.

Siklus ini bersifat **amfibolik**: berperan dalam katabolisme sekaligus menyediakan bahan untuk anabolisme. Jika zat antara diambil untuk biosintesis, reaksi **anaplerotik**, seperti pembentukan oksaloasetat dari piruvat, membantu mengisi kembali persediaannya.

<a id="konsep-6"></a>

### 6. Rantai transpor elektron dan kemiosmosis

Pada eukariota, **rantai transpor elektron** berada pada membran dalam mitokondria. Komponen utamanya mencakup kompleks I–IV, ubikuinon, dan sitokrom c.

Aliran elektron secara sederhana:

- NADH menyumbangkan elektron melalui kompleks I.
- Elektron dari suksinat masuk melalui kompleks II.
- Elektron diteruskan melalui ubikuinon, kompleks III, sitokrom c, dan kompleks IV.
- Pada kompleks IV, oksigen menerima elektron dan bersama proton membentuk air.

Kompleks I, III, dan IV menggunakan energi transfer elektron untuk memompa proton dari matriks ke ruang antarmembran. **Kompleks II tidak memompa proton.**

Akibatnya terbentuk **gaya gerak proton**, yang mencakup perbedaan konsentrasi proton dan potensial listrik. Proton kemudian mengalir kembali ke matriks melalui **ATP sintase**, yang menggabungkan ADP dan fosfat anorganik menjadi ATP.

Model penghubungan gradien proton dengan sintesis ATP ini disebut **kemiosmosis**. Keseluruhan pembentukan ATP yang bergantung pada oksidasi pembawa elektron disebut **fosforilasi oksidatif**.

Oksigen tidak digunakan langsung dalam glikolisis atau siklus asam sitrat. Namun, tanpa penerima elektron akhir yang sesuai, regenerasi NAD⁺ dan pembawa teroksidasi lain terganggu sehingga jalur oksidatif ikut terhambat.

<a id="konsep-7"></a>

### 7. Hasil ATP dan perbedaan jenis respirasi

Oksidasi satu glukosa melalui glikolisis, oksidasi piruvat, dan siklus asam sitrat menghasilkan total:

- 10 NADH;
- 2 ekuivalen FADH₂;
- 4 ekuivalen ATP melalui fosforilasi tingkat substrat.

Untuk sel eukariotik, hasil total sering diperkirakan **sekitar 30–32 ATP per glukosa**. Ini bukan nilai mutlak. Perkiraan tersebut dipengaruhi sistem pengangkut elektron NADH sitosolik, kebocoran proton, kebutuhan transport membran, dan kondisi sel.

NADH sitosolik tidak langsung menembus membran dalam mitokondria; elektronnya dipindahkan melalui sistem *shuttle*. Karena itu, jangan menghafal satu angka hasil ATP sebagai nilai universal.

**Respirasi anaerob berbeda dari fermentasi.** Respirasi anaerob menggunakan rantai transpor elektron, tetapi penerima elektron akhirnya bukan oksigen, misalnya nitrat atau sulfat pada mikroorganisme tertentu. Fermentasi tidak menggunakan rantai transpor elektron untuk proses regenerasi NAD⁺ tersebut.

Bakteri dan arkea tidak memiliki mitokondria; rantai respirasi mereka berada pada membran sel atau sistem membran terkait.

<a id="bagian-4"></a>

## Ringkasan Konsep

**Ringkasan per satu molekul glukosa pada respirasi aerob eukariotik:**

| Tahap | Lokasi utama | Produk karbon utama | NADH | Ekuivalen FADH₂ | ATP/GTP langsung |
|---|---|---|---:|---:|---:|
| Glikolisis | Sitosol | 2 piruvat | 2 | 0 | 2 ATP bersih |
| Oksidasi piruvat | Matriks mitokondria | 2 asetil-KoA + 2 CO₂ | 2 | 0 | 0 |
| Siklus asam sitrat, dua putaran | Terutama matriks mitokondria | 4 CO₂; oksaloasetat diregenerasi | 6 | 2 | 2 GTP/ATP |
| Fosforilasi oksidatif | Membran dalam mitokondria | Tidak menghasilkan CO₂ | Mengoksidasi NADH | Mengoksidasi pembawa tereduksi | Sekitar 26–28 ATP |

ATP pada baris terakhir berasal dari pemanfaatan pembawa elektron yang dihasilkan sebelumnya, bukan dari pembentukan NADH baru.

```mermaid
flowchart TD
    G["Glukosa"] -->|Glikolisis| P["2 piruvat"]
    G -->|Hasil glikolisis| N["2 ATP bersih dan 2 NADH"]
    P --> F["Laktat atau etanol dan CO₂, bergantung jalur"]
    F --> R["Regenerasi NAD⁺ melalui fermentasi"]
    R -.->|Memungkinkan glikolisis berlanjut| G
    P -->|Oksidasi piruvat: 2 CO₂ dan 2 NADH| A["2 asetil-KoA"]
    A --> T["Siklus asam sitrat: 4 CO₂, 6 NADH, 2 ekuivalen FADH₂, 2 GTP/ATP"]
    N -->|Elektron dari NADH via shuttle| E["Rantai transpor elektron"]
    A -.->|NADH dari oksidasi piruvat| E
    T -->|Pembawa elektron tereduksi| E
    E --> O["O₂ direduksi menjadi H₂O"]
    E --> H["Gradien proton"]
    H -->|ATP sintase| ATP["ATP melalui fosforilasi oksidatif"]
```

<a id="bagian-5"></a>

## Contoh Konkret

**1. Eritrosit manusia**

Eritrosit matang tidak memiliki mitokondria. Karena itu, sel ini memperoleh ATP terutama melalui glikolisis dan mereduksi piruvat menjadi laktat untuk meregenerasi NAD⁺. Contoh ini menunjukkan bahwa keberadaan oksigen saja tidak cukup untuk memungkinkan respirasi mitokondrial.

**2. Otot saat aktivitas intensitas tinggi**

Ketika kebutuhan ATP meningkat cepat, laju glikolisis dapat melampaui kapasitas oksidasi piruvat. Pembentukan laktat membantu mempertahankan NAD⁺. Laktat bukan sekadar limbah: molekul ini dapat digunakan sebagai bahan bakar oleh jaringan lain atau sebagai bahan pembentukan glukosa di hati. Laktat juga bukan penyebab langsung nyeri otot tertunda.

**3. Penghambatan respirasi oleh sianida**

Sianida menghambat sitokrom c oksidase pada kompleks IV. Transfer elektron menuju oksigen terganggu, pembentukan gradien proton menurun, dan produksi ATP melalui fosforilasi oksidatif merosot. Contoh ini memperlihatkan keterkaitan antara transfer elektron, gradien proton, dan suplai energi sel.

<a id="bagian-6"></a>

## Hubungan dengan Bioinformatika

Bioinformatika membantu menghubungkan informasi molekuler dengan kemampuan metabolisme organisme.

**Anotasi gen dan protein.** Sekuens genom dapat diperiksa untuk mencari gen pengode enzim glikolisis atau respirasi. NCBI dan UniProt menyediakan informasi sekuens serta anotasi fungsi. Namun, kemiripan sekuens saja belum selalu cukup untuk menetapkan fungsi spesifik.

**Rekonstruksi jalur.** Anotasi enzim dapat dipetakan ke jaringan reaksi untuk memperkirakan kemampuan metabolisme. Jalur yang tampak tidak lengkap mungkin mencerminkan biologi sebenarnya, tetapi juga dapat disebabkan anotasi yang belum lengkap.

**Integrasi data omik.** Transkriptomik mengukur RNA, proteomik mengukur protein, dan metabolomik mengukur metabolit. Peningkatan RNA suatu enzim tidak otomatis berarti peningkatan **fluks**, yaitu laju aliran metabolit melalui reaksi. Fluks juga bergantung pada substrat, regulasi enzim, dan keadaan energi.

**Analisis fluks metabolik.** Model stoikiometri dan pelacakan isotop, misalnya menggunakan karbon-13, membantu menyelidiki aliran karbon. Prediksi model tetap perlu diuji terhadap data eksperimen.

**Analisis struktur.** Struktur protein dari PDB dapat digunakan untuk mempelajari situs aktif, interaksi inhibitor, atau dampak variasi asam amino pada enzim metabolik.

<a id="bagian-7"></a>

## Ringkasan

- Glikolisis menghasilkan dua piruvat, dua ATP bersih, dan dua NADH per glukosa.
- Oksidasi piruvat dan siklus asam sitrat melepaskan karbon sebagai CO₂ serta menghasilkan pembawa elektron tereduksi.
- Rantai transpor elektron membentuk gradien proton yang digunakan ATP sintase.
- Oksigen merupakan penerima elektron akhir pada respirasi aerob.
- Fermentasi mempertahankan glikolisis dengan meregenerasi NAD⁺; respirasi anaerob tetap menggunakan rantai transpor elektron.
- Hasil ATP bergantung pada konteks biologis, dan data gen atau ekspresi tidak langsung menunjukkan fluks metabolik.

<a id="bagian-8"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan fosforilasi tingkat substrat dan fosforilasi oksidatif, beserta lokasi dan contohnya.
2. Telusuri jumlah atom karbon dari satu glukosa hingga oksidasi sempurna. Pada tahap mana CO₂ dilepaskan?
3. Mengapa glikolisis akhirnya dapat terhenti jika NADH tidak dapat dioksidasi kembali menjadi NAD⁺? Bagaimana fermentasi membantu?
4. Prediksi dampak penghambatan kompleks IV terhadap konsumsi oksigen, gradien proton, produksi ATP, dan rasio NADH/NAD⁺.
5. Data transkriptomik menunjukkan peningkatan ekspresi gen glikolisis. Apakah ini membuktikan peningkatan fluks glikolisis? Jelaskan dan usulkan data tambahan yang diperlukan.

<a id="bagian-9"></a>

## Bacaan Lanjutan

- **Lehninger Principles of Biochemistry** — bioenergetika, glikolisis, siklus asam sitrat, dan fosforilasi oksidatif.
- **Molecular Biology of the Cell** — organisasi metabolisme dan konversi energi dalam mitokondria.
- **Campbell Biology** — pengantar respirasi seluler dan fermentasi.
- **NCBI Bookshelf** — buku dan bab mengenai biokimia serta metabolisme sel.
- **UniProt** — anotasi fungsi, lokasi, dan karakteristik protein metabolik.
- **Protein Data Bank (PDB)** — struktur tiga dimensi enzim dan kompleks protein.

---

[↑ Atas](#top) · [Beranda](../../README.md) · [← Enzim](../07-Enzyme/README.md) · [Evolusi →](../09-Evolution/README.md)
