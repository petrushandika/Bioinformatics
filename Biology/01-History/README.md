<a id="top"></a>

# Sejarah Biologi & Bioinformatika

[Beranda](../../README.md) · [← Indeks materi](../../README.md) · [Struktur Sel →](../02-Cell-Structure/README.md)

> **Inti bab:** Perkembangan bioinformatika menghubungkan penemuan biologis, basis data, dan metode komputasi—bukan satu penemuan tunggal.

<details>
<summary>Daftar isi</summary>

- [Gambaran dan Cara Belajar](#bagian-1)
- [Apa itu Biologi?](#bagian-2)
- [Garis Waktu Sejarah Biologi](#bagian-3)
- [Sejarah Bioinformatika](#bagian-4)
- [Mengapa Bioinformatika Penting?](#bagian-5)
- [Pertanyaan Latihan](#bagian-6)
- [Bacaan Selanjutnya](#bagian-7)

</details>

<a id="bagian-1"></a>

## Gambaran dan Cara Belajar

Telusuri bagaimana pengamatan sel berkembang menjadi analisis genom. Gunakan garis waktu untuk mengaitkan penemuan biologis dengan metode komputasi, lalu uji pemahaman melalui pertanyaan latihan.

<a id="bagian-2"></a>

## Apa itu Biologi?

**Biologi** adalah ilmu pengetahuan yang mempelajari makhluk hidup — struktur, fungsi, pertumbuhan, asal-usul, evolusi, dan distribusinya. Kata "biologi" berasal dari bahasa Yunani: *bios* (kehidupan) dan *logos* (ilmu).

---

<a id="bagian-3"></a>

## Garis Waktu Sejarah Biologi

### Era Kuno (sebelum 1600 M)

| Tokoh | Tahun | Kontribusi |
|-------|-------|-----------|
| Aristoteles | 384–322 SM | Mengklasifikasikan > 500 spesies hewan; dianggap "Bapak Biologi" |
| Theophrastus | 371–287 SM | Mengklasifikasikan tumbuhan; "Bapak Botani" |
| Hippocrates | 460–370 SM | Dasar-dasar ilmu kedokteran |
| Galen | 129–216 M | Anatomi dan fisiologi manusia |

### Era Renaisans (1500–1700 M)

| Tokoh | Tahun | Kontribusi |
|-------|-------|-----------|
| Andreas Vesalius | 1543 | *De Humani Corporis Fabrica* — anatomi manusia modern |
| William Harvey | 1628 | Menemukan sirkulasi darah |
| Antonie van Leeuwenhoek | 1674 | Menemukan mikroorganisme menggunakan mikroskop |
| Robert Hooke | 1665 | Menemukan sel dari sayatan gabus |

### Era Modern Awal (1700–1900 M)

| Tokoh | Tahun | Kontribusi |
|-------|-------|-----------|
| Carl Linnaeus | 1735 | Sistem klasifikasi binomial nomenklatur |
| Charles Darwin | 1859 | Teori Evolusi melalui Seleksi Alam (*On the Origin of Species*) |
| Gregor Mendel | 1865 | Hukum pewarisan sifat (genetika) |
| Louis Pasteur | 1860s | Teori kuman penyakit; pasteurisasi |
| Robert Koch | 1876 | Mengidentifikasi bakteri penyebab penyakit |

### Era Biologi Molekuler (1900–2000 M)

| Tokoh | Tahun | Kontribusi |
|-------|-------|-----------|
| Thomas Hunt Morgan | 1910 | Bukti pewarisan terpaut kromosom melalui penelitian lalat buah |
| Avery, MacLeod & McCarty | 1944 | Bukti DNA sebagai prinsip transformasi pada pneumokokus |
| Watson & Crick; data Franklin & Wilkins | 1953 | Model heliks ganda DNA yang didukung data difraksi sinar-X |
| Frederick Sanger | 1977 | Metode sekuensing DNA terminasi rantai |
| Human Genome Project | 1990–2003 | Penyusunan sekuens referensi genom manusia; masih menyisakan celah |

---

<a id="bagian-4"></a>

## Sejarah Bioinformatika

### Apa itu Bioinformatika?

**Bioinformatika** adalah bidang ilmu yang menggabungkan biologi, ilmu komputer, matematika, dan statistik untuk menganalisis dan menginterpretasikan data biologis, terutama data sekuens DNA, RNA, dan protein.

### Garis Waktu Bioinformatika

```mermaid
flowchart TD
    Y1965["1965 — Dayhoff menerbitkan Atlas of Protein Sequence and Structure"]
    Y1970["1970 — Needleman–Wunsch untuk alignment global"]
    Y1971["1971 — Protein Data Bank didirikan"]
    Y1982["1982 — GenBank mulai beroperasi"]
    Y1984["1984 — Protein Information Resource dibentuk"]
    Y1988["1988 — NCBI didirikan"]
    Y1990["1990 — BLAST dipublikasikan"]
    Y1993["1993 — ExPASy diluncurkan"]
    Y2001["2001 — Draf genom manusia dipublikasikan"]
    Y2003["2003 — Human Genome Project selesai"]
    Y2005["2005 — Sekuensing generasi berikutnya mulai dikomersialkan"]
    Y2010["2010 — Publikasi fase pilot 1000 Genomes Project"]
    Y2020["2020 — AlphaFold2 menunjukkan kemajuan besar pada CASP14"]
    Y2022["2022 — AlphaFold DB diperluas menjadi lebih dari 200 juta prediksi"]
    Y1965 --> Y1970 --> Y1971 --> Y1982 --> Y1984 --> Y1988 --> Y1990 --> Y1993 --> Y2001 --> Y2003 --> Y2005 --> Y2010 --> Y2020 --> Y2022
```

### Tokoh Kunci Bioinformatika

| Tokoh | Kontribusi |
|-------|-----------|
| Margaret Dayhoff | Pioneer database protein & scoring matrix (PAM) |
| Saul Needleman & Christian Wunsch | Algoritma global alignment (1970) |
| Temple Smith & Michael Waterman | Algoritma local alignment (1981) |
| Stephen Altschul | Mengembangkan BLAST (1990) |
| Eric Lander | Salah satu pemimpin pusat sekuensing Human Genome Project |
| Demis Hassabis & John Jumper | AlphaFold — AI untuk prediksi struktur protein |

---

<a id="bagian-5"></a>

## Mengapa Bioinformatika Penting?

1. **Data biologis terus bertambah** — laju pertumbuhan berbeda menurut basis data dan teknologi pengukuran
2. **Analisis manual tidak mungkin** — 1 genom manusia = ~3 miliar pasangan basa
3. **Aplikasi nyata:**
   - Pengembangan obat & vaksin
   - Diagnosis penyakit genetik
   - Pertanian presisi
   - Forensik DNA
   - Studi evolusi & keanekaragaman hayati

---

<a id="bagian-6"></a>

## Pertanyaan Latihan

1. Siapa yang pertama kali mengamati sel dan menggunakan istilah "cell"?
2. Apa perbedaan antara biologi klasik dan bioinformatika?
3. Tahun berapa Human Genome Project dimulai dan selesai?
4. Apa yang dimaksud dengan algoritma BLAST?
5. Mengapa sekuensing DNA membutuhkan komputasi?

---

<a id="bagian-7"></a>

## Bacaan Selanjutnya

- [Molecular Biology of the Cell — Alberts et al.](https://www.ncbi.nlm.nih.gov/books/NBK21054/)
- [NCBI Bookshelf: koleksi buku biomedis](https://www.ncbi.nlm.nih.gov/books/)
- [Lanjut ke: Struktur Sel →](../02-Cell-Structure/README.md)

---

[↑ Atas](#top) · [Beranda](../../README.md) · [← Indeks materi](../../README.md) · [Struktur Sel →](../02-Cell-Structure/README.md)
