# Biostatistik: Multiple Testing & False Discovery Rate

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

> **Inti materi:** Koreksi pengujian berganda membantu kita membedakan sinyal biologis dari temuan kebetulan ketika ribuan hipotesis diuji sekaligus.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:

- Menjelaskan mengapa banyak pengujian meningkatkan risiko temuan positif palsu.
- Membedakan *family-wise error rate* (FWER) dan *false discovery rate* (FDR).
- Menerapkan serta membandingkan prosedur Bonferroni, Holm, dan Benjamini–Hochberg.
- Menginterpretasikan p-value tersesuaikan bersama ukuran efek dan konteks biologis.
- Menentukan keluarga hipotesis dan alur analisis yang mengurangi bias seleksi.

<a id="materi-2"></a>

## Konsep Utama

### 1. Mengapa pengujian berganda menjadi masalah?

Pada uji hipotesis tunggal, kita menolak hipotesis nol $H_0$ jika p-value memenuhi ambang yang ditentukan, misalnya $\alpha=0{,}05$. Jika $H_0$ benar dan uji terkalibrasi dengan baik, peluang penolakan yang keliru tidak melebihi $\alpha$.

Dalam bioinformatika, analisis jarang berhenti pada satu hipotesis. Analisis ekspresi gen dapat menguji ribuan gen, sedangkan studi asosiasi genom dapat menguji sangat banyak varian.

Misalkan seluruh $m$ hipotesis nol benar, pengujian independen, dan setiap uji memiliki peluang positif palsu tepat $\alpha$. Peluang memperoleh sedikitnya satu positif palsu adalah:

$$
P(\text{sedikitnya satu positif palsu})
=1-(1-\alpha)^m.
$$

Untuk $m=100$ dan $\alpha=0{,}05$, peluang tersebut sekitar $99{,}4\%$. Jadi, temuan dengan p-value kecil dapat muncul hanya karena banyak kesempatan untuk menemukannya.

Jika terdapat $m_0$ hipotesis nol yang benar, jumlah positif palsu yang diharapkan tanpa koreksi adalah $m_0\alpha$, dengan asumsi ukuran setiap uji tepat $\alpha$. Hubungan ekspektasi ini tidak memerlukan independensi, berbeda dari rumus peluang sebelumnya.

### 2. Kesalahan, penemuan, dan keluarga hipotesis

Dalam analisis nyata, kita tidak mengetahui hipotesis nol mana yang benar. Namun, pengelompokan berikut membantu mendefinisikan jenis kesalahan.

| Keputusan analisis | $H_0$ benar | $H_0$ salah | Total |
|---|---:|---:|---:|
| Tolak $H_0$ | $V$: positif palsu | $S$: positif benar | $R$ |
| Tidak menolak $H_0$ | $U$: negatif benar | $T$: negatif palsu | $m-R$ |
| Total | $m_0$ | $m_1$ | $m$ |

**Keluarga hipotesis** adalah kumpulan pengujian yang diperlakukan bersama untuk mengendalikan kesalahan. Contohnya adalah seluruh gen yang diuji untuk satu perbandingan perlakuan terhadap kontrol.

Keluarga pengujian sebaiknya ditentukan sebelum melihat hasil. Memecah satu analisis menjadi banyak kelompok setelah mengetahui p-value, hanya agar lebih banyak hasil lolos, dapat merusak pengendalian kesalahan yang diinginkan.

### 3. FWER: membatasi peluang satu saja kesalahan

*Family-wise error rate* didefinisikan sebagai:

$$
\operatorname{FWER}=P(V\geq 1).
$$

Pengendalian FWER pada tingkat $0{,}05$ berarti peluang membuat setidaknya satu penolakan keliru dalam keluarga pengujian dibatasi sebesar $5\%$. Pendekatan ini berguna ketika satu kesimpulan salah pun memiliki konsekuensi besar.

**Bonferroni** menolak hipotesis jika:

$$
p_i\leq \frac{\alpha}{m}.
$$

Bentuk ekuivalennya adalah membandingkan p-value tersesuaikan dengan $\alpha$:

$$
p_{i,\mathrm{Bonf}}=\min(1,mp_i).
$$

Bonferroni mengendalikan FWER tanpa mensyaratkan independensi antar-uji, selama p-value setiap uji valid. Namun, ambangnya dapat sangat ketat ketika jumlah pengujian besar.

**Holm** merupakan prosedur bertahap yang juga mengendalikan FWER tanpa asumsi independensi. Setelah p-value diurutkan, prosedur membandingkan $p_{(i)}$ dengan $\alpha/(m-i+1)$ dari yang terkecil dan berhenti pada kegagalan pertama; Holm setidaknya sama kuatnya dengan Bonferroni dalam mendeteksi sinyal.

### 4. FDR: membatasi proporsi kesalahan di antara penemuan

Dalam analisis eksploratif, tujuan utama sering kali menyusun daftar kandidat untuk diteliti lebih lanjut. Untuk kebutuhan ini, pengendalian proporsi kesalahan di antara hasil yang dinyatakan signifikan dapat lebih sesuai.

*False discovery proportion* atau FDP adalah:

$$
\operatorname{FDP}=\frac{V}{\max(R,1)}.
$$

Jika tidak ada penolakan, FDP didefinisikan sebagai nol. FDR merupakan nilai harapan FDP:

$$
\operatorname{FDR}
=
E\left[\frac{V}{\max(R,1)}\right].
$$

Pengendalian FDR pada $5\%$ membatasi **rata-rata proporsi positif palsu di antara penemuan** dalam pengulangan analisis yang sesuai dengan asumsi metode. Ini bukan jaminan bahwa tepat $5\%$ dari daftar yang sedang diamati merupakan hasil salah.

Ketika semua hipotesis nol benar, setiap penemuan pasti positif palsu. Dalam keadaan khusus tersebut, FDR sama dengan FWER.

### 5. Prosedur Benjamini–Hochberg

Benjamini–Hochberg, disingkat BH, merupakan prosedur yang umum untuk mengendalikan FDR. Misalkan tingkat FDR target dinyatakan dengan $q$.

Langkahnya adalah:

1. Urutkan p-value menjadi $p_{(1)}\leq \cdots \leq p_{(m)}$.
2. Hitung ambang untuk setiap peringkat: $(i/m)q$.
3. Cari peringkat terbesar $k$ yang memenuhi $p_{(k)}\leq(k/m)q$.
4. Tolak seluruh hipotesis pada peringkat $1$ sampai $k$.

Jika tidak ada peringkat yang memenuhi syarat, tidak ada hipotesis yang ditolak. BH merupakan prosedur *step-up*: yang dicari adalah peringkat terbesar yang memenuhi syarat, bukan kegagalan pertama seperti pada Holm.

P-value tersesuaikan BH dapat ditulis:

$$
p^{\mathrm{BH}}_{(i)}
=
\min\left(
1,\;
\min_{j\geq i}\frac{m}{j}p_{(j)}
\right).
$$

Minimum dari peringkat tersebut sampai akhir memastikan nilai tersesuaikan tidak menurun ketika p-value mentah membesar. Karena itu, sekadar menghitung $mp_{(i)}/i$ tanpa tahap minimum kumulatif belum cukup.

BH memiliki jaminan pengendalian FDR untuk pengujian independen dan untuk bentuk ketergantungan positif tertentu. Adanya korelasi biologis tidak otomatis berarti jaminan tersebut selalu berlaku atau selalu gagal; struktur ketergantungannya perlu dipertimbangkan.

Prosedur Benjamini–Yekutieli, atau BY, memberikan pengendalian di bawah ketergantungan yang lebih umum, tetapi biasanya lebih konservatif. BY menggunakan faktor tambahan $H_m=\sum_{i=1}^{m}1/i$ pada ambang pengujian.

### 6. P-value tersesuaikan, q-value, dan ukuran efek

P-value tersesuaikan bukan probabilitas bahwa hipotesis nol benar. Pada BH, nilai ini menunjukkan tingkat FDR nominal terkecil ketika hipotesis tersebut akan ditolak oleh prosedur BH untuk keluarga pengujian yang sama.

Istilah **q-value** kadang dipakai secara longgar untuk nilai BH. Namun, metode estimasi q-value tertentu, seperti pendekatan Storey, dapat melibatkan estimasi proporsi hipotesis nol benar dan tidak identik dengan penyesuaian BH.

Signifikansi statistik juga berbeda dari kepentingan biologis. Perubahan ekspresi yang sangat kecil dapat signifikan pada data berukuran besar, sementara perubahan besar dapat belum signifikan karena ketidakpastian tinggi.

### 7. Miskonsepsi umum dan koreksinya

**Miskonsepsi:** “Jika ada 100 gen signifikan pada FDR $5\%$, tepat lima gen pasti positif palsu.”

**Koreksi:** FDR mengendalikan nilai harapan suatu proporsi, bukan jumlah kesalahan yang diketahui pada satu eksperimen. Jumlah positif palsu dalam daftar tertentu bisa lebih kecil atau lebih besar, dan identitasnya tidak diketahui hanya dari hasil BH.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perbandingan pendekatan

| Pendekatan | Besaran yang dikendalikan | Kegunaan utama | Catatan |
|---|---|---|---|
| Tanpa koreksi | Kesalahan per uji | Pengujian tunggal yang telah ditentukan | Tidak mengendalikan kesalahan keluarga |
| Bonferroni | FWER | Menghindari satu saja positif palsu | Sederhana, sering konservatif |
| Holm | FWER | Analisis konfirmatori | Setidaknya sekuat Bonferroni |
| BH | FDR | Penyaringan kandidat skala besar | Memerlukan kondisi ketergantungan yang sesuai |
| BY | FDR | Ketergantungan umum | Biasanya lebih konservatif daripada BH |

### Alur analisis pengujian berganda

```mermaid
flowchart TD
    A["Pertanyaan biologis"] --> B["Tentukan keluarga uji"]
    B --> C["Periksa desain dan model"]
    C --> D["Hitung p-value valid"]
    D --> E{"Target kesalahan"}
    E -->|FWER| F["Holm atau Bonferroni"]
    E -->|FDR| G["BH atau BY"]
    F --> H["Gabungkan ukuran efek"]
    G --> H
    H --> I["Prioritaskan kandidat"]
    I --> J["Validasi independen"]
```

**Cara membaca diagram:** Alur bergerak dari atas ke bawah, dimulai dari pertanyaan biologis hingga validasi kandidat. Simpul berbentuk belah ketupat menunjukkan pemilihan target kesalahan, sedangkan simpul lainnya merupakan tahap analisis. Diagram menyederhanakan proses nyata: pemilihan model, pemeriksaan asumsi, dan penanganan faktor perancu biasanya memerlukan evaluasi berulang, bukan sekadar satu langkah.

<a id="materi-4"></a>

## Contoh Konkret

### Input: sepuluh pengujian ekspresi gen

Misalkan suatu eksperimen membandingkan ekspresi gen antara kelompok perlakuan dan kontrol. Untuk contoh latihan ini, keluarga pengujian terdiri atas **sepuluh gen**, dan model statistik yang sesuai telah menghasilkan p-value berikut.

Target FDR ditetapkan sebelum analisis sebesar $q=0{,}05$. Nilai pada tabel bersifat ilustratif, bukan hasil eksperimen nyata.

| Gen | Peringkat $i$ | P-value mentah | Ambang BH $(i/10)0{,}05$ | P-value BH |
|---|---:|---:|---:|---:|
| A | 1 | 0,001 | 0,005 | 0,0100 |
| B | 2 | 0,004 | 0,010 | 0,0200 |
| C | 3 | 0,012 | 0,015 | 0,0400 |
| D | 4 | 0,021 | 0,020 | 0,0525 |
| E | 5 | 0,032 | 0,025 | 0,0640 |
| F | 6 | 0,200 | 0,030 | 0,3333 |
| G | 7 | 0,340 | 0,035 | 0,4857 |
| H | 8 | 0,510 | 0,040 | 0,6375 |
| I | 9 | 0,760 | 0,045 | 0,8444 |
| J | 10 | 0,930 | 0,050 | 0,9300 |

### Langkah dan hasil

P-value sudah diurutkan dari terkecil ke terbesar. Peringkat terbesar yang memenuhi ketentuan BH adalah $k=3$, karena $0{,}012\leq0{,}015$, sedangkan tidak ada peringkat berikutnya yang memenuhi ketentuan.

Dengan demikian, **gen A, B, dan C signifikan menurut BH** pada tingkat FDR $5\%$. Tanpa koreksi, gen A sampai E akan dinyatakan signifikan pada ambang $0{,}05$.

Sebagai pembanding, ambang Bonferroni adalah $0{,}05/10=0{,}005$. Hanya gen A dan B yang memenuhi ambang tersebut.

### Implementasi Python singkat

Kode berikut menggunakan `statsmodels` untuk menghitung hasil yang sama. Dalam R, operasi sepadan tersedia melalui `p.adjust(p, method = "BH")`.

```python
import numpy as np
from statsmodels.stats.multitest import multipletests

genes = np.array(list("ABCDEFGHIJ"))
p = np.array([
    0.001, 0.004, 0.012, 0.021, 0.032,
    0.200, 0.340, 0.510, 0.760, 0.930
])

reject, p_bh, _, _ = multipletests(
    p, alpha=0.05, method="fdr_bh"
)

print("Gen signifikan:", genes[reject].tolist())
print("P-value BH:", np.round(p_bh, 4))
```

Kode menghasilkan daftar gen signifikan `['A', 'B', 'C']`. Pada data yang tidak terurut, `multipletests` secara bawaan mengembalikan hasil sesuai urutan input.

### Interpretasi biologis

Ketiga gen tersebut merupakan kandidat perubahan ekspresi, bukan otomatis penyebab respons perlakuan. Kita masih perlu memeriksa arah perubahan, besarnya *log2 fold change*, variasi antarulangan biologis, serta kemungkinan efek kelompok eksperimen atau *batch*.

Gen D dan E tidak memenuhi kriteria setelah koreksi, tetapi ini tidak membuktikan bahwa keduanya tidak berubah. Bukti yang tersedia belum cukup untuk memasukkannya ke daftar penemuan pada prosedur dan ambang yang dipilih.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### RNA-seq dan data berformat biologis

Pada RNA-seq, berkas FASTQ dapat diproses menjadi penyelarasan SAM/BAM dan kemudian matriks hitungan gen. Pengujian ekspresi diferensial dilakukan pada matriks tersebut menggunakan model yang sesuai, bukan langsung pada sekuens mentah.

P-value yang dihasilkan perlu memperhitungkan desain eksperimen dan variasi biologis. Koreksi multiple testing tidak dapat memperbaiki p-value yang tidak valid akibat model salah atau pseudoreplikasi.

### Varian genom dan analisis pengayaan

Data VCF dapat menjadi masukan untuk pengujian hubungan varian dengan fenotipe. Korelasi antarvarian dan pilihan keluarga hipotesis memengaruhi rancangan pengendalian kesalahan.

Analisis pengayaan fungsi juga menguji banyak istilah atau jalur biologis. Karena kategori dapat berbagi gen, hasil-hasil pengujian saling bergantung; database seperti UniProt dan Ensembl membantu anotasi, tetapi tidak menggantikan evaluasi statistik.

### Penyaringan dan seleksi hasil

Menyaring gen berekspresi sangat rendah sebelum pengujian dapat meningkatkan efisiensi jika dilakukan dengan kriteria yang tepat. Agar jaminan FDR tetap berlaku, penyaringan tidak boleh sembarangan memilih fitur berdasarkan kekuatan bukti terhadap hipotesis yang sedang diuji.

Jika banyak kontras dianalisis, BH terpisah per kontras tidak otomatis mengendalikan FDR untuk seluruh gabungan hasil. Demikian pula, menambahkan ambang ukuran efek setelah BH tidak otomatis mempertahankan jaminan FDR yang sama untuk subset akhir; klaim harus mengikuti prosedur yang benar-benar digunakan.

<a id="materi-6"></a>

## Ringkasan

- Banyak pengujian memperbanyak kesempatan munculnya positif palsu.
- FWER membatasi peluang sedikitnya satu kesalahan, sedangkan FDR membatasi nilai harapan proporsi kesalahan di antara penemuan.
- Bonferroni dan Holm mengendalikan FWER; BH dan BY digunakan untuk FDR dengan kondisi yang berbeda.
- BH memakai p-value terurut dan peringkat terbesar yang memenuhi ambang.
- Hasil signifikan perlu dibaca bersama ukuran efek, kualitas desain, konteks biologis, dan validasi independen.
- Pengendalian kesalahan bergantung pada p-value yang valid serta definisi keluarga hipotesis yang tepat.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Dengan asumsi semua hipotesis nol benar dan pengujian independen, hitung peluang sedikitnya satu positif palsu untuk 20 pengujian pada $\alpha=0{,}05$. Mengapa nilainya berbeda dari $0{,}05$?
2. Sebuah analisis menguji 2.000 gen. Berapa ambang Bonferroni untuk FWER $0{,}05$, dan apa dampaknya terhadap kemampuan mendeteksi perubahan kecil?
3. Terapkan BH pada p-value $0{,}002$, $0{,}009$, $0{,}018$, $0{,}040$, dan $0{,}200$ dengan target FDR $0{,}05$. Hipotesis mana yang ditolak?
4. Mengapa pernyataan “p-value BH sebesar $0{,}03$ berarti peluang gen ini tidak berubah adalah $3\%$” tidak tepat?
5. Anda menguji ekspresi gen untuk tiga jaringan, lalu menggabungkan semua daftar signifikan yang diperoleh dari BH terpisah. Jelaskan masalah interpretasinya dan bagaimana keluarga hipotesis sebaiknya ditetapkan.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi R, `stats::p.adjust`** — penjelasan metode Bonferroni, Holm, BH, dan BY.
- **Dokumentasi statsmodels, `statsmodels.stats.multitest.multipletests`** — penerapan berbagai prosedur koreksi dengan Python.
- **Dokumentasi Bioconductor untuk DESeq2 dan edgeR** — pengujian ekspresi diferensial, penyaringan, dan interpretasi hasil RNA-seq.
- **Buku teks *An Introduction to Statistical Learning*** — landasan inferensi statistik dan pengujian berganda.
- **NCBI Bookshelf** — sumber pendukung mengenai statistika biomedis dan analisis data biologis.

---

<a id="materi-9"></a>

## Contoh Kode

Jalankan: `python Mathematics/07-Multiple-Testing/main.py`

<details><summary>Contoh output</summary>

```text
negatif = turun.
Contoh: log2FC = 1 berarti ekspresi dua kali lipat.

Gen        log2FC   p mentah     p Bonf     p Holm       p BH
-------------------------------------------------------------
GEN_A        1.80     0.0002     0.0024     0.0024     0.0024
GEN_B       -0.90     0.0140     0.1680     0.1120     0.0336
GEN_C        0.15     0.6000     1.0000     1.0000     0.6545
GEN_D       -1.40     0.0010     0.0120     0.0110     0.0060
GEN_E        0.65     0.0330     0.3960     0.1980     0.0566
GEN_F        1.10     0.0040     0.0480     0.0400     0.0160
GEN_G       -0.30     0.1200     1.0000     0.4800     0.1600
GEN_H        0.80     0.0090     0.1080     0.0810     0.0270
GEN_I       -0.55     0.0480     0.5760     0.2400     0.0720
GEN_J        0.05     0.9100     1.0000     1.0000     0.9100
GEN_K       -0.75     0.0210     0.2520     0.1470     0.0420
GEN_L        0.25     0.2500     1.0000     0.7500     0.3000

Keputusan: tolak H0 jika p yang bersangkutan <= 0.05.
Ambang Bonferroni pada p mentah: alpha/m = 0.004167.
  Tanpa koreksi :  8 penolakan H0 -> GEN_A, GEN_B, GEN_D, GEN_E, GEN_F, GEN_H, GEN_I, GEN_K
  Bonferroni    :  3 penolakan H0 -> GEN_A, GEN_D, GEN_F
  Holm          :  3 penolakan H0 -> GEN_A, GEN_D, GEN_F
  BH            :  6 penolakan H0 -> GEN_A, GEN_B, GEN_D, GEN_F, GEN_H, GEN_K

3. FWER, FDR, DAN BATAS INTERPRETASI
- V = jumlah positif palsu; R = seluruh penolakan H0.
- FWER = P(V >= 1): peluang sedikitnya satu positif palsu.
- FDR = E[V / max(R, 1)]: ekspektasi proporsi positif palsu.
  Ketika R = 0, proporsi positif palsu didefinisikan sebagai 0.
- Bonferroni dan Holm mengendalikan FWER untuk p-value valid,
  tanpa memerlukan independensi; Holm tidak lebih konservatif
  daripada Bonferroni dalam himpunan penolakan pada alpha yang sama.
- BH mengendalikan FDR pada q = 0.05 untuk p-value valid di bawah
  independensi atau jenis ketergantungan positif tertentu (PRDS).
  Ketergantungan arbitrer tidak otomatis memenuhi jaminan BH.
- FDR 5% bukan jaminan bahwa tepat 5% daftar ini salah, dan bukan
  probabilitas bahwa masing-masing gen terpilih merupakan temuan palsu.
- Status H0 sebenarnya tidak diketahui di contoh ini; V maupun
  proporsi positif palsu aktual tidak dapat dihitung dari p-value saja.
- p-value BH tersesuaikan di sini bukan estimasi q-value Storey.

4. ALUR ANALISIS YANG MENGURANGI BIAS SELEKSI
1) Tetapkan keluarga hipotesis, kontras, metode uji, dan ambang di awal.
2) Periksa desain, kualitas data, asumsi uji, dan
```

</details>
