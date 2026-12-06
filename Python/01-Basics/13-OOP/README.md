# Pemrograman Berorientasi Objek (OOP)

[Halaman utama](../../../README.md) · [Indeks Python](../../README.md) · [← Loop](../12-Loop/README.md) · [Exception →](../14-Exception/README.md)

OOP menyatukan data dengan aturan pengolahannya ketika fungsi dan koleksi mulai sulit dikelola. Contoh sekuens dan sampel menjelaskan objek, pewarisan, serta komposisi tanpa mewajibkan class untuk semua tugas.

**Bekal awal:** Fungsi, dictionary, list, dan loop.

**Target praktik:** Buat objek yang menjaga validitas data dan tentukan kapan fungsi biasa sudah cukup.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Mengapa menggunakan OOP?](#materi-1-mengapa-menggunakan-oop)
  - [2. Class, objek, dan atribut](#materi-2-class-objek-dan-atribut)
  - [3. `__init__`, `self`, dan method](#materi-3-__init__-self-dan-method)
  - [4. Enkapsulasi dan validasi](#materi-4-enkapsulasi-dan-validasi)
  - [5. Pewarisan dan penggunaan `super()`](#materi-5-pewarisan-dan-penggunaan-super)
  - [6. Polimorfisme dan overriding](#materi-6-polimorfisme-dan-overriding)
  - [7. Komposisi dan tanggung jawab class](#materi-7-komposisi-dan-tanggung-jawab-class)
  - [8. Atribut instans dan atribut class](#materi-8-atribut-instans-dan-atribut-class)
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

- Menjelaskan hubungan antara **class**, **objek**, **atribut**, dan **method** dalam Python.
- Membuat class sederhana yang menggabungkan data biologis dengan operasi pengolahannya.
- Menerapkan enkapsulasi, pewarisan, polimorfisme, dan komposisi pada contoh dasar.
- Mengenali kesalahan umum dalam penggunaan objek, terutama terkait validasi dan data yang dapat berubah.
- Menentukan kapan OOP membantu penyusunan program bioinformatika dan kapan fungsi biasa sudah memadai.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-mengapa-menggunakan-oop"></a>

### 1. Mengapa menggunakan OOP?

Pada materi sebelumnya, kita menyimpan data menggunakan list atau dictionary, kemudian mengolahnya menggunakan fungsi. Contohnya:

```python
rekaman = {"id": "seq01", "sekuens": "ATGCGC"}

def hitung_gc(sekuens):
    return 100 * (sekuens.count("G") + sekuens.count("C")) / len(sekuens)
```

Pendekatan ini sah dan sering cukup untuk analisis sederhana. Namun, ketika program membesar, kita perlu menjaga hubungan antara data dan aturan pengolahannya. Misalnya, setiap rekaman DNA perlu memiliki identitas, sekuens yang valid, serta operasi untuk menghitung panjang dan kandungan GC.

**Pemrograman berorientasi objek**, atau *object-oriented programming* (OOP), mengorganisasi program sebagai kumpulan objek yang menyatukan:

- **Keadaan atau data**, yang disimpan sebagai atribut.
- **Perilaku atau operasi**, yang disediakan melalui method.

OOP bukan pengganti seluruh fungsi, list, atau dictionary. Sebaliknya, objek menggunakan struktur-struktur tersebut sebagai bagian dari implementasinya. Program bioinformatika yang baik sering menggabungkan fungsi biasa dengan beberapa class yang memiliki tanggung jawab jelas.

<a id="materi-2-class-objek-dan-atribut"></a>

### 2. Class, objek, dan atribut

**Class** adalah definisi tipe objek yang kita buat. Class menentukan data dan perilaku yang tersedia pada objek-objeknya.

**Objek** adalah instans dari suatu class. Dua objek dapat berasal dari class yang sama, tetapi menyimpan data berbeda.

```python
class Sampel:
    def __init__(self, kode, organisme):
        self.kode = kode
        self.organisme = organisme

sampel_a = Sampel("S01", "Escherichia coli")
sampel_b = Sampel("S02", "Saccharomyces cerevisiae")

print(sampel_a.kode)
print(sampel_b.organisme)
```

Output:

```text
S01
Saccharomyces cerevisiae
```

Pada contoh tersebut:

- `Sampel` merupakan class.
- `sampel_a` dan `sampel_b` merujuk pada dua objek berbeda.
- `kode` dan `organisme` merupakan atribut instans.

Atribut instans menyimpan keadaan masing-masing objek. Mengubah `sampel_a.kode` tidak otomatis mengubah `sampel_b.kode`.

Perlu diperhatikan bahwa dua variabel juga dapat merujuk pada **objek yang sama**:

```python
salinan_rujukan = sampel_a
salinan_rujukan.kode = "S01_revisi"

print(sampel_a.kode)  # S01_revisi
```

Penugasan tersebut tidak menyalin objek. Ini penting ketika objek diteruskan ke fungsi atau disimpan dalam list.

<a id="materi-3-__init__-self-dan-method"></a>

### 3. `__init__`, `self`, dan method

Method `__init__` dijalankan untuk menginisialisasi objek setelah objek dibuat. Dalam pembelajaran dasar, method ini sering disebut konstruktor, meskipun secara teknis pembuatan objek ditangani oleh `__new__`.

Parameter `self` merujuk pada instans yang sedang digunakan. Nama `self` merupakan konvensi Python yang sebaiknya selalu diikuti.

```python
class Sampel:
    def __init__(self, kode, organisme):
        self.kode = kode
        self.organisme = organisme

    def ringkasan(self):
        return f"{self.kode}: {self.organisme}"

sampel = Sampel("S01", "Escherichia coli")
print(sampel.ringkasan())
```

Saat kita memanggil `sampel.ringkasan()`, Python meneruskan objek `sampel` sebagai argumen `self` secara otomatis.

Method mirip dengan fungsi, tetapi terikat pada objek atau class. Method cocok digunakan ketika operasi memerlukan keadaan objek. Sebaliknya, fungsi mandiri tetap sesuai untuk operasi umum yang tidak bergantung pada satu objek tertentu.

<a id="materi-4-enkapsulasi-dan-validasi"></a>

### 4. Enkapsulasi dan validasi

**Enkapsulasi** berarti menyatukan data dengan perilakunya serta menyediakan antarmuka yang jelas untuk menggunakan data tersebut.

Dalam bioinformatika, enkapsulasi membantu menjaga aturan data, misalnya:

- Identitas sekuens tidak boleh kosong.
- Sekuens DNA pada model sederhana hanya boleh berisi `A`, `C`, `G`, dan `T`.
- Kandungan GC dihitung menggunakan aturan yang konsisten.

Python tidak menerapkan atribut privat secara ketat seperti beberapa bahasa lain. Awalan satu garis bawah, misalnya `_sekuens`, menandakan bahwa atribut tersebut merupakan detail internal dan sebaiknya tidak diakses langsung oleh pengguna class.

Dekorator `@property` dapat menyediakan akses baca yang terkontrol:

```python
class Rekaman:
    def __init__(self, identitas):
        if not isinstance(identitas, str) or not identitas.strip():
            raise ValueError("Identitas harus berupa string tidak kosong.")
        self._identitas = identitas.strip()

    @property
    def identitas(self):
        return self._identitas
```

Pengguna dapat membaca `objek.identitas`, tetapi tidak dapat menggantinya melalui properti itu tanpa *setter*. Namun, ini bukan perlindungan keamanan: atribut internal tetap dapat diakses secara sengaja.

Validasi saat inisialisasi membantu mencegah objek berada dalam keadaan yang tidak sesuai aturan sejak awal.

<a id="materi-5-pewarisan-dan-penggunaan-super"></a>

### 5. Pewarisan dan penggunaan `super()`

**Pewarisan** memungkinkan class turunan menggunakan dan memperluas perilaku class induk.

Misalnya, `DNA` merupakan jenis khusus dari `Sekuens`. Keduanya mempunyai identitas dan panjang, tetapi `DNA` memiliki aturan alfabet serta perhitungan GC.

```python
class Induk:
    def deskripsi(self):
        return "Objek umum"

class Turunan(Induk):
    def deskripsi(self):
        return super().deskripsi() + " dengan informasi tambahan"
```

`super()` memberikan akses ke implementasi berikutnya dalam urutan pencarian method. Pada pewarisan tunggal sederhana, implementasi tersebut biasanya berasal dari class induk.

Pewarisan sebaiknya dipakai jika hubungan **“merupakan jenis dari”** memang masuk akal dan objek turunan dapat digunakan sesuai kontrak induknya. Jangan membuat hierarki hanya karena dua objek memiliki beberapa atribut yang sama.

Klasifikasi organisme yang telah dipelajari sebelumnya dapat membantu memahami gagasan hierarki. Namun, **pewarisan class bukan pewarisan genetik dan bukan representasi otomatis taksonomi biologis**.

<a id="materi-6-polimorfisme-dan-overriding"></a>

### 6. Polimorfisme dan overriding

**Polimorfisme** memungkinkan objek berbeda digunakan melalui antarmuka yang sama, tetapi menghasilkan perilaku sesuai tipenya.

Class turunan dapat mendefinisikan ulang method induk. Tindakan ini disebut **method overriding**.

Sebagai contoh, seluruh objek sekuens dapat menyediakan method `deskripsi()`. Objek sekuens umum menampilkan identitas dan panjang, sedangkan objek DNA juga menampilkan persentase GC.

Kode pemanggil cukup menggunakan:

```python
for rekaman in daftar_rekaman:
    print(rekaman.deskripsi())
```

Kode tersebut tidak perlu memeriksa tipe setiap objek secara manual.

Dalam Python, polimorfisme juga dapat terjadi tanpa pewarisan langsung. Jika beberapa objek menyediakan method yang dibutuhkan dengan perilaku yang sesuai, objek-objek tersebut dapat digunakan oleh kode yang sama. Pendekatan ini sering disebut *duck typing*.

<a id="materi-7-komposisi-dan-tanggung-jawab-class"></a>

### 7. Komposisi dan tanggung jawab class

**Komposisi** menyusun objek dari objek lain. Hubungannya adalah **“memiliki”**, bukan “merupakan jenis dari”.

Sebagai contoh:

- Sampel **memiliki** sejumlah rekaman sekuens.
- Proyek analisis **memiliki** kumpulan sampel.
- Hasil analisis **memiliki** parameter dan nilai statistik.

Sampel bukan jenis sekuens, sehingga tidak tepat menjadikan `Sampel` sebagai turunan `Sekuens`.

Usahakan setiap class memiliki tanggung jawab yang terfokus. Class DNA dapat menangani representasi dan operasi dasar sekuens, sedangkan pembacaan berkas atau pelaporan hasil dapat ditangani fungsi atau class lain.

<a id="materi-8-atribut-instans-dan-atribut-class"></a>

### 8. Atribut instans dan atribut class

Atribut yang dibuat melalui `self.nama` biasanya dimiliki masing-masing instans. Sementara itu, atribut yang didefinisikan langsung pada badan class merupakan atribut class.

Atribut class sesuai untuk nilai bersama, misalnya alfabet yang diizinkan. Namun, list yang seharusnya berbeda untuk setiap objek harus dibuat dalam `__init__`.

```python
class Sampel:
    def __init__(self, kode):
        self.kode = kode
        self.rekaman = []
```

Jika `rekaman = []` diletakkan pada badan class, semua instans yang menggunakannya akan berbagi list tersebut. Akibatnya, penambahan sekuens pada satu sampel dapat terlihat pada sampel lain.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

| Konsep | Makna | Contoh bioinformatika |
|---|---|---|
| Class | Definisi tipe objek | `DNA` |
| Objek | Instans konkret suatu class | Rekaman DNA beridentitas `seq01` |
| Atribut | Data yang terkait dengan objek | Identitas dan sekuens |
| Method | Operasi yang disediakan objek | `gc_persen()` |
| Enkapsulasi | Pengelolaan data melalui antarmuka yang jelas | Validasi alfabet DNA |
| Pewarisan | Pengkhususan class induk | `DNA` mewarisi `Sekuens` |
| Polimorfisme | Antarmuka sama, perilaku sesuai objek | Pemanggilan `deskripsi()` |
| Komposisi | Objek menyimpan objek lain | Sampel menyimpan rekaman sekuens |

Diagram berikut memperlihatkan alur pembuatan objek DNA dan hubungannya dengan sampel.

```mermaid
flowchart TD
    A["Identitas dan sekuens"] --> B["Normalisasi huruf"]
    B --> C{"Data valid?"}
    C -->|Tidak| D["Naikkan exception"]
    C -->|Ya| E["Objek DNA"]
    F["Class Sekuens"] -->|Diwarisi oleh| G["Class DNA"]
    G -->|Mendefinisikan| E
    E --> H["Hitung panjang"]
    E --> I["Hitung GC"]
    E -->|Disimpan dalam| J["Objek Sampel"]
```

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

Berikut implementasi sederhana yang menggabungkan validasi, pewarisan, overriding, dan komposisi. Jalankan potongan kode secara berurutan.

Pertama, buat class dasar:

```python
class Sekuens:
    def __init__(self, identitas, sekuens):
        if not isinstance(identitas, str) or not identitas.strip():
            raise ValueError("Identitas harus berupa string tidak kosong.")
        if not isinstance(sekuens, str) or not sekuens:
            raise ValueError("Sekuens harus berupa string tidak kosong.")

        self._identitas = identitas.strip()
        self._sekuens = sekuens.upper()

    @property
    def identitas(self):
        return self._identitas

    @property
    def sekuens(self):
        return self._sekuens

    def panjang(self):
        return len(self._sekuens)

    def deskripsi(self):
        return f"{self.identitas}: panjang {self.panjang()}"
```

Class ini tidak menentukan alfabet biologis tertentu. Aturan khusus DNA diterapkan pada class turunannya:

```python
class DNA(Sekuens):
    ALFABET = frozenset("ACGT")

    def __init__(self, identitas, sekuens):
        super().__init__(identitas, sekuens)

        simbol_tidak_valid = set(self.sekuens) - self.ALFABET
        if simbol_tidak_valid:
            raise ValueError(
                f"Simbol DNA tidak valid: {sorted(simbol_tidak_valid)}"
            )

    def gc_persen(self):
        jumlah_gc = self.sekuens.count("G") + self.sekuens.count("C")
        return 100 * jumlah_gc / self.panjang()

    def deskripsi(self):
        return f"{super().deskripsi()}, GC {self.gc_persen():.2f}%"
```

Untuk model DNA ini, persentase GC dihitung sebagai:

$$
\mathrm{GC}(\%) =
\frac{n_G + n_C}{n_A + n_C + n_G + n_T} \times 100
$$

Karena sekuens harus tidak kosong dan hanya berisi empat basa tersebut, penyebut sama dengan panjang sekuens dan tidak mungkin nol.

Sekarang gunakan komposisi untuk menyimpan beberapa rekaman:

```python
class Sampel:
    def __init__(self, kode):
        self.kode = kode
        self.rekaman = []

    def tambah_rekaman(self, rekaman):
        self.rekaman.append(rekaman)


dna_a = DNA("seq01", "ATGCGC")
dna_b = DNA("seq02", "aatt")

sampel = Sampel("S01")
sampel.tambah_rekaman(dna_a)
sampel.tambah_rekaman(dna_b)

for rekaman in sampel.rekaman:
    print(rekaman.deskripsi())
```

Output:

```text
seq01: panjang 6, GC 66.67%
seq02: panjang 4, GC 0.00%
```

Huruf kecil pada `dna_b` dinormalisasi menjadi huruf kapital. Nilai GC ditampilkan dengan dua angka desimal, tetapi method tetap mengembalikan bilangan pecahan tanpa pembulatan tampilan tersebut.

Coba masukan tidak valid:

```python
try:
    DNA("seq03", "ATGN")
except ValueError as galat:
    print(galat)
```

Output:

```text
Simbol DNA tidak valid: ['N']
```

Penolakan `N` merupakan **keputusan desain model sederhana**, bukan pernyataan bahwa `N` tidak boleh muncul dalam data DNA nyata. Dalam notasi IUPAC, `N` menyatakan basa yang tidak ditentukan. Aplikasi nyata perlu menetapkan apakah simbol ambigu diterima dan bagaimana pengaruhnya terhadap penyebut perhitungan GC.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

OOP berguna ketika analisis melibatkan banyak entitas dengan struktur dan perilaku yang konsisten, seperti rekaman sekuens, sampel, fitur genom, atau hasil penyelarasan.

Pengetahuan sebelumnya dapat dipadukan sebagai berikut:

- **File I/O:** fungsi pembaca berkas menghasilkan objek sekuens dari setiap rekaman.
- **List dan tuple:** menyimpan kumpulan objek atau koordinat fitur.
- **Dictionary:** memetakan identitas sekuens ke objek untuk pencarian.
- **Set:** memeriksa alfabet atau mendeteksi identitas unik.
- **Loop:** memproses seluruh objek dalam kumpulan.
- **Fungsi dan modul:** memisahkan definisi class, pembacaan data, dan analisis.

Contohnya:

```python
indeks = {rekaman.identitas: rekaman for rekaman in sampel.rekaman}
print(indeks["seq01"].gc_persen())
```

Identitas yang sama akan menimpa nilai sebelumnya dalam dictionary. Jika duplikasi tidak diizinkan, program harus memeriksanya secara eksplisit.

OOP juga memiliki batas. Membuat satu objek Python untuk setiap basa pada genom besar biasanya tidak efisien. Representasi string, array, atau struktur khusus dapat lebih tepat. Pilih abstraksi berdasarkan kebutuhan, bukan karena semua data harus dijadikan class.

<a id="materi-ringkasan"></a>

## Ringkasan

- OOP menyatukan data dan perilaku melalui objek.
- Class mendefinisikan struktur objek; atribut menyimpan keadaan dan method menyediakan operasi.
- `self` merujuk pada instans, sedangkan `__init__` menginisialisasi keadaannya.
- Enkapsulasi dan validasi membantu menjaga konsistensi data biologis.
- Pewarisan digunakan untuk pengkhususan, sedangkan komposisi digunakan untuk hubungan kepemilikan.
- Polimorfisme memungkinkan pemanggilan antarmuka yang sama pada objek berbeda.
- Desain yang baik tetap mempertimbangkan kesederhanaan, ketepatan biologis, dan efisiensi.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Pada objek `DNA("seq01", "ATGC")`, identifikasikan class, objek, atribut, dan method. Jelaskan fungsi `self`.
2. Tambahkan method `komplemen()` pada class `DNA` yang mengembalikan string komplemen tanpa membalik urutan. Untuk `ATGC`, hasilnya harus `TACG`. Mengapa hasil ini berbeda dari komplemen terbalik?
3. Buat class turunan `RNA` yang menerima hanya `A`, `C`, `G`, dan `U`. Gunakan kembali inisialisasi dari `Sekuens` dan uji masukan yang mengandung `T`.
4. Jelaskan mengapa `Sampel` sebaiknya memiliki kumpulan objek sekuens, bukan mewarisi `DNA`. Apa masalahnya jika list rekaman didefinisikan sebagai atribut class?
5. Rancang pengujian untuk DNA berhuruf kecil, sekuens kosong, simbol ambigu, dan dua sampel berbeda. Nyatakan hasil atau exception yang diharapkan untuk setiap pengujian.

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- **Dokumentasi resmi Python — The Python Tutorial, “Classes”**: dasar class, pewarisan, atribut, dan method.
- **Dokumentasi resmi Python — “Data model”**: hubungan objek, identitas, tipe, nilai, dan method khusus.
- **Dokumentasi resmi Python — `unittest`**: pengujian otomatis untuk perilaku dan validasi class.
- **Biopython Tutorial & Cookbook**: contoh representasi sekuens dan rekaman melalui `Seq` serta `SeqRecord`. Antarmukanya berbeda dari class latihan di atas.
- **NCBI — dokumentasi format FASTA**: konteks pengenal rekaman, representasi sekuens, dan simbol basa dalam pertukaran data biologis.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Python/01-Basics/13-OOP/main.py`

<details><summary>Contoh output</summary>

```text
=== 1. Class, objek, atribut, dan method ===
DNA adalah class; dna_a dan dna_b adalah dua instans berbeda.
DNA dna01: ATGCGC, panjang=6, GC=66.7%
DNA dna02: AATT, panjang=4, GC=0.0%
Komplemen balik dna01: GCGCAT

=== 2. Enkapsulasi dan validasi ===
Property memvalidasi perubahan; awalan '_' adalah konvensi internal.
Perubahan ditolak: Karakter tidak valid untuk DNA: X.
Data lama tetap utuh: ATGCGC
Pembuatan objek ditolak: Sekuens tidak boleh kosong.

=== 3. Pewarisan, polimorfisme, dan komposisi ===
Sampel S01: 2 rekaman
  - DNA dna01: ATGCGC, panjang=6, GC=66.7%
  - Protein prot01: MACKC, panjang=5, jumlah sistein=2
DNA dan Protein mewarisi Sekuens, tetapi ringkasannya berbeda.
Sampel memiliki sekuens; Sampel bukan turunan Sekuens.

=== 4. Referensi dan data yang dapat berubah ===
alias is dna_a: True (bukan salinan objek)
Setelah alias diubah, dna_a.sekuens = GGCC
Objek lain tidak berubah: dna_b.sekuens = AATT
Sampel juga menyimpan referensi objek yang sama:
Sampel S01: 2 rekaman
  - DNA dna01: GGCC, panjang=4, GC=100.0%
  - Protein prot01: MACKC, panjang=5, jumlah sistein=2
Koleksi tiap instans terpisah: S02=1, S03=0 rekaman.

=== 5. Kapan memakai OOP? ===
Untuk satu perhitungan, fungsi biasa cukup: GC('ATGC')=50.0%
OOP membantu ketika banyak rekaman membutuhkan aturan dan perilaku bersama.
Fungsi dan class dapat dipakai bersama; tidak semua operasi perlu class.
```

</details>
