# Linux & Shell Scripting untuk Bioinformatika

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

</details>
<!-- LESSON-NAV:END -->

> **Inti materi:** Linux dan shell scripting memungkinkan analisis bioinformatika dijalankan secara terstruktur, diotomatisasi, dan diulang dengan parameter serta jejak proses yang jelas.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menavigasi sistem berkas Linux serta mengelola berkas, direktori, dan izin akses dengan aman.
- Menggunakan aliran masukan-keluaran, pengalihan, dan pipeline untuk memeriksa data biologis.
- Menulis skrip Bash sederhana dengan variabel, perulangan, pemeriksaan argumen, dan penanganan kegagalan.
- Menjalankan analisis sekuens sederhana serta menafsirkan hasilnya sesuai keterbatasan metode.
- Mengorganisasi lingkungan perangkat lunak, log, dan keluaran agar analisis lebih mudah direproduksi.

<a id="materi-2"></a>

## Konsep Utama

### 1. Linux, terminal, shell, dan program

**Linux** adalah kernel sistem operasi yang menjadi dasar berbagai distribusi, misalnya Ubuntu. Banyak server bioinformatika dan sistem komputasi berkinerja tinggi menggunakan lingkungan Linux karena mendukung otomasi, akses jarak jauh, dan pengelolaan sumber daya.

**Terminal** adalah antarmuka untuk berinteraksi melalui teks. **Shell**, seperti Bash, membaca perintah lalu menjalankan program; terminal dan shell bukan hal yang sama.

Pada perintah berikut, `head` adalah program, `-n` adalah opsi, `5` adalah nilai opsi, dan `sekuens.fasta` adalah argumen nama berkas:

```bash
head -n 5 sekuens.fasta
```

Nama perintah biasanya dicari melalui variabel lingkungan `PATH`. Perintah `command -v mafft`, misalnya, membantu memeriksa apakah MAFFT tersedia dan lokasi program yang akan dipanggil.

### 2. Sistem berkas, jalur, dan organisasi proyek

Linux mengorganisasi berkas dalam hierarki direktori yang berakar pada `/`. Jalur absolut dimulai dari akar, sedangkan jalur relatif ditafsirkan dari direktori kerja saat ini.

```bash
pwd
ls -lh
mkdir -p proyek/{data/raw,data/processed,scripts,results,logs}
cd proyek
```

`pwd` menampilkan direktori kerja, sedangkan `ls -lh` menampilkan isi dengan rincian ukuran yang mudah dibaca. Ekspansi `{...}` pada contoh merupakan fitur Bash untuk membuat beberapa direktori sekaligus.

Gunakan direktori `data/raw` untuk masukan asli dan simpan hasil transformasi di lokasi berbeda. Pemisahan ini mengurangi risiko kehilangan data sumber dan memudahkan audit langkah analisis.

Linux umumnya membedakan huruf besar dan kecil pada nama berkas. `SampelA.fasta` dan `sampela.fasta` dapat merujuk ke dua berkas berbeda.

```bash
cp data/raw/sekuens.fasta data/processed/sekuens_salinan.fasta
less data/raw/sekuens.fasta
```

Gunakan `less` untuk membaca berkas teks tanpa langsung mengeditnya; tekan `q` untuk keluar. Waspadai `rm`, karena penghapusan melalui terminal biasanya tidak memindahkan berkas ke tempat sampah.

### 3. Izin akses dan eksekusi skrip

Izin dasar Linux adalah baca (`r`), tulis (`w`), dan eksekusi (`x`), masing-masing untuk pemilik, grup, dan pengguna lain. Pada direktori, izin eksekusi berarti izin menelusuri direktori tersebut, bukan menjalankannya sebagai program.

```bash
ls -l scripts/
chmod u+x scripts/analisis.sh
./scripts/analisis.sh
```

Baris awal skrip dapat menggunakan:

```bash
#!/usr/bin/env bash
```

Baris tersebut, disebut *shebang*, menentukan interpreter ketika skrip dieksekusi langsung. Alternatifnya, jalankan `bash scripts/analisis.sh` tanpa menambahkan izin eksekusi; izin baca tetap diperlukan.

Hindari menggunakan `sudo` untuk analisis rutin. Hak administrator yang tidak diperlukan dapat memperbesar dampak salah perintah dan membuat berkas hasil sulit dikelola.

### 4. Aliran data, pengalihan, dan pipeline

Program biasanya memiliki tiga aliran standar: **standard input** (`stdin`), **standard output** (`stdout`), dan **standard error** (`stderr`). Hasil utama sebaiknya dipisahkan dari pesan diagnostik agar mudah diproses kembali.

```bash
wc -l data/raw/sekuens.fasta > results/jumlah_baris.txt
head -n 4 data/raw/sekuens.fasta >> logs/pemeriksaan.log
```

Operator `>` membuat atau menimpa berkas, sedangkan `>>` menambahkan isi. Operator `2>` mengalihkan pesan kesalahan, dan `|` menghubungkan `stdout` suatu program ke `stdin` program berikutnya.

```bash
cut -f1 results/statistik.tsv |
    sort |
    uniq -d > results/id_duplikat.txt
```

Pipeline tersebut mengambil kolom pertama, mengurutkannya, lalu mencatat nilai yang berulang. Jika berkas memiliki header, header ikut diproses; struktur masukan harus selalu diperhatikan.

Pipeline memudahkan pemrosesan bertahap tanpa banyak berkas sementara. Namun, tidak semua program bekerja secara *streaming*: `sort`, misalnya, tetap perlu mengelola kumpulan data dan dapat memakai penyimpanan sementara.

### 5. Pemeriksaan format dan batas alat teks

Alat seperti `head`, `grep`, `cut`, `sort`, dan `awk` sangat berguna untuk inspeksi awal. Akan tetapi, memahami format biologis tetap lebih penting daripada menghafal perintah.

Pada FASTA, satu sekuens dapat ditulis dalam beberapa baris. Karena itu, `wc -l` menghitung baris, bukan jumlah sekuens; untuk FASTA yang valid, header dapat dihitung dengan:

```bash
awk '/^>/ {n++} END {print n+0}' data/raw/sekuens.fasta
```

**Miskonsepsi umum:** semua berkas sekuens dapat diproses dengan menghitung baris lalu membaginya dengan suatu konstanta.

**Koreksi:** FASTA memiliki jumlah baris sekuens yang bervariasi, dan FASTQ juga tidak aman diasumsikan selalu memakai representasi empat baris untuk semua berkas. Untuk data produksi, gunakan pembaca format yang sesuai, misalnya SeqKit atau pustaka Biopython.

Berkas terkompresi juga perlu diperlakukan sesuai formatnya:

```bash
gzip -t reads.fastq.gz
```

Perintah tersebut memeriksa integritas aliran gzip, bukan memvalidasi struktur FASTQ atau mutu biologis pembacaan.

### 6. Variabel, pengutipan, dan perulangan Bash

Variabel menyimpan nilai yang akan digunakan kembali. Gunakan tanda kutip ganda ketika memperluas variabel yang berisi jalur agar spasi tidak memecahnya menjadi beberapa argumen.

```bash
input="data/raw/sampel A.fasta"
head -n 2 "$input"
```

Tanda kutip tunggal mempertahankan teks secara literal, sedangkan tanda kutip ganda masih mengizinkan ekspansi variabel. Penugasan variabel tidak menggunakan spasi di sekitar `=`.

Perulangan berikut memeriksa setiap FASTA pada direktori masukan:

```bash
shopt -s nullglob
for file in data/raw/*.fasta; do
    printf 'Memeriksa: %s\n' "$file"
    awk '/^>/ {n++} END {print n+0}' "$file"
done
```

`nullglob` membuat pola yang tidak cocok berkembang menjadi daftar kosong, sehingga perulangan dilewati. Ini lebih aman daripada memperlakukan teks `*.fasta` sebagai nama berkas sungguhan.

### 7. Kegagalan, sumber daya, dan reproduksibilitas

Program mengembalikan **status keluar**; nilai `0` biasanya berarti berhasil. Skrip dapat memakai `set -euo pipefail` untuk mendeteksi banyak kegagalan, variabel yang belum disetel, dan kegagalan pada anggota pipeline.

Namun, pengaturan tersebut bukan jaminan bahwa analisis benar. Perilaku `-e` memiliki pengecualian pada struktur kontrol tertentu, sehingga pemeriksaan masukan dan keluaran tetap diperlukan.

Rekam perintah, versi perangkat lunak, parameter, versi basis data, serta lingkungan paket yang digunakan. Conda atau kontainer membantu pengelolaan lingkungan, tetapi reproduksibilitas juga bergantung pada data masukan dan dokumentasi.

Pada server bersama, jangan menjalankan pekerjaan berat di simpul masuk tanpa mengikuti kebijakan setempat. Gunakan penjadwal pekerjaan jika tersedia, dan sesuaikan jumlah thread program dengan sumber daya yang dialokasikan.

<a id="materi-3"></a>

## Tabel dan Diagram

### Perintah yang sering digunakan

| Kebutuhan | Perintah | Hal yang perlu diperhatikan |
|---|---|---|
| Mengetahui lokasi kerja | `pwd` | Jalur relatif bergantung pada lokasi ini |
| Melihat isi direktori | `ls -lh` | Berkas tersembunyi memerlukan opsi `-a` |
| Membaca awal berkas | `head -n 10 berkas` | Bukan validasi seluruh berkas |
| Membaca teks panjang | `less berkas` | Cocok untuk inspeksi interaktif |
| Menghitung baris | `wc -l berkas` | Tidak sama dengan menghitung sekuens |
| Mengambil kolom TSV | `cut -f1,3 berkas.tsv` | Pemisah bawaan adalah tab |
| Memproses kolom/pola | `awk 'program' berkas` | Logika harus sesuai format |
| Memeriksa sintaks Bash | `bash -n skrip.sh` | Tidak menguji hasil analisis |
| Melihat bantuan | `man awk` | Dokumentasi dapat berbeda antarimplementasi |

### Alur analisis berbasis skrip

```mermaid
flowchart TD
    A[Data asli] --> B[Pemeriksaan masukan]
    B --> C{Layak diproses?}
    C -->|Tidak| D[Catat masalah]
    C -->|Ya| E[Jalankan analisis]
    E --> F{Proses berhasil?}
    F -->|Tidak| D
    F -->|Ya| G[Periksa keluaran]
    G --> H[Interpretasi biologis]
    E --> I[Log dan parameter]
    G --> I
```

**Cara membaca diagram:** alur bergerak dari atas ke bawah; persegi menunjukkan kegiatan atau artefak, sedangkan belah ketupat menunjukkan keputusan. Cabang kegagalan menuju pencatatan masalah, bukan langsung ke interpretasi. Diagram menyederhanakan praktik nyata: pemeriksaan keluaran dapat memicu pengulangan analisis, dan status berhasil belum menjamin kesimpulan biologis valid.

<a id="materi-4"></a>

## Contoh Konkret

### Input: FASTA kecil dengan sekuens multibaris

Kita akan menghitung panjang sekuens, jumlah basa `N`, dan persentase GC. Contoh ini dibatasi pada FASTA DNA valid dengan alfabet `A`, `C`, `G`, `T`, dan `N`, serta ID unik.

```bash
mkdir -p data/raw results scripts

cat > data/raw/contoh.fasta <<'EOF'
>seq_A
ACGTACGT
GGCC
>seq_B
ATATNN
ATAT
>seq_C
GGGCCC
EOF
```

`seq_A` sengaja ditulis dalam dua baris untuk menunjukkan bahwa batas baris bukan batas sekuens. `N` menunjukkan nukleotida yang identitasnya tidak ditentukan.

### Langkah: menulis skrip perhitungan

Simpan kode berikut sebagai `scripts/statistik_fasta.sh`. Persentase GC dihitung hanya terhadap basa kanonik:

$$
\mathrm{GC}(\%) =
\frac{n_G+n_C}{n_A+n_C+n_G+n_T}\times 100
$$

Panjang total tetap mencakup `N`. Jika tidak ada basa kanonik, nilai GC dilaporkan sebagai `NA`.

```bash
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
    printf 'Pemakaian: %s input.fasta output.tsv\n' "$0" >&2
    exit 1
fi

input=$1
output=$2

if [[ ! -r "$input" || ! -s "$input" ]]; then
    printf 'Masukan tidak terbaca atau kosong: %s\n' "$input" >&2
    exit 1
fi

if [[ -e "$output" ]]; then
    printf 'Keluaran sudah ada: %s\n' "$output" >&2
    exit 1
fi

tmp=$(mktemp "${output}.tmp.XXXXXX")
trap 'rm -f -- "$tmp"' EXIT

awk '
function emit(    t, canonical, gc, n, pct) {
    if (id == "") return

    t = seq
    canonical = gsub(/[ACGT]/, "", t)
    t = seq
    gc = gsub(/[GC]/, "", t)
    t = seq
    n = gsub(/N/, "", t)

    pct = canonical ? sprintf("%.2f", 100*gc/canonical) : "NA"
    printf "%s\t%d\t%d\t%s\n", id, length(seq), n, pct
}
BEGIN {
    print "id\tpanjang_total\tjumlah_N\tGC_persen"
}
/^>/ {
    emit()
    id = substr($0, 2)
    sub(/[[:space:]].*$/, "", id)
    seq = ""
    next
}
{
    gsub(/[[:space:]]/, "", $0)
    seq = seq toupper($0)
}
END {
    emit()
}
' "$input" > "$tmp"

mv -- "$tmp" "$output"
printf 'Selesai: %s\n' "$output" >&2
```

Skrip menggabungkan baris sekuens sampai menemukan header berikutnya. Fungsi `emit()` menghitung statistik rekaman sebelumnya, sedangkan blok `END` memastikan rekaman terakhir ikut ditulis.

Berkas sementara dibuat di direktori keluaran dan baru dipindahkan setelah `awk` selesai. Direktori keluaran harus sudah tersedia; skrip ini juga bukan validator FASTA lengkap dan tidak dirancang untuk beberapa proses yang menulis nama keluaran sama secara bersamaan.

### Hasil: menjalankan dan memeriksa keluaran

```bash
bash -n scripts/statistik_fasta.sh

bash scripts/statistik_fasta.sh \
    data/raw/contoh.fasta \
    results/statistik.tsv \
    2> results/statistik.log

cat results/statistik.tsv
```

Hasil yang diharapkan:

```text
id	panjang_total	jumlah_N	GC_persen
seq_A	12	0	66.67
seq_B	10	2	0.00
seq_C	6	0	100.00
```

Periksa bahwa jumlah baris data sama dengan jumlah rekaman masukan. Log menyimpan pesan penyelesaian atau kesalahan, sedangkan tabel hanya berisi hasil analisis.

### Interpretasi biologis

`seq_A` memiliki delapan basa G/C dari dua belas basa kanonik. `seq_B` memiliki dua basa tidak diketahui; GC sebesar nol hanya berlaku pada delapan basa yang diketahui, bukan bukti bahwa kedua posisi `N` pasti bukan G atau C.

`seq_C` seluruhnya terdiri atas G dan C, tetapi panjangnya hanya enam basa. Komposisi fragmen sependek ini tidak cukup untuk menyimpulkan kandungan GC genom, identitas organisme, atau hubungan evolusioner.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Menghubungkan alignment dan filogenetik

Shell dapat mengotomatisasi pemanggilan perangkat lunak yang telah dipelajari sebelumnya. Jika MAFFT tersedia, contoh dasarnya adalah:

```bash
mafft --auto data/raw/homolog.fasta \
    > results/alignment.fasta \
    2> results/mafft.log
```

Keberhasilan perintah tidak menjamin bahwa semua sekuens homolog atau alignment layak untuk filogenetik. Pemeriksaan orientasi, daerah ambigu, kualitas alignment, dan pemilihan model evolusi tetap diperlukan.

### Mendukung pembelajaran mesin dan genomik

Dalam analisis scikit-learn atau deep learning, shell dapat mengatur ekstraksi fitur, pelatihan, dan evaluasi sebagai tahapan terpisah. Skrip juga membantu memastikan bahwa setiap eksperimen menggunakan berkas konfigurasi dan lingkungan yang terdokumentasi.

Namun, otomatisasi tidak mencegah kebocoran data. Sekuens yang sangat mirip atau sampel dari individu yang sama tetap dapat menghasilkan evaluasi menyesatkan jika pembagian data dilakukan tanpa mempertimbangkan hubungan biologisnya.

<a id="materi-6"></a>

## Ringkasan

- Linux menyediakan lingkungan kerja untuk mengelola data dan menjalankan perangkat lunak bioinformatika.
- Pipeline menghubungkan program melalui aliran data; pengalihan memisahkan hasil dan pesan diagnostik.
- Pengutipan variabel, pemeriksaan masukan, dan pengelolaan kegagalan membuat skrip lebih andal.
- Struktur format biologis menentukan cara menghitung dan memproses rekaman.
- Reproduksibilitas memerlukan data, kode, parameter, versi perangkat lunak, dan pemeriksaan hasil.
- Otomatisasi mempercepat proses, tetapi tidak menggantikan penilaian biologis.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan terminal, shell, dan program. Apa yang terjadi ketika Anda menjalankan `head -n 5 sampel.fasta`?
2. Mengapa `wc -l` tidak dapat digunakan langsung untuk menghitung jumlah sekuens FASTA? Tulis perintah yang sesuai untuk FASTA valid.
3. Sebuah sekuens memiliki 20 basa A, 10 C, 15 G, 5 T, dan 10 N. Hitung panjang total serta GC berdasarkan basa kanonik, lalu jelaskan penyebutnya.
4. Modifikasi skrip contoh agar menambahkan kolom persentase `N` terhadap panjang total. Bagaimana Anda menangani rekaman kosong?
5. Susun rancangan otomasi analisis beberapa FASTA yang mencakup pemeriksaan masukan, penamaan keluaran unik, pencatatan versi program, serta penanganan kegagalan satu sampel.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **GNU Bash Reference Manual** — sintaks Bash, ekspansi, pengalihan, dan status keluar.
- **GNU Coreutils Manual** — penggunaan utilitas seperti `sort`, `cut`, `wc`, dan `head`.
- **The Carpentries: The Unix Shell** — latihan navigasi, pipeline, dan otomasi untuk penelitian.
- **Dokumentasi SeqKit** — pemrosesan FASTA/FASTQ menggunakan alat yang memahami format sekuens.
- **NCBI** — penjelasan format FASTA dan konteks penggunaan data sekuens.
- **Dokumentasi Biopython** — pembacaan serta penulisan rekaman sekuens ketika kebutuhan melampaui pemrosesan teks sederhana.
