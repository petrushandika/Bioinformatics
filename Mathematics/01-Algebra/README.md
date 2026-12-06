# Aljabar Dasar untuk Bioinformatika

[Halaman utama](../../README.md) · [Statistics →](../02-Statistics/README.md)

Dari jumlah basa hingga pengenceran DNA, aljabar membantu mengubah pertanyaan biologis menjadi perhitungan yang dapat diperiksa. Bab ini menghubungkan simbol, satuan, fungsi, dan rasio dengan contoh Python.

**Bekal awal:** Operasi hitung dasar dan pembagian pecahan.

**Target praktik:** Hitung GC dan volume pengenceran, lalu jelaskan domain serta satuan hasilnya.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Mengapa Aljabar Diperlukan?](#materi-1-mengapa-aljabar-diperlukan)
  - [2. Variabel, Konstanta, Ekspresi, dan Persamaan](#materi-2-variabel-konstanta-ekspresi-dan-persamaan)
  - [3. Operasi Aljabar dan Penyederhanaan](#materi-3-operasi-aljabar-dan-penyederhanaan)
  - [4. Persamaan Linear dan Pengubahan Rumus](#materi-4-persamaan-linear-dan-pengubahan-rumus)
  - [5. Fungsi dan Model Matematis](#materi-5-fungsi-dan-model-matematis)
  - [6. Pangkat, Pertumbuhan Eksponensial, dan Logaritma](#materi-6-pangkat-pertumbuhan-eksponensial-dan-logaritma)
  - [7. Vektor dan Matriks](#materi-7-vektor-dan-matriks)
- [Tabel dan Diagram](#materi-tabel-dan-diagram)
- [Contoh Konkret](#materi-contoh-konkret)
- [Hubungan dengan Bioinformatika](#materi-hubungan-dengan-bioinformatika)
- [Ringkasan](#materi-ringkasan)
- [Pertanyaan Latihan](#materi-pertanyaan-latihan)
- [Bacaan Lanjutan](#materi-bacaan-lanjutan)
- [Contoh Kode](#materi-contoh-kode)

</details>

<a id="materi-tujuan-pembelajaran"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa diharapkan mampu:

- Menggunakan variabel, konstanta, ekspresi, dan persamaan untuk menyatakan masalah biologis secara matematis.
- Menyederhanakan ekspresi serta menyelesaikan persamaan linear dan sistem persamaan sederhana.
- Menjelaskan fungsi, pangkat, dan logaritma dalam pengolahan data biologis.
- Menggunakan vektor dan matriks untuk merepresentasikan data bioinformatika.
- Menerapkan operasi aljabar melalui Python dengan memperhatikan satuan, batas domain, dan interpretasi biologis.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-mengapa-aljabar-diperlukan"></a>

### 1. Mengapa Aljabar Diperlukan?

Aljabar adalah bahasa untuk menyatakan hubungan antarkuantitas. Dalam bioinformatika, kuantitas tersebut dapat berupa panjang sekuens, jumlah nukleotida, konsentrasi DNA, jumlah pembacaan sekuensing (*reads*), atau tingkat ekspresi gen.

Misalnya, kandungan GC suatu sekuens dihitung sebagai:

$$
\mathrm{GC}(\%)=\frac{n_G+n_C}{L}\times 100
$$

Di sini, $n_G$ dan $n_C$ adalah jumlah basa G dan C, sedangkan $L$ adalah panjang sekuens. Rumus ini memungkinkan perhitungan yang sama digunakan untuk banyak sekuens dengan nilai berbeda.

Aljabar membantu kita memisahkan tiga hal:

1. **Data**, yaitu nilai yang diamati.
2. **Model**, yaitu hubungan matematis yang digunakan.
3. **Interpretasi**, yaitu makna hasil dalam konteks biologis.

> [!IMPORTANT]
> Hasil hitungan yang benar belum tentu memiliki interpretasi biologis yang benar. Definisi variabel dan asumsi model harus selalu diperiksa.

<a id="materi-2-variabel-konstanta-ekspresi-dan-persamaan"></a>

### 2. Variabel, Konstanta, Ekspresi, dan Persamaan

**Variabel** adalah simbol yang mewakili nilai yang dapat berubah. **Konstanta** adalah nilai yang diperlakukan tetap dalam suatu perhitungan. **Koefisien** adalah faktor pengali suatu variabel.

Pada ekspresi:

$$
y=3x+2
$$

$x$ adalah variabel masukan, $y$ adalah variabel keluaran, $3$ adalah koefisien, dan $2$ adalah konstanta penambah.

**Ekspresi** seperti $3x+2$ menyatakan suatu perhitungan. **Persamaan** seperti $3x+2=14$ menyatakan bahwa dua ekspresi bernilai sama.

Dalam model biologis, huruf yang dianggap konstanta pada satu analisis dapat menjadi variabel pada analisis lain. Contohnya, panjang gen dapat dianggap tetap ketika membandingkan sampel untuk gen yang sama, tetapi berbeda ketika membandingkan banyak gen.

Nama variabel sebaiknya jelas. Dalam Python, `panjang_sekuens` lebih informatif daripada `x` ketika program mulai kompleks.

Perhatikan pula satuan. Jika konsentrasi dinyatakan dalam $\mathrm{ng}/\mu\mathrm{L}$ dan volume dalam $\mu\mathrm{L}$, maka:

$$
m=C\times V
$$

menghasilkan massa $m$ dalam ng. Menjumlahkan besaran dengan satuan tidak sejenis, misalnya massa dan volume, tidak memiliki makna fisik langsung.

<a id="materi-3-operasi-aljabar-dan-penyederhanaan"></a>

### 3. Operasi Aljabar dan Penyederhanaan

Urutan operasi dasar adalah:

1. Tanda kurung.
2. Pangkat.
3. Perkalian dan pembagian.
4. Penjumlahan dan pengurangan.

Operasi dengan prioritas sama biasanya dikerjakan dari kiri ke kanan. Karena itu:

$$
2+3\times 4=14
$$

sedangkan:

$$
(2+3)\times 4=20
$$

Sifat distributif membantu menyederhanakan ekspresi:

$$
a(b+c)=ab+ac
$$

Contohnya:

$$
2(x+3)+x=2x+6+x=3x+6
$$

Hanya suku sejenis yang dapat langsung digabungkan. Ekspresi $2x+3x$ menjadi $5x$, tetapi $2x+3y$ tidak dapat disederhanakan menjadi $5xy$.

Pecahan juga perlu ditangani hati-hati. Pada:

$$
\frac{ab}{ac}=\frac{b}{c}
$$

pencoretan faktor $a$ hanya sah jika $a\neq 0$, dan penyebut juga mensyaratkan $c\neq 0$. Sebaliknya, suku penjumlahan tidak boleh dicoret begitu saja pada $\frac{a+b}{a}$.

Dalam Python, perkalian harus ditulis dengan `*`, sedangkan pangkat menggunakan `**`, bukan `^`. Operator `^` pada bilangan bulat adalah operasi XOR bit, bukan pemangkatan.

<a id="materi-4-persamaan-linear-dan-pengubahan-rumus"></a>

### 4. Persamaan Linear dan Pengubahan Rumus

Persamaan linear satu variabel memiliki bentuk:

$$
ax+b=c
$$

Jika $a\neq 0$, penyelesaiannya adalah:

$$
x=\frac{c-b}{a}
$$

Prinsip utamanya adalah melakukan operasi yang sama pada kedua ruas agar kesetaraan tetap terjaga.

Misalnya:

$$
4x+6=30
$$

Kurangi kedua ruas dengan $6$, lalu bagi dengan $4$, sehingga diperoleh $x=6$.

Dalam pekerjaan laboratorium, keterampilan yang sama digunakan untuk mengubah susunan rumus pengenceran:

$$
C_1V_1=C_2V_2
$$

Jika yang dicari adalah volume larutan stok:

$$
V_1=\frac{C_2V_2}{C_1}
$$

Rumus ini mengasumsikan jumlah zat terlarut tetap selama pengenceran. Satuan konsentrasi harus konsisten, begitu pula satuan volume.

Persamaan yang tidak diketahui nilainya juga dapat muncul sebagai **sistem persamaan**:

$$
x+y=10
$$

$$
2x+y=14
$$

Dengan mengurangkan persamaan pertama dari persamaan kedua, diperoleh $x=4$, lalu $y=6$.

Sistem persamaan linear dapat memiliki satu solusi, tidak memiliki solusi, atau memiliki banyak solusi. Banyaknya persamaan saja tidak menjamin adanya solusi tunggal; hubungan antarpersamaan juga menentukan.

<a id="materi-5-fungsi-dan-model-matematis"></a>

### 5. Fungsi dan Model Matematis

Fungsi adalah aturan yang menghubungkan setiap masukan yang diperbolehkan dengan tepat satu keluaran. Notasinya:

$$
y=f(x)
$$

Himpunan masukan yang diperbolehkan disebut **domain**. Sebagai contoh, fungsi panjang sekuens menerima sekuens sebagai masukan dan menghasilkan bilangan bulat tidak negatif.

Fungsi linear sederhana berbentuk:

$$
f(x)=ax+b
$$

Parameter $a$ menyatakan perubahan keluaran untuk setiap kenaikan satu unit masukan. Parameter $b$ adalah nilai keluaran ketika $x=0$.

Dalam kalibrasi alat, hubungan sinyal terukur $S$ dan konsentrasi $C$ kadang didekati dengan:

$$
S=aC+b
$$

Namun, pendekatan linear biasanya hanya berlaku pada rentang tertentu. Menggunakan rumus di luar rentang kalibrasi dapat menghasilkan prediksi yang tidak dapat diandalkan.

Di Python, fungsi matematis dapat diwujudkan sebagai fungsi program:

```python
def konsentrasi_dari_sinyal(sinyal, kemiringan, intersep):
    if kemiringan == 0:
        raise ValueError("Kemiringan tidak boleh nol.")
    return (sinyal - intersep) / kemiringan
```

Jika hasilnya negatif, jangan langsung menganggap konsentrasi biologis benar-benar negatif. Periksa sinyal latar, kalibrasi, dan rentang valid model.

<a id="materi-6-pangkat-pertumbuhan-eksponensial-dan-logaritma"></a>

### 6. Pangkat, Pertumbuhan Eksponensial, dan Logaritma

Pangkat menyatakan perkalian berulang. Untuk bilangan bulat positif $n$, $a^n$ berarti mengalikan $a$ sebanyak $n$ kali.

Beberapa aturan penting adalah:

$$
a^m a^n=a^{m+n}
$$

$$
\frac{a^m}{a^n}=a^{m-n}
$$

$$
(a^m)^n=a^{mn}
$$

Aturan pembagian mensyaratkan penyebut tidak nol.

Model eksponensial sederhana dapat menggambarkan amplifikasi:

$$
N_n=N_0(1+E)^n
$$

$N_0$ adalah jumlah awal molekul target, $n$ adalah jumlah siklus, dan $E$ adalah efisiensi amplifikasi sebagai fraksi. Pada kondisi ideal $E=1$, jumlah molekul menjadi dua kali lipat setiap siklus. Pada PCR nyata, efisiensi tidak selalu ideal dan pertumbuhan eksponensial tidak berlangsung tanpa batas.

Logaritma merupakan kebalikan pemangkatan:

$$
\log_b(x)=y \quad \text{berarti} \quad b^y=x
$$

Untuk logaritma real, diperlukan $x>0$, $b>0$, dan $b\neq 1$.

Dalam analisis ekspresi gen, perubahan relatif sering ditulis sebagai:

$$
\mathrm{FC}=\frac{x_{\mathrm{perlakuan}}}{x_{\mathrm{kontrol}}}
$$

$$
\log_2\mathrm{FC}=\log_2\left(
\frac{x_{\mathrm{perlakuan}}}{x_{\mathrm{kontrol}}}
\right)
$$

Nilai $\log_2\mathrm{FC}=1$ berarti peningkatan dua kali lipat, sedangkan $-1$ berarti nilainya menjadi setengah. Nilai $0$ berarti tidak ada perubahan rasio.

Logaritma nol tidak terdefinisi. Penambahan *pseudocount*, misalnya mengganti rasio dengan $(x+1)/(y+1)$, dapat menghindari masalah perhitungan, tetapi mengubah hasil—terutama pada nilai kecil. Itu bukan solusi netral untuk semua analisis.

<a id="materi-7-vektor-dan-matriks"></a>

### 7. Vektor dan Matriks

**Vektor** adalah kumpulan nilai yang memiliki urutan. Misalnya, jumlah reads untuk tiga gen dalam satu sampel:

$$
\mathbf{x}=(120,80,200)
$$

**Matriks** adalah susunan nilai dalam baris dan kolom. Dalam matriks ekspresi, baris dapat mewakili gen dan kolom mewakili sampel.

Jika matriks memiliki $m$ baris dan $n$ kolom, ukurannya adalah $m\times n$. Elemen $x_{ij}$ berada pada baris $i$ dan kolom $j$.

Perkalian skalar diterapkan ke setiap elemen:

$$
2\mathbf{x}=(240,160,400)
$$

Penjumlahan dua vektor dilakukan per posisi dan memerlukan ukuran yang sama. Makna posisi juga harus sama: nilai gen A tidak boleh tanpa sengaja dijumlahkan dengan nilai gen B.

Hal penting bagi pengguna Python: operasi pada `list` tidak selalu sama dengan operasi vektor matematis.

```python
nilai = [120, 80, 200]

diulang = nilai * 2
dikalikan = [2 * x for x in nilai]

print(diulang)     # [120, 80, 200, 120, 80, 200]
print(dikalikan)   # [240, 160, 400]
```

Perkalian matriks juga berbeda dari perkalian per elemen. Perkalian matriks berukuran $m\times n$ dengan matriks $n\times p$ menghasilkan matriks $m\times p$.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

Tabel berikut memperlihatkan hubungan konsep aljabar dengan penggunaannya.

| Konsep | Bentuk dasar | Contoh penggunaan | Hal yang diperiksa |
|---|---|---|---|
| Rasio | $a/b$ | Proporsi basa GC | Penyebut tidak nol |
| Persamaan linear | $ax+b=c$ | Menghitung konsentrasi dari sinyal | Rentang kalibrasi |
| Proporsionalitas | $y=kx$ | Massa dari konsentrasi dan volume | Konsistensi satuan |
| Eksponensial | $N_0(1+E)^n$ | Model amplifikasi ideal | Asumsi efisiensi |
| Logaritma | $\log_2(x)$ | Transformasi perubahan ekspresi | Masukan positif |
| Matriks | $X=(x_{ij})$ | Data gen dan sampel | Urutan label |

Diagram berikut menunjukkan alur penggunaan aljabar, bukan sekadar urutan perhitungan.

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Tentukan variabel"]
    B --> C["Periksa satuan dan domain"]
    C --> D["Pilih model aljabar"]
    D --> E["Hitung dengan Python"]
    E --> F{"Hasil valid?"}
    F -->|Tidak| C
    F -->|Ya| G["Interpretasi biologis"]
    G --> H["Catat asumsi dan batasan"]
```

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

### Menghitung Kandungan GC

Misalkan sebuah sekuens DNA adalah `AGGCTACG`. Terdapat tiga G, dua C, dan delapan basa secara keseluruhan.

$$
\mathrm{GC}(\%)=\frac{3+2}{8}\times 100=62.5\%
$$

Implementasinya:

```python
def gc_persen(sekuens):
    sekuens = sekuens.upper()

    if not sekuens:
        raise ValueError("Sekuens tidak boleh kosong.")
    if set(sekuens) - set("ACGT"):
        raise ValueError("Contoh ini hanya menerima A, C, G, T.")

    jumlah_gc = sekuens.count("G") + sekuens.count("C")
    return 100 * jumlah_gc / len(sekuens)

print(gc_persen("AGGCTACG"))  # 62.5
```

Validasi ini penting karena sekuens nyata dapat mengandung simbol ambigu seperti `N`. Jika simbol tersebut diizinkan, kita harus menentukan apakah penyebut mencakup semua posisi atau hanya basa yang diketahui.

### Pengenceran Larutan DNA

Tersedia stok DNA dengan konsentrasi $100\ \mathrm{ng}/\mu\mathrm{L}$. Kita ingin membuat $50\ \mu\mathrm{L}$ larutan dengan konsentrasi $20\ \mathrm{ng}/\mu\mathrm{L}$.

$$
V_1=\frac{20\times 50}{100}=10\ \mu\mathrm{L}
$$

Dengan asumsi volume dapat dijumlahkan, tambahkan $40\ \mu\mathrm{L}$ pelarut ke $10\ \mu\mathrm{L}$ stok. Pemeriksaan massa memberikan:

$$
100\times 10=20\times 50=1000\ \mathrm{ng}
$$

Kesamaan massa sebelum dan sesudah pengenceran membantu memverifikasi hasil.

### Normalisasi Sederhana dan Perubahan Relatif

Pertimbangkan data hipotetis berikut:

| Gen | Sampel kontrol | Sampel perlakuan |
|---|---:|---:|
| A | 100 | 300 |
| B | 300 | 300 |
| Total reads | 400 | 600 |

Proporsi reads gen A adalah $100/400=0.25$ pada kontrol dan $300/600=0.5$ pada perlakuan. Rasio proporsinya:

$$
\mathrm{FC}_A=\frac{0.5}{0.25}=2
$$

Jadi, $\log_2\mathrm{FC}_A=1$.

```python
from math import log2

kontrol = {"A": 100, "B": 300}
perlakuan = {"A": 300, "B": 300}

total_k = sum(kontrol.values())
total_p = sum(perlakuan.values())

proporsi_k = kontrol["A"] / total_k
proporsi_p = perlakuan["A"] / total_p

print(log2(proporsi_p / proporsi_k))  # 1.0
```

Contoh ini hanya mengajarkan penskalaan berdasarkan total reads. Normalisasi RNA-seq nyata memerlukan perhatian terhadap komposisi pustaka dan rancangan eksperimen. Rasio ini juga tidak membuktikan perubahan jumlah absolut molekul atau signifikansi statistik.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

Aljabar menjadi dasar beberapa pekerjaan utama:

- **Analisis sekuens:** menghitung panjang, proporsi basa, dan skor kecocokan.
- **Analisis ekspresi:** merepresentasikan data sebagai matriks, melakukan penskalaan, serta menghitung perubahan relatif.
- **Analisis laboratorium pendukung:** menghitung pengenceran dan menginterpretasikan kurva kalibrasi.
- **Pemodelan biologis:** menyatakan hubungan linear atau eksponensial dengan asumsi yang eksplisit.
- **Pembelajaran mesin:** mengolah vektor fitur dan matriks data sebelum mempelajari model yang lebih kompleks.

Keterampilan Python yang telah dipelajari mendukung semua kegiatan ini. Dictionary menghubungkan identitas gen dengan nilai, loop memproses banyak sampel, list comprehension melakukan transformasi, dan exception membantu menolak masukan yang tidak valid.

Namun, kode yang berjalan tanpa error belum menjamin modelnya tepat. Pemeriksaan matematis dan biologis tetap diperlukan.

<a id="materi-ringkasan"></a>

## Ringkasan

Aljabar mengubah pertanyaan biologis menjadi hubungan kuantitatif yang dapat dihitung. Variabel mewakili besaran, persamaan menyatakan kesetaraan, dan fungsi memetakan masukan ke keluaran. Pangkat dan logaritma membantu menjelaskan perubahan multiplikatif, sedangkan vektor dan matriks menyediakan struktur untuk data berskala besar.

Kebiasaan terpenting adalah mendefinisikan variabel, menjaga konsistensi satuan, memeriksa penyebut dan domain, serta membedakan hasil hitungan dari kesimpulan biologis. Python mempercepat perhitungan, tetapi tidak menggantikan pemeriksaan tersebut.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Sebuah sekuens DNA memiliki panjang 250 basa, dengan 70 G dan 55 C. Hitung persentase GC-nya. Apa yang perlu dijelaskan jika sebagian posisi merupakan `N`?
2. Selesaikan persamaan $5x+15=90$. Substitusikan hasilnya ke persamaan awal untuk memeriksa jawaban.
3. Anda memiliki stok DNA $80\ \mathrm{ng}/\mu\mathrm{L}$. Berapa volume stok dan pelarut yang diperlukan untuk membuat $40\ \mu\mathrm{L}$ larutan berkonsentrasi $10\ \mathrm{ng}/\mu\mathrm{L}$?
4. Nilai ekspresi ternormalisasi suatu gen adalah 25 pada kontrol dan 100 pada perlakuan. Hitung fold change dan $\log_2$ fold change. Mengapa perhitungan langsung bermasalah jika kontrol bernilai nol?
5. Buat dictionary berisi jumlah reads untuk tiga gen. Gunakan list comprehension atau dictionary comprehension untuk membagi setiap jumlah dengan total reads. Verifikasi bahwa jumlah proporsinya mendekati 1, dan jelaskan mengapa operasi `list * 2` bukan perkalian skalar vektor.

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- **OpenStax, *College Algebra*** — pembahasan persamaan, fungsi, pangkat, dan logaritma untuk memperkuat dasar matematika.
- **Mathematics for Machine Learning**, oleh Marc Peter Deisenroth, A. Aldo Faisal, dan Cheng Soon Ong — pendalaman vektor, matriks, dan aljabar linear.
- **NCBI Bookshelf** — koleksi buku dan materi biomedis untuk melihat penggunaan hubungan kuantitatif dalam konteks biologi.
- **Dokumentasi resmi Python** — bagian tipe numerik, struktur data, dan modul `math` untuk memahami implementasi operasi matematika.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Mathematics/01-Algebra/main.py`

<details><summary>Contoh output</summary>

```text
ALJABAR DASAR UNTUK BIOINFORMATIKA
Kategori: Mathematics | Data contoh sintetis

================================================================
1. Variabel, ekspresi, dan kandungan GC
================================================================
DNA: ATGCGCATATGC
L = 12 basa; n_G = 3; n_C = 3
GC = (n_G + n_C) / L × 100 = 50.00%
Interpretasi: persentase posisi yang mengandung G atau C.
Asumsi: semua posisi diketahui; tidak ada basa ambigu seperti N.

================================================================
2. Urutan operasi dan penyederhanaan
================================================================
2 + 3 × 4 = 14; (2 + 3) × 4 = 20
Untuk x = 4: 2(x + 3) + x = 18; 3x + 6 = 18
Kesamaan umum berasal dari sifat distributif dan suku sejenis.
Catatan: ab/ac = b/c hanya jika a != 0 dan c != 0.

================================================================
3. Persamaan linear dan konsistensi satuan
================================================================
Model massa DNA: m = C × V
C = 25.0 ng/µL; m = 150.0 ng
Volume yang dibutuhkan: V = m/C = 6.00 µL
Substitusi: 25.0 × 6.00 = 150.0 ng
Satuan: (ng/µL) × µL = ng; massa tidak dapat dijumlahkan dengan volume.

================================================================
4. Sistem persamaan: mencampur dua larutan DNA
================================================================
Target: 10 µL campuran dengan konsentrasi 50 ng/µL.
Persamaan volume: x + y = 10 µL
Persamaan massa: 20x + 80y = 500 ng
Solusi: x = 5.00 µL (20 ng/µL), y = 5.00 µL (80 ng/µL)
Konsentrasi akhir: 50.00 ng/µL
Asumsi: volume aditif; solusi volume harus nonnegatif.

================================================================
5. Fungsi, pangkat, dan logaritma
================================================================
Model amplifikasi ideal: N(k) = N0 × 2^k
N0 = 100 molekul; k = 5 siklus → N = 3200
Pemulihan k: log2(N/N0) = 5.0
Asumsi ideal: penggandaan sempurna setiap siklus; PCR nyata bisa berbeda.
Ekspresi 50 → 100: rasio = 2.00, log2FC = +1.00
Ekspresi 50 → 25: rasio = 0.50, log2FC = -1.00
Ekspresi 50 → 50: rasio = 1.00, log2FC = +0.00
Log2FC +1 berarti dua kali; -1 berarti setengah; 0 berarti sama.

================================================================
6. Vektor dan matriks: hitungan ekspresi gen
================================================================
Matriks A berukuran 3 × 2: baris gen, kolom kontrol/perlakuan.
Vektor [1, 1] menghasilkan total per gen melalui A × v.
Gen      Reads K/P        Total        CPM K        CPM P    log2FC
gen_A    [100, 400]         500     100000.0     400000.0      2.00
gen_B    [300, 200]         500     300000.0     200000.0     -0.58
gen_C    [600, 400]        1000     600000.0     400000.0     -0.58
CPM = hitungan / total hitungan sampel × 1.000.000.
Pada contoh ini, total sampel dihitung dari tiga gen yang ditampilkan.
CPM mengoreksi ukuran pustaka, bukan panjang gen atau bias komposisi.
Perubahan ini deskriptif, bukan bukti signifikansi statistik.

================================================================
7. Batas domain dan pemeriksaan hasil
================================================================
Contoh input yang ditolak: Log2 fold change memerlukan dua nilai positif.
Contoh input yang ditolak: Sekuens DNA tidak boleh kosong: L harus > 0.
Pemeriksaan berhasil: total CPM setiap sampel = 1.000.000.
Nilai nol memerlukan strategi eksplisit sebelum memakai logaritma.
Pseudocount dapat dipakai, tetapi pilihannya memengaruhi interpretasi.
Kesimpulan: periksa data, model, satuan, domain, dan makna biologis.
```

</details>
