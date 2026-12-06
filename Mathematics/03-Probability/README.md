# Probabilitas & Distribusi

[Halaman utama](../../README.md) · [← Statistics](../02-Statistics/README.md) · [Linear-Algebra →](../04-Linear-Algebra/README.md)

Probabilitas membantu menjelaskan hasil yang belum pasti, bukan sekadar merangkum data yang sudah terkumpul. Mulai dari kejadian sederhana, lanjutkan ke Bayes dan pemilihan distribusi untuk contoh biologis.

**Bekal awal:** Proporsi, rata-rata, dan varians dari Statistika Deskriptif.

**Target praktik:** Bedakan peluang hasil uji positif dari peluang kondisi biologis setelah hasil positif.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Dari Statistika Deskriptif ke Probabilitas](#materi-1-dari-statistika-deskriptif-ke-probabilitas)
  - [2. Ruang Sampel, Kejadian, dan Aturan Dasar](#materi-2-ruang-sampel-kejadian-dan-aturan-dasar)
  - [3. Probabilitas Bersyarat dan Independensi](#materi-3-probabilitas-bersyarat-dan-independensi)
  - [4. Teorema Bayes](#materi-4-teorema-bayes)
  - [5. Variabel Acak dan Distribusi](#materi-5-variabel-acak-dan-distribusi)
  - [6. Nilai Harapan dan Varians](#materi-6-nilai-harapan-dan-varians)
  - [7. Distribusi Diskret: Bernoulli, Binomial, dan Poisson](#materi-7-distribusi-diskret-bernoulli-binomial-dan-poisson)
  - [8. Distribusi Normal](#materi-8-distribusi-normal)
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

- Menjelaskan ruang sampel, kejadian, probabilitas bersyarat, dan independensi.
- Menggunakan aturan penjumlahan, perkalian, dan teorema Bayes untuk menyelesaikan persoalan sederhana.
- Membedakan variabel acak diskret dan kontinu serta memahami nilai harapan dan varians.
- Memilih dan menghitung probabilitas menggunakan distribusi Bernoulli, binomial, Poisson, dan normal.
- Menerapkan konsep probabilitas dalam contoh bioinformatika menggunakan Python serta mengevaluasi asumsi modelnya.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-dari-statistika-deskriptif-ke-probabilitas"></a>

### 1. Dari Statistika Deskriptif ke Probabilitas

Statistika deskriptif merangkum data yang sudah diamati, misalnya rata-rata panjang sekuens atau variasi ekspresi gen. Probabilitas menyediakan kerangka untuk menjelaskan ketidakpastian dan memodelkan hasil yang mungkin muncul.

Perbedaannya dapat diringkas sebagai berikut:

- **Statistika deskriptif:** berapa proporsi basa G pada sekuens yang tersedia?
- **Probabilitas:** jika suatu model memberikan peluang G sebesar $0{,}25$, seberapa mungkin kita menemukan sejumlah G dalam sekuens baru?

Model probabilistik bukan salinan sempurna sistem biologis. Model menyederhanakan proses nyata melalui asumsi yang perlu diperiksa.

Dalam bioinformatika, sumber ketidakpastian mencakup pengambilan sampel, variasi biologis, dan kesalahan pengukuran atau pembacaan sekuens.

<a id="materi-2-ruang-sampel-kejadian-dan-aturan-dasar"></a>

### 2. Ruang Sampel, Kejadian, dan Aturan Dasar

**Ruang sampel**, dilambangkan dengan $\Omega$, adalah himpunan semua hasil yang mungkin. **Kejadian** adalah himpunan bagian dari ruang sampel.

Untuk pengamatan satu basa DNA dengan alfabet standar:

$$
\Omega=\{A,C,G,T\}
$$

Jika kejadian $E$ berarti “basa yang diamati adalah purin”, maka:

$$
E=\{A,G\}
$$

Probabilitas mengikuti aturan:

$$
0\leq P(E)\leq 1,\qquad P(\Omega)=1
$$

Komplemen $E$, yaitu kejadian bahwa $E$ tidak terjadi, memenuhi:

$$
P(E^c)=1-P(E)
$$

Untuk dua kejadian $A$ dan $B$:

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B)
$$

Simbol $\cup$ berarti “atau”, sedangkan $\cap$ berarti “dan”. Pengurangan irisan diperlukan agar hasil yang termasuk kedua kejadian tidak dihitung dua kali.

Jika dua kejadian **saling lepas**, keduanya tidak mungkin terjadi bersamaan sehingga $P(A\cap B)=0$. Contohnya, pada satu posisi DNA, basa tidak dapat sekaligus A dan G.

Jika seluruh hasil sama mungkin, probabilitas dapat dihitung sebagai:

$$
P(E)=\frac{\text{jumlah hasil yang termasuk }E}
{\text{jumlah seluruh hasil}}
$$

> [!NOTE]
> Namun, basa DNA tidak selalu memiliki frekuensi yang sama. Karena itu, rumus hitung sederhana tersebut hanya berlaku jika asumsi kesamaan peluang memang digunakan.

<a id="materi-3-probabilitas-bersyarat-dan-independensi"></a>

### 3. Probabilitas Bersyarat dan Independensi

Probabilitas bersyarat adalah peluang suatu kejadian setelah informasi tentang kejadian lain diketahui:

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad P(B)>0
$$

Sebagai contoh, $P(G\mid \text{wilayah pengode})$ menyatakan peluang menemukan G ketika posisi yang dipilih diketahui berasal dari wilayah pengode.

Dari definisi tersebut diperoleh aturan perkalian:

$$
P(A\cap B)=P(A\mid B)P(B)
$$

Dua kejadian disebut **independen** apabila mengetahui salah satunya tidak mengubah peluang kejadian lainnya:

$$
P(A\cap B)=P(A)P(B)
$$

Jika $P(B)>0$, kondisi ini setara dengan $P(A\mid B)=P(A)$.

**Independen berbeda dari saling lepas.** Dua kejadian saling lepas dengan probabilitas positif tidak independen: terjadinya satu kejadian justru membuat kejadian lainnya mustahil.

Dalam analisis sekuens, asumsi independensi antarposisi sering digunakan sebagai pendekatan awal. Akan tetapi, motif, struktur kodon, dan komposisi lokal dapat menimbulkan ketergantungan antarposisi.

<a id="materi-4-teorema-bayes"></a>

### 4. Teorema Bayes

Teorema Bayes menghubungkan probabilitas bersyarat dalam dua arah:

$$
P(H\mid D)=\frac{P(D\mid H)P(H)}{P(D)}
$$

Di sini:

- $H$ adalah hipotesis.
- $D$ adalah data atau bukti yang diamati.
- $P(H)$ adalah **prior**, yaitu probabilitas hipotesis sebelum mempertimbangkan data tersebut.
- $P(D\mid H)$ adalah probabilitas data jika hipotesis benar; sebagai fungsi dari hipotesis untuk data tetap, ini disebut **likelihood**.
- $P(H\mid D)$ adalah **posterior**, yaitu probabilitas hipotesis setelah data diperhitungkan.

Jika $H$ dan $H^c$ mencakup seluruh kemungkinan:

$$
P(D)=P(D\mid H)P(H)+P(D\mid H^c)P(H^c)
$$

Hal penting: $P(D\mid H)$ umumnya **tidak sama** dengan $P(H\mid D)$. Sebagai contoh, peluang hasil uji positif pada sampel yang benar-benar mengandung target berbeda dari peluang target benar-benar ada setelah hasil uji positif diperoleh.

<a id="materi-5-variabel-acak-dan-distribusi"></a>

### 5. Variabel Acak dan Distribusi

**Variabel acak** memetakan hasil percobaan menjadi nilai numerik. Misalnya, $X$ dapat menyatakan jumlah basa G dalam fragmen DNA sepanjang sepuluh posisi.

Variabel acak dibedakan menjadi:

- **Diskret:** memiliki nilai yang dapat dihitung satu per satu, seperti jumlah mutasi.
- **Kontinu:** dimodelkan dapat mengambil nilai dalam suatu interval, seperti galat pengukuran intensitas fluoresensi.

Untuk variabel diskret, **fungsi massa probabilitas** atau PMF menyatakan:

$$
p(x)=P(X=x),\qquad \sum_x p(x)=1
$$

Untuk variabel kontinu, **fungsi kepadatan probabilitas** atau PDF, $f(x)$, digunakan untuk menghitung peluang interval:

$$
P(a\leq X\leq b)=\int_a^b f(x)\,dx
$$

Nilai kepadatan bukan probabilitas pada satu titik. Dalam model kontinu, $P(X=x)=0$, dan nilai $f(x)$ bahkan dapat melebihi satu selama luas total di bawah kurva tetap satu.

Keduanya memiliki **fungsi distribusi kumulatif**:

$$
F(x)=P(X\leq x)
$$

<a id="materi-6-nilai-harapan-dan-varians"></a>

### 6. Nilai Harapan dan Varians

**Nilai harapan** adalah rata-rata teoretis jika proses diulang sangat banyak kali. Untuk variabel diskret:

$$
E[X]=\sum_x xP(X=x)
$$

Nilai harapan tidak harus menjadi nilai yang mungkin diamati. Rata-rata teoretis jumlah mutasi, misalnya, dapat bernilai $2{,}4$, meskipun jumlah mutasi pada satu sampel harus bilangan bulat.

**Varians** mengukur penyebaran terhadap nilai harapan:

$$
\operatorname{Var}(X)=E[(X-E[X])^2]
$$

Bentuk ekuivalennya:

$$
\operatorname{Var}(X)=E[X^2]-(E[X])^2
$$

Simpangan baku adalah akar varians dan memiliki satuan yang sama dengan variabelnya.

Nilai harapan bersifat linear:

$$
E[X+Y]=E[X]+E[Y]
$$

Sifat ini tidak memerlukan independensi. Sebaliknya, penjumlahan varians menjadi $\operatorname{Var}(X)+\operatorname{Var}(Y)$ memerlukan kovarians nol; independensi merupakan kondisi yang cukup untuk itu.

<a id="materi-7-distribusi-diskret-bernoulli-binomial-dan-poisson"></a>

### 7. Distribusi Diskret: Bernoulli, Binomial, dan Poisson

**Distribusi Bernoulli** memodelkan satu percobaan dengan dua hasil. Definisikan $X=1$ untuk “sukses” dan $X=0$ untuk “gagal”:

$$
P(X=1)=p,\qquad P(X=0)=1-p
$$

Istilah “sukses” hanyalah label matematis, bukan berarti hasil yang menguntungkan. Sebagai contoh, sukses dapat berarti terjadinya kesalahan pembacaan basa.

**Distribusi binomial** memodelkan jumlah sukses dalam $n$ percobaan Bernoulli yang independen dan memiliki probabilitas sukses sama:

$$
X\sim\operatorname{Binomial}(n,p)
$$

$$
P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}
$$

Koefisien binomial menghitung banyaknya cara memilih posisi sukses:

$$
\binom{n}{k}=\frac{n!}{k!(n-k)!}
$$

Nilai harapan dan variansnya adalah:

$$
E[X]=np,\qquad \operatorname{Var}(X)=np(1-p)
$$

**Distribusi Poisson** digunakan untuk jumlah kejadian dalam interval atau wilayah tertentu dengan parameter $\lambda$, yaitu jumlah kejadian rata-rata:

$$
P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!}
$$

$$
E[X]=\operatorname{Var}(X)=\lambda
$$

Proses Poisson sederhana mengasumsikan laju konstan dan kejadian pada interval terpisah independen. Distribusi ini juga dapat mendekati binomial ketika $n$ besar dan $p$ kecil, dengan $\lambda=np$.

Kesamaan nilai harapan dan varians merupakan ciri penting. Jika data hitungan menunjukkan varians jauh lebih besar daripada rata-rata, model Poisson sederhana mungkin kurang memadai.

<a id="materi-8-distribusi-normal"></a>

### 8. Distribusi Normal

Distribusi normal merupakan distribusi kontinu yang simetris di sekitar rata-rata:

$$
X\sim\mathcal{N}(\mu,\sigma^2)
$$

$$
f(x)=\frac{1}{\sigma\sqrt{2\pi}}
\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)
$$

Parameter $\mu$ menentukan pusat distribusi, sedangkan $\sigma>0$ menentukan penyebarannya.

Standardisasi menghasilkan:

$$
Z=\frac{X-\mu}{\sigma}
$$

Jika $X$ berdistribusi normal, maka $Z$ mengikuti normal standar dengan rata-rata nol dan varians satu.

Distribusi normal penting antara lain karena teorema limit pusat: dalam kondisi tertentu, distribusi rata-rata dari banyak pengamatan independen dengan varians terbatas mendekati normal ketika ukuran sampel meningkat. Ini **bukan** berarti semua data biologis mentah berdistribusi normal.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

| Distribusi | Jenis dan nilai yang mungkin | Parameter | Nilai harapan | Varians | Contoh model |
|---|---|---|---|---|---|
| Bernoulli | Diskret: $0,1$ | $p$ | $p$ | $p(1-p)$ | Ada atau tidaknya galat pada satu posisi |
| Binomial | Diskret: $0,\ldots,n$ | $n,p$ | $np$ | $np(1-p)$ | Jumlah basa G pada $n$ posisi independen |
| Poisson | Diskret: $0,1,2,\ldots$ | $\lambda$ | $\lambda$ | $\lambda$ | Jumlah kejadian pada wilayah dengan laju konstan |
| Normal | Kontinu: seluruh bilangan real | $\mu,\sigma^2$ | $\mu$ | $\sigma^2$ | Galat pengukuran yang mendekati simetris |

Diagram berikut membantu memilih kandidat model awal. Pemilihan tetap harus dilanjutkan dengan pemeriksaan asumsi dan kecocokan terhadap data.

```mermaid
flowchart TD
    A["Tentukan variabel"] --> B{"Jenis variabel"}
    B -->|Diskret| C{"Bentuk pengamatan"}
    B -->|Kontinu| D{"Simetris sekitar pusat?"}
    C -->|Satu hasil biner| E["Bernoulli"]
    C -->|Sukses dari n percobaan| F["Binomial"]
    C -->|Hitungan per wilayah| G["Poisson"]
    D -->|Ya| H["Kandidat normal"]
    D -->|Tidak| I["Pertimbangkan model lain"]
    E --> J["Periksa asumsi"]
    F --> J
    G --> J
    H --> J
    I --> J
```

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

### Menghitung Jumlah Basa G

Anggap suatu fragmen DNA mempunyai sepuluh posisi. Dalam model sederhana, setiap posisi independen dan mempunyai probabilitas G sebesar $0{,}25$.

Jika $X$ adalah jumlah G, maka:

$$
X\sim\operatorname{Binomial}(10,0{,}25)
$$

Peluang menemukan tepat tiga G:

$$
P(X=3)=\binom{10}{3}(0{,}25)^3(0{,}75)^7
\approx 0{,}2503
$$

Peluang menemukan sedikitnya satu G lebih mudah dihitung melalui komplemen:

$$
P(X\geq 1)=1-P(X=0)=1-(0{,}75)^{10}
\approx 0{,}9437
$$

Implementasi berikut hanya menggunakan pustaka standar Python:

```python
from math import comb

def peluang_binomial(n, k, p):
    if not isinstance(n, int) or not isinstance(k, int):
        raise TypeError("n dan k harus bilangan bulat")
    if n < 0 or not 0 <= k <= n:
        raise ValueError("Harus memenuhi n >= 0 dan 0 <= k <= n")
    if not 0 <= p <= 1:
        raise ValueError("p harus berada dalam interval [0, 1]")
    return comb(n, k) * p**k * (1 - p)**(n - k)

print(f"P(tepat 3 G) = {peluang_binomial(10, 3, 0.25):.4f}")
print(f"P(minimal 1 G) = {1 - peluang_binomial(10, 0, 0.25):.4f}")
```

### Menafsirkan Hasil Uji Positif

Dalam contoh hipotetis, anggap:

- Probabilitas awal sampel mengandung target adalah $0{,}01$.
- Peluang uji positif jika target ada adalah $0{,}95$.
- Peluang uji positif jika target tidak ada adalah $0{,}05$.

Dengan $H$ berarti “target ada” dan $+$ berarti “uji positif”:

$$
P(H\mid +)=
\frac{0{,}95(0{,}01)}
{0{,}95(0{,}01)+0{,}05(0{,}99)}
\approx 0{,}161
$$

Jadi, probabilitas target ada setelah hasil positif sekitar $16{,}1\%$, bukan $95\%$. Probabilitas awal yang rendah membuat hasil positif palsu tetap berpengaruh besar. Angka ini hanya ilustrasi matematis, bukan karakteristik suatu uji tertentu.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

### Model Latar Belakang Sekuens

Untuk menilai apakah suatu motif tampak tidak biasa, kita membutuhkan model latar belakang. Jika posisi diasumsikan independen, probabilitas sekuens `ATG` adalah:

$$
P(\text{ATG})=P(A)P(T)P(G)
$$

Jika masing-masing basa memiliki peluang $0{,}25$, hasilnya $1/64$. Namun, peluang kemunculan motif pada seluruh sekuens memerlukan perhatian terhadap jumlah posisi awal dan kemungkinan tumpang tindih. Indikator kemunculan motif yang tumpang tindih tidak selalu independen.

### Galat Sekuensing

Jika setiap posisi mempunyai probabilitas galat sama dan independen, jumlah galat dapat dimodelkan dengan binomial. Dalam praktiknya, peluang galat dapat berbeda menurut posisi, kualitas basa, dan konteks sekuens sehingga model sederhana ini perlu diperluas.

### Hitungan Ekspresi Gen

Poisson merupakan titik awal untuk memahami data hitungan. Namun, hitungan RNA-seq antarsampel sering menunjukkan **overdispersi**, yaitu varians melebihi rata-rata. Distribusi binomial negatif sering digunakan karena dapat mengakomodasi variasi tambahan tersebut.

### Inferensi dan Pengambilan Keputusan

Probabilitas mendasari penilaian varian, pengenalan motif, dan klasifikasi sekuens. Nilai probabilitas harus ditafsirkan bersama asumsi model, kualitas data, dan konteks biologis. Model yang menghasilkan perhitungan benar tetap dapat memberi kesimpulan menyesatkan jika asumsi dasarnya tidak sesuai.

<a id="materi-ringkasan"></a>

## Ringkasan

- Probabilitas menggambarkan ketidakpastian melalui ruang sampel dan kejadian.
- Probabilitas bersyarat memperhitungkan informasi tambahan; independensi berarti informasi tersebut tidak mengubah peluang.
- Teorema Bayes menggabungkan prior dengan bukti untuk memperoleh posterior.
- Distribusi diskret menggunakan massa probabilitas, sedangkan distribusi kontinu menggunakan kepadatan dan peluang interval.
- Bernoulli, binomial, Poisson, dan normal sesuai untuk bentuk pengamatan serta asumsi yang berbeda.
- Dalam bioinformatika, memeriksa independensi, keseragaman peluang, dan penyebaran data sama pentingnya dengan menghitung rumus.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Sebuah model DNA memiliki $P(A)=0{,}30$, $P(T)=0{,}30$, $P(G)=0{,}20$, dan $P(C)=0{,}20$. Hitung peluang memilih basa purin dan peluang memilih basa selain G.

2. Jelaskan perbedaan kejadian independen dan saling lepas. Berikan masing-masing satu contoh dalam konteks pengamatan basa DNA.

3. Pada 20 posisi independen, probabilitas galat setiap posisi adalah $0{,}01$. Tentukan distribusi jumlah galat, nilai harapan, varians, dan peluang tidak ada galat. Verifikasi menggunakan Python.

4. Jumlah kejadian pada suatu wilayah dimodelkan dengan Poisson berparameter $\lambda=2$. Hitung peluang tepat tiga kejadian dan peluang sedikitnya satu kejadian. Jelaskan mengapa model perlu ditinjau ulang jika varians empiris jauh melebihi rata-rata.

5. Dalam uji hipotetis, probabilitas awal target ada adalah $0{,}10$, sensitivitas $0{,}90$, dan peluang positif palsu $0{,}05$. Hitung probabilitas target ada setelah hasil positif. Bandingkan dengan contoh pada materi dan jelaskan pengaruh prior.

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- **OpenStax, *Introductory Statistics*.** Pengantar probabilitas, variabel acak, dan distribusi untuk pemula.
- **Sheldon Ross, *A First Course in Probability*.** Pembahasan lebih mendalam tentang probabilitas bersyarat, independensi, dan distribusi.
- **Durbin, Eddy, Krogh, dan Mitchison, *Biological Sequence Analysis*.** Penerapan model probabilistik dalam analisis sekuens biologis.
- **Dokumentasi Python: `math` dan `random`.** Fungsi matematika dasar serta simulasi percobaan acak.
- **Dokumentasi SciPy: `scipy.stats`.** Perhitungan PMF, PDF, CDF, dan simulasi berbagai distribusi probabilitas.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Mathematics/03-Probability/main.py`

<details><summary>Contoh output</summary>

```text
PROBABILITAS & DISTRIBUSI — Mathematics
Contoh deterministik; seluruh angka dihitung tanpa simulasi acak.

=== 1. Ruang sampel dan aturan dasar ===
Ruang sampel satu basa: {A, C, G, T}
Model peluang: {'A': 0.3, 'C': 0.2, 'G': 0.2, 'T': 0.3}; total = 1.00
E = purin {A, G}; F = basa GC {C, G}
P(E) = 0.50
P(E komplemen) = 1 - P(E) = 0.50
P(E atau F) = P(E) + P(F) - P(E dan F) = 0.70
P(E | F) = P(E dan F) / P(F) = 0.50
Aturan perkalian: P(E | F)P(F) = 0.20
P(E dan F) = 0.20, sedangkan P(E)P(F) = 0.20.
Jadi E dan F tidak independen dalam model ini.
Kejadian 'basa A' dan 'basa G' saling lepas, tetapi tidak independen.
Model dua posisi independen dan seragam: P(G di posisi 1 dan 2) = 0.0625 = 0.25 × 0.25.
Kedua kejadian ini independen, tetapi tidak saling lepas.

=== 2. Data DNA, probabilitas bersyarat, dan binomial ===
Sekuens pengode contoh    : ATGGCCGCGTAA
Sekuens nonpengode contoh : ATATATGCAATT
Statistika deskriptif: proporsi G gabungan = 0.208
P(G | pengode), dari data contoh = 0.333
P(G dan pengode) = P(G | pengode)P(pengode) = 0.167

Model: X = jumlah basa GC dalam 12 posisi baru.
Asumsi: posisi independen dan P(GC) = 0.50 di semua posisi.
X ~ Binomial(n=12, p=0.5); data pengode memiliki 7 basa GC.
P(X = 7) = 0.193359
P(X >= 7) = 0.387207 (peluang ekor kanan di bawah model)
E[X] = np = 6.00; Var(X) = np(1-p) = 3.00
Peluang ekor tersebut bukan peluang bahwa model benar.

=== 3. Teorema Bayes: skrining varian ===
V = memiliki varian; + = hasil tes positif.
P(V) = 1.0%
Sensitivitas P(+ | V) = 95.0%
Spesifisitas P(- | bukan V) = 98.0%
P(+) = P(+ | V)P(V) + P(+ | bukan V)P(bukan V) = 2.93%
Bayes: P(V | +) = P(+ | V)P(V) / P(+) = 32.42%
Sensitivitas tinggi tidak berarti setiap hasil positif pasti benar.
Interpretasi bergantung pada prevalensi dan akurasi tes yang diasumsikan.

=== 4. Bernoulli: satu percobaan biner ===
X = 1 jika satu basa salah dibaca, dan X = 0 jika benar.
X ~ Bernoulli(p=0.02); P(X=1) = 2.00%
E[X] = p = 0.0200; Var(X) = p(1-p) = 0.0196

=== 5. Poisson: jumlah kejadian dalam interval ===
X = jumlah kesalahan baca per fragmen dengan panjang tetap.
Model Poisson dengan rata-rata lambda = 2.0 kesalahan/fragmen.
P(X=0) = 0.135335
P(X=3) = 0.180447
P(X>=3) = 0.323324
E[X] = Var(X) = lambda = 2.0
Asumsi: kejadian independen dan laju konstan sepanjang fragmen.

=== 6. Normal: variabel acak kontinu ===
Y = konsentrasi DNA (ng/uL), dimodelkan Normal(mu=50.0, sigma=5.0).
E[Y] = 50.0; Var(Y) = sigma² = 25.0
P(45 <= Y <= 55) = 0.682689
Persentil ke-95 = 58.224 ng/uL
Kepadatan di rata-rata = 0.079788 per (ng/uL).
Untuk distribusi kontinu, P(Y = tepat 50) = 0.
Kepadatan bukan probabilitas; probabilitas diperoleh dari luas interval.
Simpangan baku = akar varians = 5.0 ng/uL.

=== 7. Memilih model dan memeriksa asumsi ===
- Bernoulli: satu hasil biner; binomial: jumlah sukses dalam n percobaan.
- Poisson: hitungan kejadian per interval; normal: pengukuran kontinu.
- DNA nyata dapat memiliki komposisi berbeda dan ketergantungan antarposisi.
- Binomial dapat gagal jika peluang berubah atau posisi saling bergantung.
- Pengelompokan kesalahan dapat membuat varians melebihi rata-rata Poisson.
- Normal simetris dan mendukung nilai negatif: periksa kecocokan biologis.
- Data kecil di sini hanya ilustrasi, bukan estimasi populasi yang andal.
- Bandingkan model dengan data dan pengetahuan biologis sebelum menyimpulkan.
```

</details>
