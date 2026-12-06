# Loop (For & While) dalam Python

[Halaman utama](../../../README.md) · [Indeks Python](../../README.md) · [← Dict-Set](../11-Dict-Set/README.md) · [OOP →](../13-OOP/README.md)

Satu aturan dapat diterapkan ke banyak basa, record, atau sampel melalui perulangan. Ikuti contoh dari penelusuran iterable hingga pencarian motif yang memperhatikan batas indeks.

**Bekal awal:** String, list, dictionary, dan percabangan; kembali ke contoh File I/O sesudah bab ini.

**Target praktik:** Pilih for atau while, lalu pastikan setiap loop dapat berhenti dengan benar.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Mengapa membutuhkan loop?](#materi-1-mengapa-membutuhkan-loop)
  - [2. Loop `for`: menelusuri elemen suatu iterable](#materi-2-loop-for-menelusuri-elemen-suatu-iterable)
  - [3. Menggunakan `range()` dan `enumerate()`](#materi-3-menggunakan-range-dan-enumerate)
  - [4. Loop `while`: mengulang selama kondisi benar](#materi-4-loop-while-mengulang-selama-kondisi-benar)
  - [5. Mengendalikan loop dengan `break`, `continue`, dan `else`](#materi-5-mengendalikan-loop-dengan-break-continue-dan-else)
  - [6. Akumulator dan loop bersarang](#materi-6-akumulator-dan-loop-bersarang)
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

Setelah mempelajari materi ini, mahasiswa mampu:

1. Menjelaskan perbedaan penggunaan loop `for` dan `while` dalam Python.
2. Menggunakan loop untuk mengolah string, list, dictionary, dan data dari berkas.
3. Mengendalikan perulangan menggunakan kondisi, `break`, dan `continue`.
4. Mengenali kesalahan umum, seperti loop tak berujung dan kekeliruan batas indeks.
5. Menerapkan loop untuk tugas bioinformatika sederhana, seperti menghitung komposisi basa dan mencari motif DNA.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-mengapa-membutuhkan-loop"></a>

### 1. Mengapa membutuhkan loop?

Loop atau perulangan menjalankan suatu blok kode secara berulang tanpa menuliskan instruksi yang sama berkali-kali. Setiap satu kali pelaksanaan blok disebut **iterasi**.

Misalnya, kita ingin menampilkan setiap basa dalam sekuens DNA. Tanpa loop, kita harus mengakses setiap posisi secara terpisah. Cara tersebut tidak praktis karena panjang sekuens dapat bervariasi.

```python
dna = "ATGC"

for basa in dna:
    print(basa)
```

Output:

```text
A
T
G
C
```

Pada setiap iterasi, variabel `basa` menerima satu karakter berikutnya dari string `dna`.

Python menggunakan **indentasi** untuk menentukan blok kode yang diulang. Secara konvensional, gunakan empat spasi.

```python
for basa in "ATG":
    print(basa)          # Diulang untuk setiap basa

print("Selesai")         # Dijalankan setelah loop selesai
```

Indentasi bukan sekadar penataan tampilan, tetapi bagian dari sintaks Python.

<a id="materi-2-loop-for-menelusuri-elemen-suatu-iterable"></a>

### 2. Loop `for`: menelusuri elemen suatu iterable

Loop `for` digunakan untuk mengambil elemen dari suatu **iterable**, yaitu objek yang dapat ditelusuri satu per satu. Contohnya adalah string, list, tuple, dictionary, set, objek berkas, dan `range`.

Sintaks dasarnya:

```python
for elemen in iterable:
    # Instruksi yang diulang
    print(elemen)
```

Loop `for` tidak selalu membutuhkan jumlah iterasi yang diketahui sebelumnya. Hal yang penting adalah tersedianya iterable yang dapat ditelusuri.

Contoh menggunakan list:

```python
spesies = ["Homo sapiens", "Mus musculus", "Danio rerio"]

for nama in spesies:
    print(nama)
```

Saat menelusuri dictionary secara langsung, nilai yang diperoleh adalah **key**. Gunakan `.items()` jika membutuhkan pasangan key dan value.

```python
panjang_gen = {"gen_A": 1200, "gen_B": 850, "gen_C": 1500}

for nama, panjang in panjang_gen.items():
    print(nama, panjang)
```

Dictionary mempertahankan urutan penyisipan pada Python modern. Sebaliknya, jangan mengandalkan urutan iterasi set karena set tidak menjamin urutan penyisipan.

<a id="materi-3-menggunakan-range-dan-enumerate"></a>

### 3. Menggunakan `range()` dan `enumerate()`

Fungsi `range()` menghasilkan deret bilangan bulat yang lazim digunakan dalam perulangan.

Bentuk umumnya:

```python
range(start, stop, step)
```

Batas `start` disertakan, sedangkan `stop` **tidak disertakan**. Nilai bawaan `start` adalah `0`, dan `step` adalah `1`.

```python
for i in range(4):
    print(i)
```

Output:

```text
0
1
2
3
```

Contoh lain:

```python
for posisi in range(2, 8, 2):
    print(posisi)
```

Outputnya adalah `2`, `4`, dan `6`, masing-masing pada baris terpisah. Nilai `step` tidak boleh nol; nilai negatif dapat digunakan untuk menghitung mundur.

Jika memerlukan indeks sekaligus elemen, gunakan `enumerate()`:

```python
dna = "ATGC"

for indeks, basa in enumerate(dna):
    print(indeks, basa)
```

Indeks Python dimulai dari nol. Dalam pelaporan biologis, posisi sering dimulai dari satu. Gunakan `start=1` untuk menghasilkan nomor posisi tersebut:

```python
for posisi, basa in enumerate(dna, start=1):
    print(posisi, basa)
```

> [!NOTE]
> Namun, `start=1` hanya mengubah nomor yang dihasilkan `enumerate()`, bukan aturan pengindeksan string Python.

<a id="materi-4-loop-while-mengulang-selama-kondisi-benar"></a>

### 4. Loop `while`: mengulang selama kondisi benar

Loop `while` menjalankan blok kode selama kondisi bernilai `True`.

```python
hitungan = 0

while hitungan < 3:
    print(hitungan)
    hitungan += 1
```

Output:

```text
0
1
2
```

Tiga unsur penting dalam banyak loop `while` adalah:

- **Inisialisasi:** menetapkan keadaan awal.
- **Kondisi:** menentukan apakah iterasi dijalankan.
- **Pembaruan:** mengubah keadaan agar loop dapat berakhir.

Kondisi diperiksa sebelum setiap iterasi. Oleh karena itu, blok `while` mungkin tidak dijalankan sama sekali jika kondisi awal sudah salah.

Gunakan `while` ketika penghentian lebih mudah dinyatakan sebagai kondisi, misalnya pencarian sampai hasil ditemukan atau percobaan sampai batas tertentu tercapai.

**Loop tak berujung** dapat terjadi jika kondisi terus benar. Contohnya, tanpa `hitungan += 1`, nilai `hitungan` pada kode tadi tetap nol.

Bentuk `while True` juga dapat digunakan secara sengaja, tetapi biasanya memerlukan `break` sebagai jalan keluar.

<a id="materi-5-mengendalikan-loop-dengan-break-continue-dan-else"></a>

### 5. Mengendalikan loop dengan `break`, `continue`, dan `else`

**`break`** menghentikan loop terdekat sebelum semua iterasi selesai.

```python
for basa in "ATNGC":
    if basa == "N":
        print("Ditemukan basa yang belum diketahui")
        break
    print(basa)
```

Pada sekuens nukleotida, `N` menyatakan basa yang tidak ditentukan. Karakter setelah `N` tidak diproses oleh contoh tersebut.

**`continue`** melewati sisa instruksi pada iterasi saat ini, lalu melanjutkan ke iterasi berikutnya.

```python
for nilai in [10, None, 15]:
    if nilai is None:
        continue
    print(nilai)
```

Nilai `None` dilewati, tetapi loop tetap memproses `15`.

Python juga menyediakan **`else` pada loop**. Blok ini dijalankan jika loop berakhir secara normal tanpa `break`.

```python
for basa in "ATGC":
    if basa not in "ACGT":
        print("Ada simbol di luar A, C, G, T")
        break
else:
    print("Semua basa termasuk A, C, G, T")
```

`else` tersebut merupakan pasangan loop, bukan pasangan `if`. Pada `for`, penyelesaian normal terjadi ketika iterable habis. Pada `while`, penyelesaian normal terjadi ketika kondisi menjadi salah. Iterable kosong juga dapat membuat bagian `else` dijalankan.

<a id="materi-6-akumulator-dan-loop-bersarang"></a>

### 6. Akumulator dan loop bersarang

**Akumulator** menyimpan hasil sementara yang diperbarui sepanjang perulangan.

```python
panjang_sekuens = [100, 150, 80]
total = 0

for panjang in panjang_sekuens:
    total += panjang

print(total)
```

Hasilnya adalah `330`. Untuk penjumlahan biasa, `sum(panjang_sekuens)` lebih ringkas. Bentuk loop berguna ketika setiap elemen memerlukan pemeriksaan atau pengolahan tambahan.

**Loop bersarang** adalah loop di dalam loop lain:

```python
sekuens_list = ["ATG", "GCC"]

for sekuens in sekuens_list:
    for basa in sekuens:
        print(basa)
```

Loop bagian dalam dijalankan ulang untuk setiap elemen loop bagian luar. Dalam loop bersarang, `break` hanya menghentikan loop terdekat, bukan seluruh tingkat perulangan.

Perhatikan jumlah operasi: membandingkan setiap elemen dari dua koleksi berukuran $n$ dan $m$ dapat memerlukan $n \times m$ perbandingan.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

| Aspek | `for` | `while` |
|---|---|---|
| Dasar perulangan | Elemen dari iterable | Kondisi logis |
| Penggunaan umum | Menelusuri sekuens atau koleksi | Mengulang sampai kondisi berubah |
| Penghentian normal | Iterable habis | Kondisi menjadi `False` |
| Pembaruan keadaan | Elemen berikutnya diambil otomatis | Biasanya perlu ditulis secara eksplisit |
| Risiko umum | Salah batas `range()` atau mengubah koleksi saat ditelusuri | Loop tak berujung |
| Contoh bioinformatika | Menghitung setiap basa DNA | Mencari kemunculan motif berulang |

Diagram berikut menunjukkan alur loop `while` dengan penghitung:

```mermaid
flowchart TD
    A([Mulai]) --> B["i = 0"]
    B --> C{"i < 3?"}
    C -- Ya --> D["Proses i"]
    D --> E["i = i + 1"]
    E --> C
    C -- Tidak --> F([Selesai])
```

Pembaruan `i` membuat kondisi akhirnya salah. Jika langkah tersebut dihilangkan, loop pada diagram tidak akan mencapai akhir.

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

### 1. Menghitung frekuensi basa dan persentase GC

Persentase GC menyatakan proporsi basa G dan C dalam sekuens. Untuk contoh ini, masukan dibatasi pada DNA tidak kosong yang hanya mengandung A, C, G, dan T.

$$
\%GC = \frac{n_G + n_C}{n_A + n_C + n_G + n_T} \times 100
$$

```python
def hitung_gc(dna):
    dna = dna.upper()

    if not dna:
        raise ValueError("Sekuens tidak boleh kosong.")

    jumlah = {"A": 0, "C": 0, "G": 0, "T": 0}

    for basa in dna:
        if basa not in jumlah:
            raise ValueError("Sekuens harus hanya berisi A, C, G, T.")
        jumlah[basa] += 1

    persen_gc = (jumlah["G"] + jumlah["C"]) / len(dna) * 100
    return jumlah, persen_gc


frekuensi, gc = hitung_gc("ATGCGCTA")
print(frekuensi)
print(f"GC: {gc:.1f}%")
```

Output:

```text
{'A': 2, 'C': 2, 'G': 2, 'T': 2}
GC: 50.0%
```

Setiap iterasi memperbarui satu hitungan dalam dictionary. Validasi masukan mencegah pembagian dengan nol dan penanganan simbol ambigu secara tidak sengaja.

Pada data nyata yang mengandung `N`, kebijakan perhitungan harus ditentukan secara eksplisit. Misalnya, apakah simbol tersebut dikeluarkan dari penyebut atau menyebabkan sekuens ditolak?

### 2. Mencari motif dengan `while`

Contoh berikut mencari semua kemunculan motif pendek, termasuk yang saling tumpang tindih.

```python
dna = "ATATAT"
motif = "ATA"

if not motif:
    raise ValueError("Motif tidak boleh kosong.")

posisi = []
awal = 0

while awal <= len(dna) - len(motif):
    indeks = dna.find(motif, awal)

    if indeks == -1:
        break

    posisi.append(indeks)
    awal = indeks + 1

print(posisi)
```

Output:

```text
[0, 2]
```

Metode `.find()` menghasilkan indeks kemunculan pertama mulai dari `awal`, atau `-1` jika tidak ditemukan.

Pembaruan `awal = indeks + 1` memungkinkan pencarian kemunculan tumpang tindih. Jika diperbarui dengan `indeks + len(motif)`, kemunculan kedua pada contoh ini akan terlewat.

Hasil tersebut menggunakan indeks berbasis nol. Posisi berbasis satu adalah `1` dan `3`.

### 3. Menelusuri berkas secara bertahap

Objek berkas dapat langsung digunakan dalam `for`. Contoh berikut menghitung baris header dalam berkas FASTA:

```python
jumlah_header = 0

with open("sekuens.fasta", encoding="utf-8") as berkas:
    for baris in berkas:
        if baris.startswith(">"):
            jumlah_header += 1

print("Jumlah header:", jumlah_header)
```

Pada FASTA yang valid, setiap record diawali satu header sehingga jumlah header menyatakan jumlah record. Ini tidak memvalidasi isi FASTA dan tidak menghitung panjang sekuens.

Pendekatan ini membaca berkas secara bertahap, bukan memuat seluruh isinya sekaligus. Ingat bahwa satu sekuens FASTA dapat tersebar pada beberapa baris.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

Loop merupakan dasar berbagai kegiatan pengolahan data biologis:

- **Analisis sekuens:** menghitung basa, mencari motif, dan memeriksa simbol.
- **Pengolahan anotasi:** menelusuri dictionary yang memetakan ID gen ke fungsi atau panjangnya.
- **Penyaringan data:** memilih sekuens yang memenuhi batas panjang atau kriteria kualitas.
- **Pemrosesan berkas:** membaca record atau baris secara bertahap.
- **Algoritma iteratif:** mengulangi perhitungan sampai kriteria penghentian tercapai.

Namun, ketepatan kode tidak otomatis menjamin ketepatan interpretasi biologis. Menemukan motif `"ATG"`, misalnya, tidak cukup untuk menyimpulkan adanya gen atau awal translasi. Konteks biologis, kerangka baca, dan bukti lain tetap diperlukan.

Untuk pemula, biasakan juga langkah berikut:

1. **Uji kasus kecil.** Periksa hasil secara manual sebelum menggunakan data besar.
2. **Nyatakan sistem koordinat.** Bedakan indeks Python berbasis nol dari posisi biologis berbasis satu.
3. **Hindari mengubah ukuran koleksi saat menelusurinya.** Untuk penyaringan, buat koleksi hasil baru.
4. **Perhatikan efisiensi.** Loop bersarang dapat menjadi mahal untuk data besar; fungsi bawaan atau pustaka khusus mungkin lebih sesuai.

<a id="materi-ringkasan"></a>

## Ringkasan

- Loop menjalankan blok kode berulang kali; indentasi menentukan blok yang diulang.
- `for` menelusuri iterable, sedangkan `while` bergantung pada kondisi.
- `range()` tidak menyertakan batas akhir; `enumerate()` menyediakan nomor dan elemen.
- `break` menghentikan loop, sedangkan `continue` melewati sisa iterasi saat ini.
- `else` pada loop dijalankan ketika loop selesai tanpa `break`.
- Akumulator digunakan untuk membangun hasil secara bertahap.
- Dalam bioinformatika, validasi simbol, batas indeks, dan interpretasi biologis sama pentingnya dengan sintaks.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan `for` dan `while`. Berikan satu contoh penggunaan masing-masing dalam pengolahan data biologis.
2. Apa output `list(range(1, 8, 2))`? Jelaskan mengapa angka `8` tidak muncul.
3. Tulislah fungsi yang menghitung jumlah `N` dalam sekuens DNA tanpa membedakan huruf besar dan kecil. Uji dengan `"ATNnGC"`.
4. Kode berikut seharusnya menampilkan `0`, `1`, dan `2`, tetapi tidak berhenti. Perbaiki kesalahannya dan jelaskan peran pembaruan variabel.
   ```python
   i = 0
   while i < 3:
       print(i)
   ```
5. Gunakan loop untuk menemukan seluruh motif `"AAA"` dalam `"AAAAA"`, termasuk kemunculan tumpang tindih. Laporkan hasil dalam indeks berbasis nol dan posisi berbasis satu.

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- **Dokumentasi resmi Python — The Python Tutorial:** bagian *More Control Flow Tools*, terutama `for`, `range()`, `break`, `continue`, dan `else` pada loop.
- **Dokumentasi resmi Python — Built-in Functions:** penjelasan `enumerate()`, `range()`, dan `sum()`.
- **Dokumentasi resmi Python — Data Structures dan Input and Output:** pengolahan koleksi serta pembacaan berkas.
- **NCBI:** penjelasan format FASTA dan representasi sekuens nukleotida.
- **Dokumentasi Biopython — Tutorial & Cookbook:** pengenalan pembacaan dan pengolahan record sekuens menggunakan Python.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Python/01-Basics/12-Loop/main.py`

<details><summary>Contoh output</summary>

```text
LOOP (FOR & WHILE) DALAM PYTHON

=== 1. Loop for: menelusuri elemen ===
Gunakan for untuk mengambil elemen dari suatu iterable.
Indentasi empat spasi menentukan instruksi yang diulang.

Basa pada DNA ATGC:
  Basa: A
  Basa: T
  Basa: G
  Basa: C
Loop string selesai; baris ini berada di luar blok for.

Menelusuri list spesies:
  Homo sapiens
  Mus musculus
  Danio rerio

Dictionary: iterasi langsung menghasilkan key.
  Key: gen_A
  Key: gen_B
  Key: gen_C
Gunakan .items() untuk mendapatkan key dan value:
  gen_A: 1200 pasangan basa
  gen_B: 850 pasangan basa
  gen_C: 1500 pasangan basa

=== 2. range() dan enumerate() ===
Batas stop pada range tidak disertakan; step tidak boleh nol.
range(4):
  0
  1
  2
  3
range(2, 8, 2):
  2
  4
  6
Hitung mundur dengan range(3, 0, -1):
  3
  2
  1

Indeks Python dan posisi biologis untuk ATGC:
  Indeks 0, posisi 1: A
  Indeks 1, posisi 2: T
  Indeks 2, posisi 3: G
  Indeks 3, posisi 4: C
Penomoran biologis langsung dengan enumerate(start=1):
  Posisi 1: A
  Posisi 2: T
  Posisi 3: G
  Posisi 4: C

=== 3. continue dan komposisi basa ===
DNA mentah: atgcNATG-C
Huruf dinormalisasi menjadi kapital; hanya A/T/G/C dihitung.
  continue: lewati 'N' pada posisi 5.
  continue: lewati '-' pada posisi 9.
  A: 2
  T: 2
  G: 2
  C: 2
Jumlah basa valid: 8
Kandungan GC dari basa valid: 50.00%

=== 4. while: mengulang selama kondisi benar ===
while memeriksa kondisi sebelum setiap iterasi.
Variabel pengendali harus diperbarui agar loop dapat berhenti.

DNA: ATATAT; motif: ATA
Semua posisi awal motif (berbasis 1): [1, 3]
Posisi 1 dan 3 menunjukkan bahwa kemunculan dapat bertumpuk.
Motif lebih panjang daripada DNA: []

=== 5. break dan else pada loop ===
break menghentikan loop terdekat segera setelah kecocokan pertama.

Mencari kemunculan pertama 'ATA' dalam ATATAT:
  Ditemukan pada posisi 1; jalankan break.

Mencari kemunculan pertama 'GGG' dalam ATATAT:
  Tidak ditemukan: loop selesai tanpa break.

=== 6. Iterasi baris teks tanpa akses berkas ===
Contoh ini memakai string tertanam, bukan berkas.
Pola iterasi baris juga berguna untuk data teks dari berkas.
  Baris 1: lewati header/baris kosong.
  Baris 2: tambahkan ATGC.
  Baris 3: lewati header/baris kosong.
  Baris 4: tambahkan ATGA.
DNA gabungan: ATGCATGA

=== 7. Ringkasan dan kesalahan umum ===
- for: menelusuri iterable, bukan hanya mengulang sejumlah angka.
- while: mengulang selama kondisi bernilai True.
- continue: lewati sisa iterasi; break: hentikan loop terdekat.
- Indeks terakhir adalah len(data) - 1, bukan len(data).
- Untuk akses elemen, enumerate() sering lebih aman daripada indeks.
- Perbarui pengendali while di setiap jalur, termasuk sebelum continue.
- Dictionary mempertahankan urutan penyisipan; set tidak menjaminnya.
Selesai: seluruh contoh memakai data tertanam dan loop terbatas.
```

</details>
