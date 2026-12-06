# Statistika Deskriptif

[Halaman utama](../../README.md) · [← Algebra](../01-Algebra/README.md) · [Probability →](../03-Probability/README.md)

Bagaimana merangkum banyak pengukuran tanpa kehilangan konteksnya? Pelajari pusat, penyebaran, dan pencilan melalui data konsentrasi DNA, lalu bandingkan perhitungan manual dengan Python.

**Bekal awal:** Rasio dan operasi aljabar sederhana dari bab Aljabar.

**Target praktik:** Pilih ringkasan yang sesuai untuk data, bukan hanya menghitung rata-rata.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Apa itu statistika deskriptif?](#materi-1-apa-itu-statistika-deskriptif)
  - [2. Unit pengamatan, variabel, dan jenis data](#materi-2-unit-pengamatan-variabel-dan-jenis-data)
  - [3. Frekuensi dan proporsi](#materi-3-frekuensi-dan-proporsi)
  - [4. Ukuran pemusatan](#materi-4-ukuran-pemusatan)
  - [5. Ukuran penyebaran](#materi-5-ukuran-penyebaran)
  - [6. Kuartil, persentil, dan pencilan](#materi-6-kuartil-persentil-dan-pencilan)
  - [7. Bentuk distribusi dan hubungan antarvariabel](#materi-7-bentuk-distribusi-dan-hubungan-antarvariabel)
  - [8. Kualitas data sebelum perhitungan](#materi-8-kualitas-data-sebelum-perhitungan)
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

Setelah mempelajari materi ini, Anda diharapkan mampu:

- Membedakan jenis data dan memilih ringkasan statistik yang sesuai.
- Menghitung serta menafsirkan ukuran pemusatan, penyebaran, dan posisi data.
- Mengenali bentuk distribusi, pencilan, dan nilai hilang tanpa langsung menganggapnya sebagai kesalahan.
- Menggunakan Python untuk menghasilkan ringkasan statistik sederhana.
- Menerapkan statistika deskriptif pada data bioinformatika dengan memperhatikan satuan, kualitas data, dan konteks biologis.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-apa-itu-statistika-deskriptif"></a>

### 1. Apa itu statistika deskriptif?

**Statistika deskriptif** adalah kumpulan metode untuk mengorganisasi, merangkum, dan menyajikan data yang telah diamati. Tujuannya adalah membuat pola penting terlihat tanpa harus membaca setiap nilai satu per satu.

Sebagai contoh, sebuah laboratorium mengukur konsentrasi DNA dari delapan sampel. Daripada hanya menampilkan delapan angka, kita dapat melaporkan nilai rata-rata, median, rentang, dan simpangan bakunya.

Statistika deskriptif berbeda dari **statistika inferensial**:

- **Deskriptif:** menjelaskan karakteristik data yang tersedia.
- **Inferensial:** menggunakan sampel dan asumsi tertentu untuk menarik kesimpulan tentang populasi, misalnya melalui interval kepercayaan atau pengujian hipotesis.

Rata-rata dari delapan sampel mendeskripsikan delapan sampel tersebut. Angka itu belum otomatis mewakili seluruh sampel biologis yang mungkin ada.

<a id="materi-2-unit-pengamatan-variabel-dan-jenis-data"></a>

### 2. Unit pengamatan, variabel, dan jenis data

Sebelum menghitung statistik, tentukan **apa yang diamati** dan **apa yang diukur**.

- **Unit pengamatan:** objek yang menghasilkan satu pengamatan, misalnya pasien, kultur sel, atau sampel DNA.
- **Variabel:** karakteristik yang dicatat, misalnya kelompok perlakuan, jumlah reads, atau konsentrasi DNA.

Jenis data memengaruhi metode ringkasannya.

**Data kategorik** menyatakan kelompok:

- **Nominal:** tidak memiliki urutan alami, misalnya jenis organisme.
- **Ordinal:** memiliki urutan, tetapi jarak antarkategori tidak harus sama, misalnya kualitas rendah, sedang, dan tinggi.

**Data numerik** menyatakan besaran:

- **Diskret:** berupa hitungan, misalnya jumlah mutasi.
- **Kontinu:** berupa hasil pengukuran, misalnya konsentrasi DNA.

Satuan dan skala juga penting. Nilai konsentrasi dalam ng/µL tidak boleh langsung dicampurkan dengan nilai dalam µg/µL tanpa konversi.

Angka yang hanya berfungsi sebagai label, seperti kode sampel `101`, bukan otomatis variabel numerik yang bermakna untuk dirata-ratakan.

<a id="materi-3-frekuensi-dan-proporsi"></a>

### 3. Frekuensi dan proporsi

Untuk data kategorik, ringkasan dasar adalah **frekuensi**, yaitu jumlah kemunculan suatu kategori.

Jika kategori ke-$k$ muncul sebanyak $f_k$ dari total $n$ pengamatan, proporsinya adalah:

$$
p_k = \frac{f_k}{n}
$$

Persentasenya adalah $100p_k\%$.

Misalnya, jika 6 dari 8 sampel lolos pemeriksaan kualitas, proporsi kelulusannya adalah $6/8 = 0{,}75$, atau 75%.

Penyebut harus dinyatakan dengan jelas. “75% sampel lolos” akan berbeda maknanya jika dihitung dari seluruh sampel atau hanya sampel dengan hasil pemeriksaan yang tersedia.

<a id="materi-4-ukuran-pemusatan"></a>

### 4. Ukuran pemusatan

Ukuran pemusatan menggambarkan lokasi pusat data.

**Rata-rata aritmetika atau mean**

Untuk $n$ pengamatan $x_1, x_2, \ldots, x_n$:

$$
\bar{x} = \frac{1}{n}\sum_{i=1}^{n}x_i
$$

Mean menggunakan seluruh nilai, tetapi sensitif terhadap nilai yang sangat besar atau kecil.

**Median**

Median adalah nilai tengah setelah data diurutkan.

- Jika $n$ ganjil, median adalah nilai pada posisi $(n+1)/2$.
- Jika $n$ genap, median adalah rata-rata dua nilai tengah.

Median lebih tahan terhadap nilai ekstrem daripada mean. Karena itu, median sering berguna untuk data yang menceng.

**Modus**

Modus adalah nilai atau kategori yang paling sering muncul. Data dapat memiliki lebih dari satu modus. Pada data kontinu, modus dari nilai mentah sering kurang informatif karena pengukuran dapat jarang berulang tepat sama.

Pemilihan ukuran pusat harus mengikuti tujuan analisis. Mean tidak selalu lebih baik daripada median, dan sebaliknya.

<a id="materi-5-ukuran-penyebaran"></a>

### 5. Ukuran penyebaran

Dua kumpulan data dapat memiliki mean sama, tetapi variasi yang sangat berbeda.

**Rentang**

$$
R = x_{\max} - x_{\min}
$$

Rentang mudah dihitung, tetapi hanya menggunakan dua nilai ekstrem.

**Varians**

Jika data merupakan seluruh populasi yang ingin diringkas:

$$
\sigma^2 = \frac{1}{N}\sum_{i=1}^{N}(x_i-\mu)^2
$$

Untuk varians sampel yang digunakan sebagai penduga varians populasi:

$$
s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2
$$

> [!NOTE]
> Pembagi $n-1$ berkaitan dengan koreksi bias dalam pendugaan varians populasi, dengan asumsi pengambilan sampel yang sesuai. Perbedaan pembagi ini perlu diperhatikan ketika membandingkan hasil perangkat lunak.

**Simpangan baku**

$$
s = \sqrt{s^2}
$$

Simpangan baku memiliki satuan yang sama dengan data asli, sedangkan varians memiliki satuan kuadrat. Simpangan baku menggambarkan penyebaran data terhadap mean, bukan ketidakpastian mean.

**Koefisien variasi**

$$
CV = \frac{s}{\bar{x}}\times 100\%
$$

CV menyatakan penyebaran relatif. Penggunaannya paling masuk akal untuk besaran dengan nol bermakna dan mean positif yang tidak mendekati nol, misalnya konsentrasi. CV tidak tepat diterapkan sembarangan pada data yang telah dipusatkan atau ditransformasi logaritmik.

<a id="materi-6-kuartil-persentil-dan-pencilan"></a>

### 6. Kuartil, persentil, dan pencilan

**Persentil** menunjukkan posisi relatif dalam data terurut. Persentil ke-50 adalah median.

Kuartil membagi data menjadi empat bagian:

- $Q_1$: kuartil pertama, berkaitan dengan persentil ke-25.
- $Q_2$: median.
- $Q_3$: kuartil ketiga, berkaitan dengan persentil ke-75.

Rentang antarkuartil adalah:

$$
IQR = Q_3-Q_1
$$

IQR menggambarkan penyebaran sekitar separuh tengah data dan lebih tahan terhadap nilai ekstrem daripada rentang.

Salah satu aturan eksploratif menandai nilai di luar batas berikut sebagai **calon pencilan**:

$$
Q_1-1{,}5IQR
\qquad \text{dan} \qquad
Q_3+1{,}5IQR
$$

Pencilan bukan otomatis kesalahan. Nilai tersebut dapat berasal dari kesalahan pencatatan, masalah teknis, atau variasi biologis yang nyata.

Metode perhitungan kuartil tidak tunggal. Untuk sampel kecil, metode interpolasi perangkat lunak dapat menghasilkan nilai berbeda. Karena itu, laporkan metode bila hasil kuartil penting bagi interpretasi.

<a id="materi-7-bentuk-distribusi-dan-hubungan-antarvariabel"></a>

### 7. Bentuk distribusi dan hubungan antarvariabel

**Distribusi** menjelaskan bagaimana nilai tersebar.

- **Simetris:** bagian kiri dan kanan pusat kurang lebih seimbang.
- **Menceng ke kanan:** memiliki ekor panjang menuju nilai besar.
- **Menceng ke kiri:** memiliki ekor panjang menuju nilai kecil.
- **Multimodal:** memiliki beberapa puncak, yang mungkin mencerminkan campuran kelompok.

Pada distribusi menceng ke kanan, mean sering lebih besar daripada median, tetapi hubungan ini bukan aturan mutlak untuk semua data.

Untuk dua variabel numerik, kita dapat memeriksa apakah keduanya cenderung meningkat bersama. Korelasi Pearson merangkum hubungan linear, sedangkan korelasi Spearman menggunakan peringkat untuk merangkum hubungan monotonik.

Korelasi tidak membuktikan sebab-akibat. Hubungan juga dapat dipengaruhi pencilan, kelompok tersembunyi, atau faktor teknis.

<a id="materi-8-kualitas-data-sebelum-perhitungan"></a>

### 8. Kualitas data sebelum perhitungan

Ringkasan statistik hanya bermanfaat jika arti datanya jelas. Sebelum menghitung:

1. Periksa satuan dan tipe data.
2. Cari nilai hilang, duplikasi, serta nilai yang tidak masuk akal.
3. Bedakan nol pengukuran dari hasil yang tidak tersedia.
4. Catat jumlah pengamatan yang benar-benar digunakan.
5. Pisahkan kelompok yang tidak sebanding jika diperlukan.

Nilai hilang tidak boleh otomatis diganti dengan nol. Konsentrasi yang belum diukur berbeda dari konsentrasi terukur sebesar nol.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

Berikut panduan memilih ringkasan.

| Karakteristik data | Ringkasan yang berguna | Hal yang perlu diperhatikan |
|---|---|---|
| Kategorik nominal | Frekuensi, proporsi, modus | Nyatakan penyebut proporsi |
| Ordinal | Frekuensi, median jika sesuai | Jarak antarkategori belum tentu sama |
| Numerik relatif simetris | Mean dan simpangan baku | Periksa pencilan dan satuan |
| Numerik menceng | Median dan IQR | Mean tetap dapat relevan sesuai tujuan |
| Dua variabel numerik | Ringkasan berpasangan, korelasi | Korelasi bukan kausalitas |
| Data berkelompok | Ringkasan per kelompok | Gabungan data dapat menyamarkan pola |

Diagram berikut menunjukkan alur analisis deskriptif yang dimulai dari pemeriksaan data, bukan langsung dari rumus.

```mermaid
flowchart TD
    A["Data mentah"] --> B["Tentukan unit dan variabel"]
    B --> C["Periksa kualitas data"]
    C --> D{"Jenis variabel"}
    D -->|Kategorik| E["Frekuensi dan proporsi"]
    D -->|Numerik| F["Pusat dan penyebaran"]
    F --> G["Periksa bentuk dan pencilan"]
    E --> H["Bandingkan kelompok"]
    G --> H
    H --> I["Tafsirkan konteks biologis"]
    I --> J["Laporkan metode dan batasan"]
```

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

Sebuah laboratorium mengukur konsentrasi DNA dari delapan sampel. Data berikut adalah **contoh pembelajaran**, bukan hasil eksperimen nyata.

| Sampel | Konsentrasi DNA (ng/µL) |
|---|---:|
| S1 | 2 |
| S2 | 4 |
| S3 | 4 |
| S4 | 5 |
| S5 | 5 |
| S6 | 7 |
| S7 | 9 |
| S8 | 20 |

### Perhitungan manual

Jumlah pengamatan adalah $n=8$, dengan jumlah nilai 56.

$$
\bar{x} = \frac{56}{8}=7\text{ ng/µL}
$$

Dua nilai tengah adalah 5 dan 5, sehingga:

$$
\text{Median}=\frac{5+5}{2}=5\text{ ng/µL}
$$

Modusnya adalah 4 dan 5 ng/µL, masing-masing muncul dua kali. Rentangnya:

$$
R=20-2=18\text{ ng/µL}
$$

Jumlah kuadrat selisih terhadap mean adalah 224, sehingga:

$$
s^2=\frac{224}{7}=32\text{ (ng/µL)}^2
$$

$$
s=\sqrt{32}\approx 5{,}66\text{ ng/µL}
$$

Untuk contoh ini, gunakan metode **median separuh bawah dan separuh atas**:

- Separuh bawah: 2, 4, 4, 5; maka $Q_1=4$.
- Separuh atas: 5, 7, 9, 20; maka $Q_3=8$.
- $IQR=8-4=4$ ng/µL.

Batas calon pencilan adalah $-2$ dan 14 ng/µL. Nilai 20 ng/µL melewati batas atas.

Interpretasinya bukan “S8 pasti salah”, melainkan “S8 perlu diperiksa lebih lanjut”. Batas bawah negatif merupakan hasil aturan matematis, bukan pernyataan bahwa konsentrasi negatif mungkin secara fisik.

### Menghitung dengan Python

Modul standar `statistics` sudah cukup untuk contoh ini.

```python
from statistics import mean, median, multimode, stdev

data = {
    "S1": 2, "S2": 4, "S3": 4, "S4": 5,
    "S5": 5, "S6": 7, "S7": 9, "S8": 20,
}

nilai = sorted(data.values())
n = len(nilai)

# Metode kuartil ini digunakan untuk contoh dengan n genap.
q1 = median(nilai[:n // 2])
q3 = median(nilai[n // 2:])
iqr = q3 - q1

batas_bawah = q1 - 1.5 * iqr
batas_atas = q3 + 1.5 * iqr

pencilan = {
    sampel: x
    for sampel, x in data.items()
    if x < batas_bawah or x > batas_atas
}

print(f"n: {n}")
print(f"Mean: {mean(nilai):.2f}")
print(f"Median: {median(nilai):.2f}")
print(f"Modus: {multimode(nilai)}")
print(f"SD sampel: {stdev(nilai):.2f}")
print(f"IQR: {iqr:.2f}")
print(f"Calon pencilan: {pencilan}")
```

Kode ini menghubungkan materi statistik dengan dictionary dan comprehension yang telah dipelajari. Fungsi `stdev()` menggunakan pembagi $n-1$; untuk simpangan baku populasi tersedia `pstdev()`.

Jika nilai 20 diganti menjadi 12, mean turun dari 7 menjadi 6 ng/µL, sementara median tetap 5 ng/µL. Ini memperlihatkan bahwa mean lebih sensitif terhadap perubahan nilai ekstrem.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

### Pemeriksaan kualitas data sekuensing

Statistika deskriptif digunakan untuk merangkum jumlah reads, panjang reads, kualitas basa, dan proporsi reads yang terpetakan.

Ringkasan sebaiknya diperiksa **per sampel**, bukan hanya digabungkan. Rata-rata kualitas keseluruhan dapat menyembunyikan satu sampel yang bermasalah.

### Kandungan GC

Kandungan GC adalah proporsi basa G dan C dalam suatu sekuens. Jika penyebut hanya mencakup basa A, T, G, dan C:

$$
GC\%=\frac{G+C}{A+T+G+C}\times 100\%
$$

Penanganan simbol ambigu seperti `N` perlu dijelaskan.

Untuk beberapa sekuens dengan panjang berbeda, rata-rata sederhana persentase GC per sekuens tidak selalu sama dengan GC gabungan. GC gabungan harus dihitung dari total basa yang relevan, atau menggunakan pembobotan berdasarkan panjang efektif sekuens.

### Ekspresi gen dan transformasi

Data ekspresi gen sering memiliki banyak nilai kecil dan sebagian nilai sangat besar. Median, kuartil, dan proporsi nol dapat melengkapi mean.

Transformasi seperti $\log_2(x+1)$ dapat membantu eksplorasi, tetapi mengubah skala dan interpretasi. Mean data yang ditransformasi bukan sekadar transformasi dari mean data asli.

Perbandingan antarsampel juga memerlukan perhatian terhadap kedalaman sekuensing dan normalisasi. Ringkasan jumlah reads mentah tidak boleh langsung dianggap sebagai perbedaan biologis.

### Replikasi biologis dan teknis

Pengukuran teknis berulang pada sampel yang sama tidak setara dengan sampel biologis independen. Menggabungkan keduanya tanpa penjelasan dapat membuat jumlah pengamatan tampak lebih besar daripada informasi biologis yang sebenarnya tersedia.

Karena itu, laporkan unit pengamatan, jumlah replikasi biologis, dan cara merangkum replikasi teknis.

<a id="materi-ringkasan"></a>

## Ringkasan

- Statistika deskriptif merangkum data yang diamati, bukan otomatis menggeneralisasikannya ke populasi.
- Frekuensi dan proporsi cocok untuk data kategorik; mean, median, dan ukuran penyebaran digunakan untuk data numerik.
- Mean sensitif terhadap nilai ekstrem, sedangkan median dan IQR lebih tahan.
- Simpangan baku menggambarkan variasi data, bukan ketidakpastian mean.
- Pencilan adalah sinyal untuk diperiksa, bukan alasan otomatis untuk menghapus data.
- Dalam bioinformatika, satuan, normalisasi, nilai hilang, dan unit biologis sangat menentukan interpretasi.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Klasifikasikan variabel berikut: spesies organisme, jumlah mutasi, konsentrasi RNA, dan kategori kualitas rendah–sedang–tinggi. Tentukan ringkasan yang sesuai untuk masing-masing.

2. Untuk data panjang fragmen 100, 110, 110, 120, dan 160 bp, hitung mean, median, modus, dan rentang. Jelaskan pengaruh nilai 160 terhadap mean.

3. Dengan metode median separuh bawah dan atas, hitung $Q_1$, $Q_3$, IQR, dan batas calon pencilan untuk data 2, 4, 4, 5, 5, 7, 9, 20. Mengapa nilai yang ditandai tidak boleh langsung dihapus?

4. Modifikasi kode contoh agar dapat menerima nilai `None` sebagai data hilang. Laporkan jumlah data tersedia dan jumlah data hilang tanpa mengganti `None` dengan nol.

5. Dua sekuens memiliki panjang 100 dan 900 basa, dengan GC masing-masing 60% dan 40%. Hitung rata-rata sederhana persentase GC dan GC gabungannya. Jelaskan penyebab perbedaannya.

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- **OpenStax, *Introductory Statistics*** — pengantar jenis data, ukuran pemusatan, penyebaran, dan penyajian data.
- **Dokumentasi resmi Python, modul `statistics`** — perilaku fungsi mean, median, kuartil, serta varians dan simpangan baku.
- **Dokumentasi NumPy** — perhitungan statistik numerik, pilihan pembagi varians, dan metode kuantil.
- **NCBI Bookshelf** — sumber bacaan biostatistika dan analisis data biologis.
- **Dokumentasi Bioconductor** — penerapan eksplorasi data, normalisasi, dan pemeriksaan kualitas dalam analisis genomik.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Mathematics/02-Statistics/main.py`

<details><summary>Contoh output</summary>

```text
STATISTIKA DESKRIPTIF — Mathematics
Contoh sintetis: konsentrasi DNA dari 10 sampel laboratorium.
Unit pengamatan: sampel DNA; satuan konsentrasi: ng/µL.
Status kualitas adalah kategori nominal yang dicatat terpisah.

=== 1. Frekuensi status pemeriksaan kualitas (nominal) ===
Lolos: 6/10 sampel (60.0% dari seluruh sampel)
Tidak lolos: 2/10 sampel (20.0% dari seluruh sampel)
Status tidak tersedia: 2/10 (20.0%)
Proporsi lolos di antara status yang tersedia: 6/8 = 75.0%.
Kategori status tidak dirata-ratakan; kode sampel juga hanya label.

=== 2. Konsentrasi DNA (numerik kontinu) ===
Jumlah pengamatan: 10; tersedia: 8; hilang: 2.
Nilai hilang dikeluarkan dari perhitungan, bukan diganti dengan nol.
Data tersedia terurut (ng/µL): [18.0, 20.0, 21.0, 22.0, 22.0, 24.0, 25.0, 90.0]
Mean                  : 30.25 ng/µL
Median                : 22.00 ng/µL
Modus                 : 22.00 ng/µL (masing-masing muncul 2 kali)
Minimum / maksimum    : 18.00 / 90.00 ng/µL
Rentang               : 72.00 ng/µL
Varians populasi (÷n) : 514.19 (ng/µL)²
SD populasi (÷n)      : 22.68 ng/µL
Varians sampel (÷n−1) : 587.64 (ng/µL)²
SD sampel (÷n−1)      : 24.24 ng/µL
Pembagi n merangkum kumpulan ini sebagai populasi lengkap; n−1 digunakan untuk varians sampel.

=== 3. Posisi data dan calon pencilan ===
Kuartil memakai interpolasi linear, metode 'inclusive'.
Q1 / Q2 / Q3          : 20.75 / 22.00 / 24.25 ng/µL
IQR = Q3 − Q1         : 3.50 ng/µL
Pagar 1,5 × IQR        : [15.50, 29.50] ng/µL
Nilai di luar pagar   : [90.0]
Pagar IQR adalah aturan penandaan, bukan batas biologis.
Ilustrasi sensitivitas mean: 30.25 dengan semua nilai, 21.71 tanpa nilai yang ditandai (ng/µL).
Ringkasan utama tetap menggunakan semua nilai yang tersedia.
Mean lebih besar dari median: konsisten dengan tarikan nilai tinggi, tetapi selisih ini saja tidak membuktikan bentuk distribusi.

=== 4. Interpretasi dan batasan ===
- Periksa satuan, kalibrasi alat, dan kualitas pengukuran.
- Nilai tinggi dapat mencerminkan variasi biologis atau masalah teknis.
- Pencilan tidak otomatis salah; jangan langsung menghapusnya.
- Penyebab nilai hilang perlu diperiksa karena dapat menimbulkan bias.
- Ringkasan ini mendeskripsikan data tersedia, bukan seluruh populasi.
- Tidak dilakukan uji hipotesis atau penarikan kesimpulan inferensial.
```

</details>
