# Latihan Dasar Python

[Kembali ke halaman utama](../README.md)

Mulai dari sintaks dasar, lanjutkan ke fungsi dan struktur data, lalu susun program kecil yang dapat diuji. Latihan 01–07 memakai contoh umum; materi 08–15 menghubungkannya dengan sekuens sintetis dan data biologis ilustratif. Semua contoh adalah bahan belajar, bukan pipeline analisis sekuens siap pakai.

**Navigasi:** [Urutan latihan](#urutan-latihan) · [Menjalankan](#menjalankan) · [Cara berlatih](#cara-berlatih)

## Urutan Latihan

```mermaid
flowchart TD
    A["01–07: Sintaks dan percabangan"] --> B["08–09: Fungsi dan berkas"]
    B --> C["10–11: Koleksi data"]
    C --> D["12: Perulangan"]
    D --> E["13–14: Objek dan exception"]
    E --> F["15: Transformasi ringkas"]
```

| Latihan | Fokus | Perilaku saat dijalankan |
|---|---|---|
| [01 — Intro](01-Basics/01-Intro/main.py) | `print` dan menjalankan skrip | Mencetak dua pesan pengantar. |
| [02 — Komentar](01-Basics/02-Comment/main.py) | Komentar dan string literal | Tidak mencetak output. String tiga kutip bukan sintaks komentar khusus. |
| [03 — Variabel](01-Basics/03-Variable/main.py) | Assignment, pembaruan nilai, case sensitivity | Mencetak nilai sebelum/sesudah perubahan. |
| [04 — Tipe data](01-Basics/04-Data-Type/main.py) | `int`, `float`, `str`, `bool` | Mencetak contoh tiap tipe. |
| [05 — String](01-Basics/05-String/main.py) | Index, slice, method, formatting | Mencetak hasil manipulasi teks. |
| [06 — Operator](01-Basics/06-Operator/main.py) | Aritmetika, perbandingan, logika, membership | Mencetak hasil operasi. |
| [07 — Control flow](01-Basics/07-Control-Program/main.py) | `if`, `elif`, nested condition, `match` | Meminta input interaktif; masukkan angka valid untuk pertanyaan numerik. |

### Materi lanjutan yang sudah tersedia

| Materi | Praktik utama | Yang perlu diperiksa |
|---|---|---|
| [08 — Fungsi & modul](01-Basics/08-Function/README.md) | Fungsi GC yang dapat digunakan ulang | `return` berbeda dari `print()` |
| [09 — File I/O](01-Basics/09-File-IO/README.md) | CSV, FASTA, dan jalur berkas | Demo skrip memakai memori, bukan berkas nyata |
| [10 — List & tuple](01-Basics/10-List-Tuple/README.md) | Urutan rekaman sekuens | Mutabilitas, alias, dan salinan |
| [11 — Dictionary & set](01-Basics/11-Dict-Set/README.md) | Frekuensi basa dan daftar gen | Kunci, keunikan, dan operasi himpunan |
| [12 — Loop](01-Basics/12-Loop/README.md) | Penelusuran basa dan pencarian motif | Kondisi berhenti dan batas indeks |
| [13 — OOP](01-Basics/13-OOP/README.md) | Objek sekuens dan sampel | Validasi dan referensi objek |
| [14 — Exception](01-Basics/14-Exception/README.md) | Penanganan masukan tidak valid | Tangkap jenis kegagalan yang tepat |
| [15 — Comprehension & lambda](01-Basics/15-Comprehension/README.md) | Transformasi, filter, dan pengurutan | Utamakan keterbacaan |

> [!TIP]
> Jika loop pada bab File I/O atau Koleksi masih membingungkan, baca bab 12 lebih dahulu, lalu kembali ke contohnya. Urutan nomor bukan syarat untuk membaca satu arah.

## Menjalankan

Dari root repo, dengan Python **3.10+**:

```bash
python3 Python/01-Basics/01-Intro/main.py
python3 Python/01-Basics/07-Control-Program/main.py
```

Tidak diperlukan package tambahan. Gunakan data fiktif untuk semua input. Contoh login dengan nilai hardcoded hanya demonstrasi percabangan, bukan autentikasi yang aman. Beberapa contoh memakai titik koma; Python tidak mewajibkannya pada akhir baris.

## Cara Berlatih

1. Prediksi output sebelum menjalankan kode.
2. Ubah satu nilai, jalankan lagi, lalu jelaskan perubahan hasilnya.
3. Untuk string, coba sekuens sintetis `ACGTACGT`: hitung panjang dan jumlah `G` tanpa mengklaimnya sebagai data organisme nyata.
4. Bedakan error sintaks, error input, dan hasil logika yang tidak sesuai harapan.

Materi 08–15 sudah tersedia dan mengikuti [manifest kurikulum](../scripts/curriculum.json). Tujuh latihan awal belum menjadi entri manifest sehingga tidak menaikkan angka progress kategori Python. Progress menunjukkan ketersediaan materi, bukan penguasaan peserta.

Referensi: [Python Tutorial](https://docs.python.org/3/tutorial/).
