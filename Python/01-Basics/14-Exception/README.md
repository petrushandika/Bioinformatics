# Error Handling & Exception

[Halaman utama](../../../README.md) · [Indeks Python](../../README.md) · [← OOP](../13-OOP/README.md) · [Comprehension →](../15-Comprehension/README.md)

Analisis yang andal tidak menyamakan kegagalan dengan hasil kosong. Pelajari cara membaca exception, memvalidasi masukan, dan menentukan apakah program harus melanjutkan atau menghentikan proses.

**Bekal awal:** Fungsi, percabangan, File I/O, dan dasar class untuk exception khusus.

**Target praktik:** Tangkap kegagalan yang spesifik tanpa menyembunyikan penyebabnya.

<details>
<summary>Daftar isi — konsep, contoh, dan latihan</summary>

- [Tujuan Pembelajaran](#materi-tujuan-pembelajaran)
- [Konsep Utama](#materi-konsep-utama)
  - [1. Kesalahan Program dan Exception](#materi-1-kesalahan-program-dan-exception)
  - [2. Objek Exception, Hierarki, dan Traceback](#materi-2-objek-exception-hierarki-dan-traceback)
  - [3. Struktur `try`, `except`, `else`, dan `finally`](#materi-3-struktur-try-except-else-dan-finally)
  - [4. Menangkap Exception secara Spesifik](#materi-4-menangkap-exception-secara-spesifik)
  - [5. Membuat Exception dengan `raise`](#materi-5-membuat-exception-dengan-raise)
  - [6. Propagasi, Exception Khusus, dan Chaining](#materi-6-propagasi-exception-khusus-dan-chaining)
  - [7. Pengelolaan Sumber Daya dan Kebijakan Penanganan](#materi-7-pengelolaan-sumber-daya-dan-kebijakan-penanganan)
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

1. Membedakan kesalahan sintaks, exception saat eksekusi, dan kesalahan logika.
2. Menggunakan `try`, `except`, `else`, dan `finally` sesuai fungsinya.
3. Menerapkan `raise`, exception khusus, dan pesan kesalahan yang informatif.
4. Menangani kegagalan pembacaan berkas serta validasi data tanpa menyembunyikan masalah.
5. Merancang penanganan kesalahan sederhana yang menjaga ketertelusuran analisis bioinformatika.

<a id="materi-konsep-utama"></a>

## Konsep Utama

<a id="materi-1-kesalahan-program-dan-exception"></a>

### 1. Kesalahan Program dan Exception

**Error handling** adalah strategi mendeteksi, melaporkan, dan merespons kegagalan program. **Exception** adalah mekanisme Python untuk menandai keadaan yang mengganggu alur eksekusi normal.

Kesalahan program dapat dibedakan menjadi tiga kelompok:

- **Kesalahan sintaks:** kode tidak mengikuti tata bahasa Python, misalnya tanda titik dua hilang setelah `if`. Python biasanya mendeteksinya sebelum menjalankan berkas.
- **Exception saat eksekusi:** sintaks valid, tetapi suatu operasi gagal, misalnya membuka berkas yang tidak tersedia.
- **Kesalahan logika:** program berjalan tanpa exception, tetapi hasilnya salah, misalnya menghitung kandungan GC dengan penyebut yang keliru.

```python
# Exception saat eksekusi
jumlah_basa = int("ATGC")  # ValueError

# Kesalahan logika: rumus tidak menghitung proporsi GC
sekuens = "GGAT"
gc = sekuens.count("G") / sekuens.count("A")
```

Exception tidak mendeteksi semua kesalahan ilmiah. Hasil yang berhasil dihitung belum tentu benar secara biologis.

Meskipun `SyntaxError` termasuk kelas exception, kesalahan sintaks pada berkas yang sedang diparsing tidak dapat ditangani oleh `try` di berkas itu sendiri: program belum dapat mulai dijalankan. Kasus berbeda terjadi ketika program yang sudah berjalan memanggil `compile()` atau `exec()` terhadap teks kode.

<a id="materi-2-objek-exception-hierarki-dan-traceback"></a>

### 2. Objek Exception, Hierarki, dan Traceback

Exception merupakan objek dari kelas tertentu. Contohnya, konversi `int("abc")` menghasilkan objek `ValueError`.

Sebagian hierarki yang relevan adalah:

- `BaseException`: akar hierarki exception.
- `Exception`: induk bagi sebagian besar kegagalan aplikasi.
- `ValueError`, `TypeError`, dan `OSError`: contoh turunannya.
- `FileNotFoundError` dan `PermissionError`: turunan `OSError`.

`KeyboardInterrupt` dan `SystemExit` berada di bawah `BaseException`, tetapi bukan di bawah `Exception`. Karena itu, `except Exception` biasanya tidak menghalangi pengguna menghentikan program dengan interupsi keyboard.

Ketika exception tidak ditangani, Python menampilkan **traceback**. Traceback memperlihatkan urutan pemanggilan fungsi yang mengarah pada kegagalan, lokasi kode, jenis exception, dan pesannya. Mulailah membaca jenis serta pesan exception di bagian bawah, lalu telusuri baris pemanggilan di atasnya.

Traceback adalah informasi diagnosis, bukan sekadar tanda bahwa program “rusak”.

<a id="materi-3-struktur-try-except-else-dan-finally"></a>

### 3. Struktur `try`, `except`, `else`, dan `finally`

Struktur lengkap penanganan exception adalah:

```python
try:
    nilai = int(teks)
except ValueError as err:
    print(f"Masukan bukan bilangan bulat: {err}")
else:
    print(f"Nilai berhasil dibaca: {nilai}")
finally:
    print("Percobaan konversi selesai.")
```

Peran setiap bagian:

- **`try`** berisi operasi yang mungkin gagal.
- **`except`** menangani exception dengan jenis yang cocok.
- **`else`** berjalan jika blok `try` selesai normal tanpa exception.
- **`finally`** menjalankan tindakan akhir saat kontrol meninggalkan struktur tersebut, baik karena berhasil maupun karena exception.

Jika exception muncul di tengah `try`, sisa pernyataan dalam blok itu dilewati. Python mencari penangan yang cocok. Jika tidak ditemukan, exception diteruskan ke pemanggil.

Exception yang muncul di dalam `else` atau `finally` tidak ditangkap oleh `except` milik struktur `try` yang sama.

`finally` berguna untuk pembersihan sumber daya. Namun, hindari `return` di dalamnya karena dapat menimpa nilai kembalian atau menekan exception yang sedang diteruskan. Selain itu, `finally` bukan jaminan terhadap penghentian paksa proses atau kegagalan sistem.

<a id="materi-4-menangkap-exception-secara-spesifik"></a>

### 4. Menangkap Exception secara Spesifik

Tangkap exception yang benar-benar dapat ditangani. Jika ada beberapa penangan, letakkan jenis yang lebih spesifik terlebih dahulu.

```python
try:
    with open("sampel.txt", encoding="utf-8") as berkas:
        isi = berkas.read()
except FileNotFoundError:
    print("Berkas sampel tidak ditemukan.")
except PermissionError:
    print("Tidak memiliki izin membaca berkas.")
except OSError as err:
    print(f"Gagal mengakses berkas: {err}")
```

Jika `except OSError` ditempatkan paling awal, ia juga akan menangkap `FileNotFoundError` dan `PermissionError`, sehingga penangan khusus setelahnya tidak digunakan.

Beberapa jenis dapat dikelompokkan jika responsnya sama:

```python
try:
    nilai = int(masukan)
except (TypeError, ValueError):
    print("Masukan tidak dapat dikonversi menjadi bilangan bulat.")
```

Hindari pola berikut:

```python
try:
    proses_data()
except:
    pass
```

`except:` menangkap semua exception, termasuk interupsi pengguna. `pass` kemudian menghilangkan tanda kegagalan. Akibatnya, program dapat tampak berhasil meskipun data tidak diproses.

`except Exception` dapat digunakan pada batas aplikasi untuk mencatat kegagalan tak terduga, tetapi bukan sebagai pengganti pemahaman terhadap penyebab masalah.

<a id="materi-5-membuat-exception-dengan-raise"></a>

### 5. Membuat Exception dengan `raise`

Gunakan `raise` ketika masukan melanggar persyaratan fungsi.

```python
def proporsi_gc(sekuens):
    if not isinstance(sekuens, str):
        raise TypeError("Sekuen harus berupa string.")

    sekuens = sekuens.upper()

    if not sekuens:
        raise ValueError("Sekuen tidak boleh kosong.")

    if set(sekuens) - set("ACGT"):
        raise ValueError("Fungsi ini hanya menerima basa A, C, G, dan T.")

    return (sekuens.count("G") + sekuens.count("C")) / len(sekuens)
```

Pemeriksaan tersebut merupakan **kontrak fungsi**: tipe dan nilai yang diterima harus jelas.

DNA biologis atau data sekuensing dapat memuat simbol ambigu seperti `N`. Penolakan `N` pada contoh ini adalah kebijakan fungsi, bukan pernyataan bahwa seluruh sekuens yang mengandung `N` tidak sah.

> [!WARNING]
> Jangan mengganti kegagalan dengan angka yang tampak valid, misalnya mengembalikan `0.0` untuk sekuens kosong. Nilai tersebut dapat disalahartikan sebagai sekuens dengan kandungan GC nol.

<a id="materi-6-propagasi-exception-khusus-dan-chaining"></a>

### 6. Propagasi, Exception Khusus, dan Chaining

Exception yang tidak ditangani di suatu fungsi akan **berpropagasi** ke fungsi pemanggilnya. Dengan demikian, fungsi pemrosesan dapat melaporkan masalah, sementara program utama menentukan apakah analisis dihentikan atau dilanjutkan.

Exception khusus membantu membedakan kegagalan berdasarkan makna domain:

```python
class FormatDataError(ValueError):
    """Menandakan format data masukan tidak sesuai."""


def baca_cacahan(teks):
    try:
        cacahan = int(teks)
    except ValueError as err:
        raise FormatDataError(
            f"Cacahan harus berupa bilangan bulat, diperoleh {teks!r}."
        ) from err

    if cacahan < 0:
        raise FormatDataError("Cacahan tidak boleh negatif.")

    return cacahan
```

Pewarisan dari `ValueError` menyatakan bahwa masalah tersebut berkaitan dengan nilai masukan. Sintaks `raise ... from err` mempertahankan hubungan antara kegagalan konversi awal dan exception yang lebih bermakna bagi pengguna.

Di dalam `except`, `raise` tanpa argumen meneruskan kembali exception yang sedang ditangani. Ini berguna setelah kegagalan dicatat.

<a id="materi-7-pengelolaan-sumber-daya-dan-kebijakan-penanganan"></a>

### 7. Pengelolaan Sumber Daya dan Kebijakan Penanganan

Untuk berkas, gunakan `with open(...)` agar berkas ditutup ketika blok selesai, termasuk ketika terjadi exception. Pola ini lebih sederhana daripada menutupnya secara manual melalui `finally`.

Tentukan kebijakan berdasarkan dampak kegagalan:

- **Hentikan analisis** jika berkas utama tidak tersedia atau struktur data tidak sesuai.
- **Lewati rekaman tertentu** hanya jika desain analisis mengizinkannya.
- **Ulangi operasi** hanya untuk kegagalan yang mungkin sementara, dengan jumlah percobaan terbatas.
- **Catat kegagalan** dengan konteks yang cukup untuk pemeriksaan ulang.

Kesalahan data yang sama tidak akan menjadi benar hanya karena dicoba berulang kali. Sebaliknya, gangguan jaringan sesaat mungkin dapat dipulihkan melalui percobaan ulang.

<a id="materi-tabel-dan-diagram"></a>

## Tabel dan Diagram

| Exception | Penyebab umum | Respons yang sesuai |
|---|---|---|
| `ValueError` | Isi string tidak sesuai untuk konversi | Periksa nilai dan laporkan konteksnya |
| `TypeError` | Tipe objek tidak mendukung operasi | Perbaiki kontrak atau pemanggilan fungsi |
| `FileNotFoundError` | Jalur berkas tidak ditemukan | Periksa nama dan lokasi berkas |
| `PermissionError` | Akses berkas ditolak | Periksa izin akses |
| `UnicodeDecodeError` | Byte tidak cocok dengan encoding | Verifikasi encoding masukan |
| `KeyError` | Kunci dictionary tidak tersedia | Validasi struktur metadata |
| `IndexError` | Indeks di luar batas sekuens | Periksa panjang dan format data |
| `ZeroDivisionError` | Pembagian dengan nol | Validasi penyebut dan makna datanya |

Diagram berikut memperlihatkan alur dasar struktur `try` dengan asumsi blok penangan dan pembersihan tidak menghasilkan exception baru.

```mermaid
flowchart TD
    A[Mulai] --> B[Jalankan try]
    B --> C{Ada exception?}
    C -->|Tidak| D[Jalankan else]
    C -->|Ya| E{Penangan cocok?}
    E -->|Ya| F[Jalankan except]
    E -->|Tidak| G[Exception tertunda]
    D --> H[Jalankan finally]
    F --> H
    G --> H
    H --> I{Masih ada exception?}
    I -->|Tidak| J[Lanjutkan program]
    I -->|Ya| K[Teruskan ke pemanggil]
```

<a id="materi-contoh-konkret"></a>

## Contoh Konkret

Misalkan berkas `cacahan.tsv` berisi data dua kolom tanpa header:

```text
sampel_A	120
sampel_B	85
sampel_C	tidak_tersedia
```

Pemisah kolom adalah tab. Program berikut memakai kebijakan **hentikan saat menemukan rekaman tidak valid**, bukan melewatinya diam-diam.

```python
class FormatDataError(ValueError):
    """Format atau nilai data tidak sesuai."""


def baca_tabel_cacahan(jalur):
    hasil = {}

    with open(jalur, encoding="utf-8") as berkas:
        for nomor, baris in enumerate(berkas, start=1):
            teks = baris.rstrip("\r\n")

            if not teks.strip():
                continue

            kolom = teks.split("\t")
            if len(kolom) != 2:
                raise FormatDataError(
                    f"Baris {nomor}: diperlukan tepat dua kolom."
                )

            sampel, teks_cacahan = kolom

            if not sampel.strip():
                raise FormatDataError(
                    f"Baris {nomor}: ID sampel kosong."
                )

            if sampel in hasil:
                raise FormatDataError(
                    f"Baris {nomor}: ID sampel duplikat {sampel!r}."
                )

            try:
                cacahan = int(teks_cacahan)
            except ValueError as err:
                raise FormatDataError(
                    f"Baris {nomor}: cacahan bukan bilangan bulat."
                ) from err

            if cacahan < 0:
                raise FormatDataError(
                    f"Baris {nomor}: cacahan negatif."
                )

            hasil[sampel] = cacahan

    if not hasil:
        raise FormatDataError("Berkas tidak memuat data sampel.")

    return hasil


try:
    data = baca_tabel_cacahan("cacahan.tsv")
except FileNotFoundError:
    print("Gagal: berkas masukan tidak ditemukan.")
except UnicodeDecodeError:
    print("Gagal: berkas tidak dapat dibaca sebagai UTF-8.")
except OSError as err:
    print(f"Gagal mengakses berkas: {err}")
except FormatDataError as err:
    print(f"Data tidak valid: {err}")
else:
    print(f"Berhasil membaca {len(data)} sampel.")
```

Untuk isi contoh tersebut, keluarannya adalah:

```text
Data tidak valid: Baris 3: cacahan bukan bilangan bulat.
```

Beberapa keputusan penting pada kode:

- `enumerate()` menyediakan nomor baris untuk diagnosis.
- `rstrip("\r\n")` menghapus akhir baris tanpa menghilangkan tab penanda kolom kosong.
- Duplikasi ID ditolak agar nilai lama tidak tertimpa diam-diam dalam dictionary.
- Hasil hanya dikembalikan setelah seluruh berkas lolos pemeriksaan.
- Fungsi pembaca melaporkan masalah; bagian pemanggil menentukan pesan bagi pengguna.

Pada aplikasi baris perintah, kegagalan juga sebaiknya menghasilkan status keluar bukan nol, misalnya melalui `sys.exit(1)`, agar sistem otomasi mengetahui bahwa proses gagal.

<a id="materi-hubungan-dengan-bioinformatika"></a>

## Hubungan dengan Bioinformatika

Penanganan exception berperan langsung dalam menjaga integritas analisis.

**Pertama, membedakan data hilang dari nilai biologis.** Cacahan nol berarti tidak ada hitungan yang teramati menurut prosedur analisis. Data yang gagal dibaca berarti nilainya tidak diketahui. Mengganti keduanya dengan nol dapat mengubah kesimpulan.

**Kedua, memvalidasi asumsi format.** Berkas FASTA dapat memuat sekuens dalam beberapa baris. Pembaca yang menganggap satu baris selalu mewakili satu sekuens dapat menghasilkan kesalahan logika tanpa exception. Gunakan parser yang memahami format, lalu tambahkan validasi sesuai kebutuhan analisis.

**Ketiga, mencegah bias akibat penghapusan data.** Jika rekaman bermasalah dilewati, laporkan jumlah serta alasannya. Rekaman yang gagal mungkin memiliki karakteristik tertentu sehingga penghapusannya tidak netral terhadap hasil.

**Keempat, menjaga ketertelusuran pipeline.** Pesan kegagalan sebaiknya mencantumkan tahap analisis, berkas, nomor baris, atau ID rekaman yang relevan. Untuk aplikasi lebih besar, modul `logging` membantu menyimpan pesan dan traceback. Hindari memasukkan informasi pribadi atau data sensitif ke log.

Pengujian perlu mencakup jalur gagal, bukan hanya masukan normal: berkas hilang, berkas kosong, kolom kurang, ID duplikat, simbol sekuens yang tidak didukung, dan nilai negatif.

<a id="materi-ringkasan"></a>

## Ringkasan

- Exception menandai kegagalan eksekusi, tetapi tidak menjamin pendeteksian kesalahan logika atau ilmiah.
- `try` membatasi operasi berisiko; `except` menangani jenis kegagalan tertentu.
- `else` memisahkan jalur berhasil, sedangkan `finally` mendukung tindakan akhir.
- Gunakan `raise` untuk menegakkan kontrak fungsi dan exception khusus untuk memberikan makna domain.
- Pilih penangan yang spesifik, pertahankan konteks kesalahan, dan hindari kegagalan yang disembunyikan.
- Dalam bioinformatika, kebijakan menghentikan, melewati, atau mengulangi proses harus jelas dan dapat ditelusuri.

<a id="materi-pertanyaan-latihan"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan kesalahan sintaks, exception saat eksekusi, dan kesalahan logika. Berikan masing-masing satu contoh dalam pengolahan sekuens.
2. Mengapa `except FileNotFoundError` perlu diletakkan sebelum `except OSError`? Apa yang terjadi jika urutannya dibalik?
3. Buat fungsi yang menerima string panjang sekuens, mengubahnya menjadi bilangan bulat, dan menolak nilai nol atau negatif menggunakan `raise`.
4. Modifikasi pembaca tabel agar rekaman tidak valid boleh dilewati. Kembalikan data valid beserta daftar masalah yang memuat nomor baris dan alasan kegagalan.
5. Sebuah pipeline mengganti semua kegagalan pembacaan cacahan dengan nol. Jelaskan risiko ilmiahnya dan usulkan kebijakan penanganan yang lebih tepat.

<a id="materi-bacaan-lanjutan"></a>

## Bacaan Lanjutan

- **Dokumentasi resmi Python — The Python Tutorial, “Errors and Exceptions”**: pengantar `try`, `except`, `raise`, dan exception buatan pengguna.
- **Dokumentasi resmi Python — “Built-in Exceptions”**: hierarki dan arti exception bawaan.
- **Dokumentasi resmi Python — modul `logging`**: pencatatan kejadian dan informasi kegagalan.
- **Biopython Tutorial & Cookbook — bagian `SeqIO`**: pembacaan dan penulisan format sekuens menggunakan parser khusus.
- **Dokumentasi NCBI tentang format FASTA**: struktur rekaman sekuens dan konvensi format masukan.

---

<a id="materi-contoh-kode"></a>

## Contoh Kode

Jalankan: `python Python/01-Basics/14-Exception/main.py`

<details><summary>Contoh output</summary>

```text
BELAJAR ERROR HANDLING & EXCEPTION — PYTHON
=== 1. Tiga jenis kesalahan ===
Kesalahan sintaks (contoh teks saja): if True print('DNA')
Penyebab: tanda ':' hilang setelah kondisi if.
SyntaxError pada kode utama mencegah program mulai berjalan.
Exception saat eksekusi: ValueError: invalid literal for int() with base 10: 'ATGC'
Kesalahan logika untuk DNA GGAT:
  Rumus salah, G/A × 100: 200.0%
  Rumus benar, (G+C)/panjang × 100: 50.0%
Tidak ada exception pada rumus salah; hasil tetap perlu diperiksa.

=== 2. Validasi, raise, try/except/else/finally ===

Memproses DNA-01; data asli='atgcgc'
  Berhasil: GC = 66.67%
  Akhir percobaan DNA-01; tidak ada sumber daya terbuka.

Memproses DNA-02; data asli='ATNG'
  Ditolak oleh validasi: Karakter DNA tidak valid: N. Contoh ini hanya menerima A, T, G, C; basa ambigu N ditolak.
  Akhir percobaan DNA-02; tidak ada sumber daya terbuka.

Memproses DNA-03; data asli='   '
  Ditolak oleh validasi: Sekuens DNA kosong setelah normalisasi.
  Akhir percobaan DNA-03; tidak ada sumber daya terbuka.

Memproses DNA-04; data asli=None
  Tipe data salah: Sekuens DNA harus berupa string.
  Akhir percobaan DNA-04; tidak ada sumber daya terbuka.

Memproses DNA-05; data asli='AATT'
  Berhasil: GC = 0.00%
  Akhir percobaan DNA-05; tidak ada sumber daya terbuka.

Ringkasan analisis:
  Total=5, berhasil=2, gagal=3
  Data gagal tidak diganti dengan GC=0, karena itu menyesatkan.
  Jejak kegagalan: sampel=DNA-02; jenis=DataBiologiError; pesan=Karakter DNA tidak valid: N. Contoh ini hanya menerima A, T, G, C; basa ambigu N ditolak.
  Jejak kegagalan: sampel=DNA-03; jenis=DataBiologiError; pesan=Sekuens DNA kosong setelah normalisasi.
  Jejak kegagalan: sampel=DNA-04; jenis=TypeError; pesan=Sekuens DNA harus berupa string.

=== 3. Exception khusus dan penyebab asli ===
Cakupan '12' valid: 12×
Cakupan 'banyak' gagal: DataBiologiError: Cakupan 'banyak' bukan bilangan bulat.
  Penyebab asli: ValueError: invalid literal for int() with base 10: 'banyak'
Cakupan '0' gagal: DataBiologiError: Cakupan harus positif, tetapi diperoleh 0.

=== 4. Simulasi kegagalan pembacaan berkas ===
Tidak ada berkas yang dibuka; exception dibangkitkan secara manual.
  FileNotFoundError: Sumber data contoh tidak dapat diakses (simulasi).
  Tindakan: periksa lokasi sumber; jangan anggap data kosong.
  PermissionError: Sumber data contoh tidak dapat diakses (simulasi).
  Tindakan: periksa izin akses; jangan sembunyikan kegagalan.
FileNotFoundError dan PermissionError adalah turunan OSError.

=== 5. Prinsip diagnosis ===
Tangani jenis exception yang dipahami; hindari except: pass.
Exception turunan harus ditangani sebelum kelas induknya.
Exception bukan induk KeyboardInterrupt maupun SystemExit.
Exception yang tidak ditangani menampilkan traceback.
Baca jenis/pesan di bawah, lalu telusuri rantai pemanggilan di atas.
Catat identitas sampel, data asli, jenis error, dan penyebabnya.
Analisis selesai; semua kegagalan contoh telah dilaporkan.
```

</details>
