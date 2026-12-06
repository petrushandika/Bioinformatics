# List Comprehension & Lambda

[Halaman utama](../../../README.md) · [Indeks Python](../../README.md) · [← Exception](../14-Exception/README.md)

Tuliskan transformasi dan penyaringan sederhana secara ringkas tanpa mengorbankan keterbacaan. Bab ini membandingkan comprehension, lambda, def, dan loop pada contoh sekuens serta ekspresi gen.

**Bekal awal:** List, loop, fungsi, dan validasi masukan.

**Target praktik:** Pilih bentuk kode yang paling mudah dibaca dan perhatikan penggunaan memori.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Mengapa Menggunakan List Comprehension?](#materi-1-mengapa-menggunakan-list-comprehension)
  - [2. Transformasi dan Penyaringan](#materi-2-transformasi-dan-penyaringan)
  - [3. Penyaringan Berbeda dari Ekspresi Kondisional](#materi-3-penyaringan-berbeda-dari-ekspresi-kondisional)
  - [4. List Comprehension Bersarang dan Penggunaan Memori](#materi-4-list-comprehension-bersarang-dan-penggunaan-memori)
  - [5. Apa Itu Lambda?](#materi-5-apa-itu-lambda)
  - [6. Lambda sebagai Kunci Pengurutan](#materi-6-lambda-sebagai-kunci-pengurutan)
  - [7. Hubungan dengan `map()` dan `filter()`](#materi-7-hubungan-dengan-map-dan-filter)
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

- Menulis *list comprehension* untuk membentuk, mentransformasi, dan menyaring list.
- Membedakan penyaringan elemen dari pemilihan nilai menggunakan ekspresi kondisional.
- Menulis fungsi `lambda` sederhana dan menggunakannya sebagai argumen fungsi lain.
- Memilih antara *list comprehension*, `lambda`, fungsi `def`, dan loop biasa berdasarkan keterbacaan serta kebutuhan.
- Menerapkan kedua konsep untuk pengolahan data bioinformatika sederhana, seperti sekuens DNA dan hasil pengukuran ekspresi gen.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-mengapa-menggunakan-list-comprehension"></a>

### 1. Mengapa Menggunakan List Comprehension?

Dalam pengolahan data, kita sering membuat list baru dari kumpulan data yang sudah ada. Misalnya, kita ingin menghitung panjang setiap sekuens:

```python
sekuens = ["ATGC", "AAA", "GCGCTA"]

panjang = []
for seq in sekuens:
    panjang.append(len(seq))

print(panjang)
```

Output:

```text
[4, 3, 6]
```

Pola ini dapat ditulis lebih ringkas dengan *list comprehension*:

```python
panjang = [len(seq) for seq in sekuens]
```

**List comprehension adalah ekspresi untuk membentuk list baru dengan menerapkan suatu ekspresi pada elemen-elemen iterable.** Iterable adalah objek yang dapat ditelusuri, seperti list, tuple, string, dictionary, atau objek berkas.

Bentuk dasarnya:

```python
[ekspresi for elemen in iterable]
```

Bagian-bagiannya:

- `iterable`: sumber elemen.
- `elemen`: nama variabel untuk setiap elemen yang sedang diproses.
- `ekspresi`: nilai yang dimasukkan ke list hasil.

Hasilnya tetap sebuah list biasa. List comprehension bukan struktur data baru, melainkan cara penulisan untuk membentuk list.

<a id="materi-2-transformasi-dan-penyaringan"></a>

### 2. Transformasi dan Penyaringan

**Transformasi** mengubah setiap elemen menjadi nilai lain. Contohnya, menyeragamkan sekuens menjadi huruf kapital:

```python
sekuens = ["atgc", "Ggta", "ttaa"]
sekuens_bersih = [seq.upper() for seq in sekuens]

print(sekuens_bersih)
```

Output:

```text
['ATGC', 'GGTA', 'TTAA']
```

**Penyaringan** hanya mempertahankan elemen yang memenuhi kondisi:

```python
sekuens = ["ATGC", "AAA", "GCGCTA"]
sekuens_panjang = [seq for seq in sekuens if len(seq) >= 4]
```

Hasilnya:

```text
['ATGC', 'GCGCTA']
```

Bentuk umumnya:

```python
[ekspresi for elemen in iterable if kondisi]
```

Kondisi diperiksa sebelum ekspresi hasil dievaluasi untuk elemen tersebut. Elemen yang tidak memenuhi kondisi tidak menghasilkan entri dalam list.

Transformasi dan penyaringan juga dapat digabungkan:

```python
data = [" atgc ", "", " gcta ", "   "]
sekuens_bersih = [
    seq.strip().upper()
    for seq in data
    if seq.strip()
]
```

`strip()` menghapus whitespace di awal dan akhir string. String kosong bernilai salah dalam pemeriksaan kondisi, sehingga baris kosong atau yang hanya berisi whitespace dilewati.

<a id="materi-3-penyaringan-berbeda-dari-ekspresi-kondisional"></a>

### 3. Penyaringan Berbeda dari Ekspresi Kondisional

Perhatikan perbedaan posisi `if`.

**Penyaringan di belakang** menentukan apakah elemen dimasukkan:

```python
nilai = [2, 5, 8]
hasil = [x for x in nilai if x >= 5]

print(hasil)
```

Output:

```text
[5, 8]
```

**Ekspresi kondisional di depan** menentukan nilai apa yang dimasukkan:

```python
label = ["tinggi" if x >= 5 else "rendah" for x in nilai]

print(label)
```

Output:

```text
['rendah', 'tinggi', 'tinggi']
```

Bentuk umumnya:

```python
[nilai_jika_benar if kondisi else nilai_jika_salah
 for elemen in iterable]
```

Pada bentuk kedua, setiap elemen sumber menghasilkan satu elemen keluaran. Sebaliknya, penyaringan dapat membuat jumlah elemen keluaran lebih sedikit.

Keduanya boleh digabungkan, tetapi hindari ekspresi yang terlalu panjang. Kode ringkas tidak selalu lebih mudah dipahami.

<a id="materi-4-list-comprehension-bersarang-dan-penggunaan-memori"></a>

### 4. List Comprehension Bersarang dan Penggunaan Memori

List comprehension dapat memiliki lebih dari satu klausa `for`. Contohnya, meratakan matriks menjadi satu list:

```python
matriks = [
    [10, 12, 15],
    [7, 9, 11]
]

rata = [nilai for baris in matriks for nilai in baris]
print(rata)
```

Output:

```text
[10, 12, 15, 7, 9, 11]
```

Urutan klausa `for` mengikuti urutan loop biasa:

```python
rata = []
for baris in matriks:
    for nilai in baris:
        rata.append(nilai)
```

Jangan tertukar dengan membentuk list bersarang:

```python
dua_kali = [[nilai * 2 for nilai in baris] for baris in matriks]
```

Kode tersebut mempertahankan struktur baris, bukan meratakannya.

List comprehension membentuk seluruh list hasil di memori. Untuk data besar yang hanya perlu diproses satu per satu, pertimbangkan *generator expression*:

```python
total_panjang = sum(len(seq) for seq in sekuens)
```

Ekspresi di dalam `sum()` menghasilkan nilai sesuai kebutuhan tanpa membuat list panjang perantara. Namun, list sumber `sekuens` tetap menggunakan memori.

Untuk alur yang memerlukan banyak percabangan, penanganan exception per elemen, atau beberapa tindakan sekaligus, loop biasa biasanya lebih jelas.

<a id="materi-5-apa-itu-lambda"></a>

### 5. Apa Itu Lambda?

`lambda` digunakan untuk membuat fungsi tanpa deklarasi `def`. Bentuk umumnya:

```python
lambda parameter: ekspresi
```

Contoh:

```python
kuadrat = lambda x: x ** 2
print(kuadrat(4))
```

Output:

```text
16
```

Bentuk tersebut setara secara tujuan dengan:

```python
def kuadrat(x):
    return x ** 2
```

Tubuh `lambda` hanya berupa **satu ekspresi**, dan nilai ekspresi itu otomatis dikembalikan. Tidak diperlukan kata kunci `return`.

Lambda dapat menerima beberapa parameter:

```python
selisih = lambda awal, akhir: akhir - awal
print(selisih(10, 17))
```

Outputnya adalah `7`.

Lambda tidak cocok untuk fungsi yang memerlukan beberapa pernyataan, seperti penugasan biasa, loop `for` sebagai pernyataan, atau blok `try-except`. Ekspresi kondisional tetap dapat digunakan karena merupakan ekspresi:

```python
kategori = lambda x: "lolos" if x >= 10 else "tidak lolos"
```

Untuk fungsi yang digunakan berulang kali, memerlukan dokumentasi, atau berisi aturan validasi, `def` biasanya lebih baik. Pemberian nama pada lambda di atas berguna untuk demonstrasi; dalam kode nyata, lambda paling sering dipakai langsung sebagai argumen fungsi lain.

<a id="materi-6-lambda-sebagai-kunci-pengurutan"></a>

### 6. Lambda sebagai Kunci Pengurutan

Salah satu penggunaan lambda yang paling praktis adalah pada parameter `key` milik `sorted()`.

```python
sekuens = ["ATGC", "AA", "GCGCTA"]
urut = sorted(sekuens, key=lambda seq: len(seq))

print(urut)
```

Output:

```text
['AA', 'ATGC', 'GCGCTA']
```

Fungsi `key` menghasilkan nilai pembanding bagi setiap elemen. Elemen yang dikembalikan tetap sekuens asli, bukan panjangnya.

Karena `len` sendiri sudah merupakan fungsi, contoh itu dapat ditulis lebih sederhana:

```python
urut = sorted(sekuens, key=len)
```

Lambda lebih berguna ketika nilai pembanding harus diambil dari bagian tertentu:

```python
gen = [
    {"id": "GEN_A", "ekspresi": 12.5},
    {"id": "GEN_B", "ekspresi": 3.2},
    {"id": "GEN_C", "ekspresi": 20.0}
]

urut = sorted(
    gen,
    key=lambda item: item["ekspresi"],
    reverse=True
)

print([item["id"] for item in urut])
```

Output:

```text
['GEN_C', 'GEN_A', 'GEN_B']
```

`sorted()` menghasilkan list baru. Sebaliknya, metode `list.sort()` mengubah list asal dan mengembalikan `None`.

<a id="materi-7-hubungan-dengan-map-dan-filter"></a>

### 7. Hubungan dengan `map()` dan `filter()`

Lambda juga dapat digunakan bersama `map()` dan `filter()`:

```python
angka = [1, 2, 3, 4]

kuadrat = list(map(lambda x: x ** 2, angka))
genap = list(filter(lambda x: x % 2 == 0, angka))
```

Padanannya dengan list comprehension:

```python
kuadrat = [x ** 2 for x in angka]
genap = [x for x in angka if x % 2 == 0]
```

Dalam Python 3, `map()` dan `filter()` menghasilkan iterator. Pemanggilan `list()` pada contoh tersebut mengumpulkan hasilnya menjadi list.

Untuk transformasi dan penyaringan sederhana, list comprehension sering lebih mudah dibaca. Lambda bukan syarat untuk menggunakan `map()` atau `filter()`; fungsi yang dibuat dengan `def` juga dapat diberikan.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

| Kebutuhan | Bentuk yang sesuai | Catatan |
|---|---|---|
| Mengubah setiap elemen | `[f(x) for x in data]` | Menghasilkan list baru |
| Memilih sebagian elemen | `[x for x in data if kondisi]` | Jumlah hasil dapat berkurang |
| Memberi label setiap elemen | `[a if kondisi else b for x in data]` | Satu hasil per elemen |
| Mengurutkan berdasarkan atribut | `sorted(data, key=lambda x: ...)` | Elemen asli tetap dipertahankan |
| Menjalankan logika bertahap | Loop dan fungsi `def` | Lebih mudah diuji dan dibaca |
| Mengolah nilai secara bertahap | Generator expression | Menghindari list hasil perantara |

Diagram berikut menggambarkan pemrosesan `[f(x) for x in data if kondisi(x)]`:

```mermaid
flowchart TD
    A[Mulai] --> B[Siapkan list hasil]
    B --> C{Ada elemen berikut?}
    C -- Ya --> D[Ambil elemen x]
    D --> E{Kondisi terpenuhi?}
    E -- Ya --> F[Hitung f dari x]
    F --> G[Tambahkan ke hasil]
    G --> C
    E -- Tidak --> C
    C -- Tidak --> H[Kembalikan list hasil]
```

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

Berikut contoh penyaringan dan pengurutan data sekuens berdasarkan persentase GC. Data ini adalah data ilustratif, bukan hasil eksperimen.

```python
rekaman = [
    {"id": "seq1", "seq": "ATGCGC"},
    {"id": "seq2", "seq": "ATAT"},
    {"id": "seq3", "seq": "GGCCAA"},
    {"id": "seq4", "seq": "GC"}
]
```

Untuk contoh ini, kita hanya menerima DNA tidak kosong yang tersusun dari `A`, `C`, `G`, dan `T`.

```python
def persen_gc(seq):
    seq = seq.upper()

    if not seq or set(seq) - set("ACGT"):
        raise ValueError("Sekuens harus tidak kosong dan hanya berisi ACGT.")

    return 100 * (seq.count("G") + seq.count("C")) / len(seq)
```

Selanjutnya, pilih sekuens dengan panjang minimal empat nukleotida dan hitung persentase GC-nya:

```python
hasil = [
    {
        "id": item["id"],
        "panjang": len(item["seq"]),
        "gc": persen_gc(item["seq"])
    }
    for item in rekaman
    if len(item["seq"]) >= 4
]
```

Urutkan dari persentase GC tertinggi:

```python
hasil_urut = sorted(
    hasil,
    key=lambda item: item["gc"],
    reverse=True
)

for item in hasil_urut:
    print(
        f"{item['id']}: panjang={item['panjang']}, "
        f"GC={item['gc']:.1f}%"
    )
```

Output:

```text
seq1: panjang=6, GC=66.7%
seq3: panjang=6, GC=66.7%
seq2: panjang=4, GC=0.0%
```

`seq4` tidak disertakan karena panjangnya kurang dari empat. `seq1` dan `seq3` memiliki nilai GC yang sama. Pengurutan Python bersifat **stabil**, sehingga urutan relatif elemen dengan kunci yang sama tetap mengikuti urutan masukan.

Contoh ini memisahkan tanggung jawab: fungsi `def` melakukan perhitungan dan validasi, list comprehension membentuk hasil, sedangkan lambda menentukan kunci pengurutan.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

### Pembersihan dan Validasi Sekuens

Data sekuens dapat memuat huruf kecil, whitespace, atau simbol ambigu. List comprehension membantu menyeragamkan penulisan, tetapi aturan pembersihan harus ditentukan secara biologis.

Misalnya, `N` merupakan simbol untuk basa yang tidak diketahui atau tidak ditentukan. Menghapusnya secara sembarangan dapat mengubah panjang dan koordinat sekuens. Penolakan simbol `N` dalam contoh sebelumnya adalah **kebijakan validasi latihan**, bukan aturan universal untuk semua data DNA.

Untuk sekuens yang hanya berisi ACGT, persentase GC dihitung sebagai:

$$
\mathrm{GC}\% =
\frac{n_G + n_C}{n_A + n_C + n_G + n_T}
\times 100
$$

Jika terdapat simbol ambigu, kebijakan penyebut dan perlakuan terhadap simbol tersebut harus dijelaskan. Jangan membandingkan hasil dari metode yang definisinya berbeda tanpa pemeriksaan.

### Penyaringan Data Ekspresi Gen

List comprehension dapat memilih gen berdasarkan ambang pengukuran:

```python
gen_terpilih = [
    item["id"]
    for item in gen
    if item["ekspresi"] >= 10
]
```

Namun, ambang `10` di sini hanya contoh pemrograman. Interpretasi biologis bergantung pada satuan, normalisasi, rancangan eksperimen, dan metode analisis. Nilai ekspresi tinggi saja tidak membuktikan bahwa suatu gen mengalami ekspresi diferensial yang signifikan.

### Pengolahan Berkas dan Dataset Besar

Setelah mempelajari File I/O, mahasiswa dapat menggunakan list comprehension untuk membaca daftar ID, satu ID per baris:

```python
with open("id_gen.txt", encoding="utf-8") as berkas:
    id_gen = [baris.strip() for baris in berkas if baris.strip()]
```

Contoh ini bukan pembaca FASTA. Berkas FASTA memiliki header dan dapat menyimpan satu sekuens dalam beberapa baris, sehingga memerlukan logika penguraian yang sesuai.

Pada dataset besar, pertimbangkan pembacaan bertahap, generator, dan pustaka yang sesuai seperti Biopython. Ringkasnya kode tidak menjamin penggunaan memori yang rendah.

<a id="materi-ringkasan"></a>

## Ringkasan

- List comprehension membentuk list melalui transformasi, penyaringan, atau gabungan keduanya.
- `if` setelah klausa `for` menyaring elemen; `if-else` sebelum `for` memilih nilai keluaran.
- Urutan beberapa klausa `for` mengikuti urutan loop bersarang biasa.
- Lambda membuat fungsi singkat dengan satu ekspresi, terutama berguna sebagai argumen seperti `key` pada `sorted()`.
- Gunakan `def` dan loop biasa ketika logika membutuhkan validasi, penanganan kesalahan, atau beberapa langkah.
- Dalam bioinformatika, keputusan tentang simbol ambigu, ambang penyaringan, dan ukuran data sama pentingnya dengan sintaks Python.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Diberikan `sekuens = ["AT", "GCGC", "AATTGC", "G"]`. Gunakan list comprehension untuk menghasilkan panjang sekuens yang panjangnya minimal empat. Tuliskan hasilnya.

2. Jelaskan perbedaan hasil `[x for x in range(6) if x % 2 == 0]` dan `["genap" if x % 2 == 0 else "ganjil" for x in range(6)]`. Mengapa panjang kedua hasil berbeda?

3. Diberikan `data = [("GEN_A", 8.0), ("GEN_B", 15.0), ("GEN_C", 4.0)]`. Gunakan `sorted()` dan lambda untuk mengurutkan data berdasarkan nilai numerik dari terbesar ke terkecil.

4. Buat fungsi `def` untuk menghitung persentase GC pada DNA ACGT tidak kosong. Gunakan list comprehension untuk menghitung GC beberapa sekuens. Jelaskan apa yang terjadi jika salah satu sekuens tidak valid.

5. Sebuah berkas besar memuat satu ID gen per baris. Anda hanya perlu menghitung jumlah ID tidak kosong, bukan menyimpannya. Pilih antara list comprehension, generator expression, atau loop biasa, lalu jelaskan dan tuliskan implementasinya.

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- **Dokumentasi resmi Python — Python Tutorial, “Data Structures”**: list comprehension dan struktur data.
- **Dokumentasi resmi Python — Python Tutorial, “More Control Flow Tools”**: fungsi dan ekspresi lambda.
- **Dokumentasi resmi Python — Sorting HOWTO**: parameter `key`, pengurutan stabil, dan pengurutan bertingkat.
- **Dokumentasi resmi Python — Built-in Functions**: perilaku `sorted()`, `map()`, `filter()`, dan `sum()`.
- **Biopython Tutorial & Cookbook**: representasi sekuens, pembacaan berkas biologis, dan pengolahan data sekuens.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Python/01-Basics/15-Comprehension/main.py`

<details><summary>Contoh output</summary>

```text
LIST COMPREHENSION & LAMBDA — Python

=== 1. Membentuk, mentransformasi, dan menyaring list ===
Data mentah: [' atgc ', '', ' aaa ', ' GCGCTA ', '   ', 'ttaa']
DNA kapital tanpa entri kosong: ['ATGC', 'AAA', 'GCGCTA', 'TTAA']
Panjang DNA memakai loop:         [4, 3, 6, 4]
Panjang DNA memakai comprehension: [4, 3, 6, 4]
Hasil keduanya sama: True
DNA dengan panjang >= 4 basa: ['ATGC', 'GCGCTA', 'TTAA']
List asal tetap tidak berubah: [' atgc ', '', ' aaa ', ' GCGCTA ', '   ', 'ttaa']

=== 2. Penyaringan vs ekspresi kondisional ===
Nilai ekspresi gen (unit contoh): [2, 5, 8]
Filter >= 5: [5, 8] -> hanya elemen yang lolos
Label tiap nilai: ['rendah', 'tinggi', 'tinggi'] -> semua elemen mendapat label
Jumlah elemen: asal=3, filter=2, label=3

=== 3. Lambda sebagai argumen sorted, map, dan filter ===
Data (nama gen, ekspresi): [('BRCA1', 8.0), ('TP53', 2.0), ('ACTB', 8.0), ('GAPDH', 5.0)]
Urutan ekspresi tertinggi; nilai seri menurut nama: [('ACTB', 8.0), ('BRCA1', 8.0), ('GAPDH', 5.0), ('TP53', 2.0)]
Data asal tidak berubah oleh sorted: [('BRCA1', 8.0), ('TP53', 2.0), ('ACTB', 8.0), ('GAPDH', 5.0)]
map + lambda, ekspresi dikali 2 (simulasi): [('BRCA1', 16.0), ('TP53', 4.0), ('ACTB', 16.0), ('GAPDH', 10.0)]
filter + lambda, ekspresi >= 5: [('BRCA1', 8.0), ('ACTB', 8.0), ('GAPDH', 5.0)]
Filter setara dengan comprehension: [('BRCA1', 8.0), ('ACTB', 8.0), ('GAPDH', 5.0)]
Lambda tidak memiliki nama fungsi dan hanya berisi satu ekspresi.

=== 4. Penerapan: ringkasan kandungan GC ===
DNA diurutkan menurut persentase GC tertinggi:
  GCGCTA | panjang=6 basa | GC= 66.67% | GC tinggi
  ATGC   | panjang=4 basa | GC= 50.00% | GC tinggi
  AAA    | panjang=3 basa | GC=  0.00% | GC rendah
  TTAA   | panjang=4 basa | GC=  0.00% | GC rendah
DNA dengan GC >= 50%: ['ATGC', 'GCGCTA']

=== 5. Panduan memilih bentuk kode ===
- Comprehension: membentuk list melalui transformasi/filter sederhana.
- Lambda: fungsi satu ekspresi singkat, misalnya kunci pengurutan.
- def: logika bernama yang digunakan ulang atau memerlukan validasi.
- Loop biasa: banyak langkah, percabangan rumit, atau pencetakan.
- Utamakan keterbacaan; jangan membuat comprehension terlalu kompleks.
```

</details>
