# Workflow Reproducible: Snakemake & Nextflow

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

> **Inti materi:** Workflow yang reproducible mengubah rangkaian analisis bioinformatika menjadi proses yang terdokumentasi, dapat dijalankan ulang, dan dapat diperiksa dari data masukan sampai hasil akhir.

<a id="materi-1"></a>

## Tujuan Pembelajaran

Setelah mempelajari materi ini, mahasiswa mampu:

- Menjelaskan hubungan antara workflow, dependensi, lingkungan perangkat lunak, dan reproducibility.
- Membandingkan pendekatan berbasis aturan pada Snakemake dengan pendekatan dataflow pada Nextflow.
- Membuat workflow sederhana yang memproses beberapa sampel secara otomatis.
- Menggunakan lingkungan perangkat lunak, pencatatan eksekusi, dan mekanisme melanjutkan pekerjaan secara tepat.
- Menilai apakah hasil workflow cukup terlacak untuk mendukung interpretasi biologis.

<a id="materi-2"></a>

## Konsep Utama

### Mengapa skrip saja belum cukup?

Analisis bioinformatika biasanya merupakan rangkaian pekerjaan yang saling bergantung. Pada variant calling, misalnya, pemetaan read harus selesai sebelum pengolahan alignment dan pemanggilan varian dapat dilakukan.

Skrip shell dapat menjalankan semua langkah tersebut, tetapi pengelolaan banyak sampel, kegagalan parsial, dan pembagian sumber daya cepat menjadi rumit. Workflow manager membantu menentukan pekerjaan yang siap dijalankan, pekerjaan yang perlu diulang, dan pekerjaan yang dapat berjalan paralel.

Namun, workflow manager tidak otomatis menjamin kebenaran ilmiah. Alur yang berjalan tanpa galat tetap dapat menggunakan genom referensi yang salah atau parameter yang tidak sesuai.

### Reproducibility sebagai rekaman analisis

Dalam materi ini, **reproducibility** berarti kemampuan menjalankan kembali analisis menggunakan data, kode, parameter, dan lingkungan yang terdokumentasi untuk memperoleh hasil yang konsisten. Istilah ini dapat digunakan berbeda antarbidang, sehingga definisi operasional perlu dinyatakan.

Komponen yang perlu dicatat meliputi:

- **Data:** lokasi, identitas sampel, format, dan checksum.
- **Kode:** versi workflow dan skrip pendukung, idealnya melalui commit Git.
- **Parameter:** ambang penyaringan, opsi alat, dan pilihan model.
- **Lingkungan:** versi perangkat lunak beserta dependensinya.
- **Referensi:** versi genom, anotasi, dan basis data.
- **Eksekusi:** perintah, log, sumber daya, dan status pekerjaan.

Reproducibility tidak selalu berarti berkas keluaran identik byte demi byte. Timestamp, pengurutan paralel, algoritme stokastik, dan perbedaan perangkat keras dapat menyebabkan variasi; kriteria kesetaraan hasil perlu ditetapkan sesuai analisis.

### DAG dan dependensi pekerjaan

Workflow sering direpresentasikan sebagai **directed acyclic graph**, atau DAG. Simpul menggambarkan pekerjaan, sedangkan sisi berarah menyatakan dependensi yang tidak membentuk siklus.

Pekerjaan hanya dapat dimulai setelah masukan yang dibutuhkannya tersedia. Sebaliknya, pekerjaan untuk sampel berbeda dapat berjalan bersamaan jika tidak saling bergantung dan sumber daya mencukupi.

Bedakan definisi langkah dengan instans pekerjaan. Satu definisi pemeriksaan kualitas dapat menghasilkan banyak pekerjaan, masing-masing untuk sampel berbeda.

### Snakemake: aturan berbasis target berkas

Snakemake mendeskripsikan analisis melalui **rule** yang memiliki masukan, keluaran, dan tindakan. Pengguna menentukan target akhir; Snakemake menelusuri aturan yang diperlukan untuk menghasilkan target tersebut.

Wildcard seperti `{sample}` menggeneralisasi aturan untuk banyak sampel. Jika sebuah aturan menghasilkan `results/qc/{sample}_fastqc.zip`, Snakemake dapat menerapkannya pada sampel `A` maupun `B`.

Pendekatan ini cocok ketika hubungan analisis mudah dinyatakan sebagai dependensi antarberkas. Berkas konfigurasi dapat memisahkan parameter penelitian dari logika workflow.

### Nextflow: proses yang dihubungkan oleh channel

Nextflow menggunakan **process** sebagai unit komputasi dan **channel** untuk mengalirkan data antarpemrosesan. Process dijalankan ketika masukan yang diperlukan tersedia.

Pada DSL2, beberapa process dapat disusun dalam blok `workflow` dan dipisahkan menjadi modul. Channel dapat membawa berkas maupun tuple yang mempertahankan hubungan antara identitas sampel, metadata, dan data.

Pemetaan sampel harus dijaga secara eksplisit. Menggabungkan dua channel berdasarkan urutan kedatangan saja berisiko memasangkan data yang salah, terutama pada eksekusi paralel.

### Lingkungan, sumber daya, dan executor

Conda membantu menyediakan perangkat lunak beserta dependensinya. Namun, mencantumkan versi alat utama belum mengunci seluruh lingkungan; dependensi transitif masih dapat berubah jika tidak dikunci.

Container dapat meningkatkan portabilitas, tetapi tag image juga dapat berubah. Untuk pencatatan yang lebih kuat, gunakan identitas image yang immutable, seperti digest, serta simpan definisi lingkungan.

**Executor** menentukan tempat pekerjaan dijalankan, misalnya komputer lokal atau scheduler klaster. Permintaan CPU, memori, dan waktu perlu sesuai dengan karakteristik pekerjaan; menambah thread tidak menjamin percepatan jika alat tidak memanfaatkannya.

### Cache, resume, dan kegagalan parsial

Snakemake menilai kebutuhan menjalankan ulang pekerjaan berdasarkan keadaan keluaran serta informasi seperti perubahan masukan, parameter, atau kode, sesuai versi dan konfigurasi. Nextflow menggunakan informasi cache tugas dan direktori kerja untuk melanjutkan eksekusi dengan `-resume`.

Mekanisme ini menghemat waktu, tetapi bukan pengganti arsip. Menghapus direktori kerja Nextflow, mengubah data tanpa pelacakan yang baik, atau salah mendefinisikan keluaran dapat mengganggu penggunaan ulang hasil.

**Miskonsepsi umum:** “Jika workflow berhasil dijalankan, analisis pasti reproducible.”

**Koreksi:** Keberhasilan eksekusi hanya menunjukkan bahwa pekerjaan selesai menurut aturan yang ditulis. Reproducibility juga membutuhkan identitas data, lingkungan, referensi, parameter, dan riwayat analisis yang dapat ditelusuri.

<a id="materi-3"></a>

## Tabel dan Diagram

| Aspek | Snakemake | Nextflow |
|---|---|---|
| Unit utama | Rule | Process |
| Model dependensi | Masukan dan keluaran berkas | Aliran nilai melalui channel |
| Penyusunan analisis | Menelusuri kebutuhan target | Menghubungkan process dalam workflow |
| Generalisasi sampel | Wildcard dan daftar sampel | Channel, tuple, dan operator |
| Kelanjutan eksekusi | Menjalankan pekerjaan yang dinilai perlu | Menggunakan `-resume` dan cache tugas |
| Pemisahan konfigurasi | Berkas konfigurasi dan profile | Berkas konfigurasi dan profile |
| Portabilitas | Lingkungan perangkat lunak dan executor | Lingkungan perangkat lunak dan executor |

Perbedaan tersebut bukan pemisahan mutlak: keduanya mendukung workflow kompleks, container, dan eksekusi terdistribusi. Pilihan sebaiknya mempertimbangkan kebutuhan proyek, pengalaman tim, dan ekosistem workflow yang digunakan.

```mermaid
flowchart TD
    A[Manifest sampel] --> B[Validasi masukan]
    B --> C[FastQC sampel A]
    B --> D[FastQC sampel B]
    E[Lingkungan terkunci] --> C
    E --> D
    C --> F[MultiQC]
    D --> F
    F --> G[Laporan gabungan]
    G --> H[Evaluasi biologis]
```

**Cara membaca diagram:** Alur dibaca dari atas ke bawah. Simpul menunjukkan masukan, pekerjaan, atau hasil; panah menunjukkan kebutuhan dependensi, termasuk lingkungan perangkat lunak untuk FastQC. Diagram menyederhanakan analisis menjadi dua sampel dan tidak menampilkan scheduler, cache, maupun seluruh pencatatan eksekusi.

<a id="materi-4"></a>

## Contoh Konkret

### Kasus: pemeriksaan kualitas read sebelum analisis lanjutan

Misalkan tersedia dua sampel sekuensing **single-end**, masing-masing dalam satu berkas FASTQ terkompresi. Tujuannya menghasilkan laporan FastQC per sampel dan ringkasan MultiQC untuk membandingkan kualitas teknis.

Masukan yang digunakan adalah `data/A.fastq.gz` dan `data/B.fastq.gz`. Nama berkas sengaja dibuat sederhana agar contoh berfokus pada mekanisme workflow.

Buat direktori `data` dan `envs`, lalu tempatkan data serta berkas kode berikut pada direktori proyek. Untuk latihan, gunakan data FASTQ nyata yang memang boleh diakses; contoh ini tidak menyertakan data sekuensing.

### Lingkungan perangkat lunak bersama

Simpan sebagai `envs/qc.yaml`:

```yaml
channels:
  - conda-forge
  - bioconda
dependencies:
  - fastqc=0.12.1
  - multiqc=1.21
```

Versi tersebut merupakan contoh versi yang ditetapkan untuk latihan, bukan pernyataan bahwa keduanya adalah versi terbaru. Berkas ini membatasi versi alat utama, tetapi belum merupakan penguncian lengkap seluruh dependensi.

Snakemake dan Nextflow sendiri perlu dipasang serta versinya dicatat secara terpisah. Nextflow juga memerlukan Java yang sesuai dengan versi Nextflow yang digunakan.

### Implementasi Snakemake

Simpan kode berikut sebagai `Snakefile`:

```python
SAMPLES = ["A", "B"]

rule all:
    input:
        "results/multiqc_report.html"

rule fastqc:
    input:
        "data/{sample}.fastq.gz"
    output:
        html="results/qc/{sample}_fastqc.html",
        zip="results/qc/{sample}_fastqc.zip"
    threads: 1
    conda:
        "envs/qc.yaml"
    shell:
        """
        mkdir -p results/qc
        fastqc --threads {threads} \
            --outdir results/qc {input:q}
        """

rule multiqc:
    input:
        expand(
            "results/qc/{sample}_fastqc.zip",
            sample=SAMPLES
        )
    output:
        "results/multiqc_report.html"
    conda:
        "envs/qc.yaml"
    shell:
        """
        multiqc {input:q} \
            --outdir results \
            --filename multiqc_report.html \
            --force
        """
```

`rule all` menyatakan target akhir, sedangkan `expand` membangun daftar laporan yang dibutuhkan. Snakemake kemudian membuat pekerjaan FastQC untuk setiap sampel sebelum menjalankan MultiQC.

Periksa rencana eksekusi sebelum menjalankan pekerjaan:

```bash
snakemake --dry-run --cores 2 --use-conda
snakemake --cores 2 --use-conda
```

Dry run membantu menemukan masukan yang hilang atau aturan yang tidak dapat dihubungkan. Pemeriksaan ini tidak menjalankan alat, sehingga tidak membuktikan bahwa isi FASTQ valid.

### Implementasi Nextflow DSL2

Simpan kode berikut sebagai `main.nf`:

```groovy
nextflow.enable.dsl = 2

params.reads = 'data/*.fastq.gz'

process FASTQC {
    tag "${reads.simpleName}"

    cpus 1
    conda "${projectDir}/envs/qc.yaml"
    publishDir 'results/qc', mode: 'copy'

    input:
    path reads

    output:
    path '*_fastqc.zip', emit: zip
    path '*_fastqc.html', emit: html

    script:
    """
    fastqc --threads ${task.cpus} --outdir . "${reads}"
    """
}

process MULTIQC {
    conda "${projectDir}/envs/qc.yaml"
    publishDir 'results/multiqc', mode: 'copy'

    input:
    path reports

    output:
    path 'multiqc_report.html'

    script:
    """
    multiqc . --outdir . \
        --filename multiqc_report.html --force
    """
}

workflow {
    reads_ch = Channel.fromPath(
        params.reads,
        checkIfExists: true
    )

    FASTQC(reads_ch)
    MULTIQC(FASTQC.out.zip.collect())
}
```

Channel masukan mengirimkan setiap FASTQ ke process `FASTQC`. Operator `collect()` mengumpulkan seluruh arsip hasil sebelum satu pekerjaan `MULTIQC` dijalankan.

Jalankan dengan:

```bash
mkdir -p reports

nextflow run main.nf \
  -with-conda \
  -with-report reports/execution.html \
  -with-trace reports/trace.tsv
```

Untuk melanjutkan setelah kegagalan atau menjalankan ulang dengan penggunaan cache:

```bash
nextflow run main.nf -with-conda -resume
```

Pertahankan direktori kerja dan metadata eksekusi jika ingin menggunakan `-resume`. Direktori `publishDir` adalah lokasi salinan hasil untuk pengguna, bukan pengganti mekanisme dependensi antartugas.

### Hasil dan interpretasi biologis

Kedua implementasi menghasilkan laporan FastQC per sampel serta laporan gabungan MultiQC. Pada contoh Nextflow, laporan gabungan dipublikasikan ke `results/multiqc`, sedangkan contoh Snakemake menempatkannya langsung di `results`.

Periksa distribusi kualitas basa, kandungan GC, panjang read, dan indikasi adaptor. Perbedaan mencolok antarsampel dapat menandakan variasi preparasi pustaka, kualitas sekuensing, atau komposisi biologis.

Sebagai skenario interpretasi, apabila sampel B menunjukkan penurunan kualitas pada ujung read, pertimbangkan pemeriksaan lebih lanjut sebelum pemetaan. Namun, jangan langsung menyimpulkan bahwa B harus dibuang: keputusan bergantung pada tujuan analisis dan dampaknya terhadap hasil hilir.

Komposisi basa yang tidak seragam juga tidak selalu menunjukkan masalah. Pada RNA-seq atau metagenomik, karakter biologis pustaka dapat memengaruhi pola QC; label peringatan FastQC bukan keputusan biologis otomatis.

### Batas contoh dan pengembangan

Contoh ini belum memvalidasi struktur FASTQ, metadata eksperimen, atau identitas sampel secara menyeluruh. Untuk paired-end, gunakan pasangan R1 dan R2 yang ditentukan melalui manifest, bukan mengasumsikan bahwa urutan hasil pencarian berkas selalu benar.

Untuk proyek nyata, tambahkan log alat, pemeriksaan keluaran, dan pengujian menggunakan dataset kecil. Simpan pula checksum masukan, versi workflow, parameter eksekusi, serta lingkungan yang telah dikunci.

<a id="materi-5"></a>

## Hubungan dengan Bioinformatika

### Genome assembly dan analisis varian

Pada genome assembly, workflow dapat menghubungkan QC, pemilihan read, assembly, polishing, dan evaluasi. Parameter serta versi assembler penting dicatat karena perubahan keduanya dapat mengubah struktur assembly.

Pada variant calling, identitas genom referensi harus konsisten dengan indeks, anotasi, dan basis data yang digunakan. Keluaran yang valid secara format belum tentu valid secara biologis jika koordinat berasal dari versi referensi berbeda.

### Ekspresi gen, enrichment, dan single-cell

Untuk clustering dan PCA, workflow membantu melacak normalisasi, pemilihan fitur, dan seed acak. Namun, hasil kelompok tetap memerlukan pemeriksaan batch effect serta kesesuaian dengan desain eksperimen.

Pada enrichment, catat versi anotasi, metode pengujian, dan himpunan gen latar. Untuk single-cell RNA-seq, dokumentasikan pula kriteria penyaringan sel, deteksi doublet, dan strategi integrasi; seluruhnya memengaruhi interpretasi populasi sel.

### Metagenomik dan provenance

Dalam metagenomik, pembaruan basis data dapat mengubah klasifikasi taksonomi meskipun read yang dianalisis sama. Karena itu, mencatat nama alat saja tidak cukup: versi dan identitas basis data juga diperlukan.

Prinsip yang menyatukan seluruh kasus tersebut adalah **provenance**, yaitu asal-usul dan riwayat transformasi data. Workflow yang baik memungkinkan penelusuran hasil biologis kembali ke data serta keputusan analisisnya.

<a id="materi-6"></a>

## Ringkasan

- Workflow manager mengatur dependensi, paralelisme, dan pengulangan pekerjaan, bukan menggantikan penilaian ilmiah.
- Snakemake menekankan aturan berbasis berkas; Nextflow menekankan process dan channel.
- Reproducibility membutuhkan data, kode, parameter, lingkungan, referensi, serta catatan eksekusi.
- Cache dan resume mempercepat pekerjaan, tetapi tidak menggantikan arsip dan validasi.
- Interpretasi QC harus mempertimbangkan jenis eksperimen dan dampaknya terhadap analisis biologis berikutnya.

<a id="materi-7"></a>

## Pertanyaan Latihan

1. Jelaskan perbedaan antara satu definisi rule atau process dan beberapa instans pekerjaan ketika workflow menganalisis banyak sampel.
2. Pada contoh Snakemake, apa fungsi `expand`, dan mengapa MultiQC harus menunggu seluruh laporan FastQC?
3. Pada contoh Nextflow, apa akibatnya jika `collect()` dihilangkan sebelum pemanggilan `MULTIQC`?
4. Anda memperoleh klasifikasi metagenomik berbeda setelah menjalankan ulang workflow enam bulan kemudian. Informasi apa saja yang perlu diperiksa untuk menelusuri penyebabnya?
5. Rancang pengembangan workflow untuk data paired-end yang mencakup manifest sampel, validasi pasangan read, pencatatan lingkungan, dan kriteria evaluasi hasil.

<a id="materi-8"></a>

## Bacaan Lanjutan

- **Dokumentasi resmi Snakemake:** tutorial, aturan, pengelolaan lingkungan, profile, dan eksekusi pada klaster.
- **Dokumentasi resmi Nextflow:** DSL2, process, channel, operator, konfigurasi, cache, dan resume.
- **Dokumentasi nf-core:** pedoman pengembangan serta penggunaan pipeline Nextflow yang terstandardisasi.
- **Dokumentasi FastQC dan MultiQC:** penjelasan metrik kualitas dan batas interpretasi laporan.
- **The Turing Way:** panduan praktik penelitian reproducible, pengelolaan proyek, pengujian, dan kolaborasi.
