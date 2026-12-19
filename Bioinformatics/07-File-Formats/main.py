"""Demonstrasi format biologis, seluruhnya memakai data di memori.

Python 3.12, hanya standard library; tidak membaca atau menulis berkas.
Parser sengaja dibatasi pada subset yang dijelaskan, bukan pengganti
validator lengkap atau pustaka bioinformatika untuk data produksi.
"""

import re
from dataclasses import dataclass


DNA_IUPAC = set("ACGTRYSWKMBDHVN")

FASTA = """>chrDemo rakitan sintetis demo-v1
ACGTACGT
ACGT
>fragmenN contoh basa ambigu
ACGTRN
"""

FASTQ = """@read001
ACGTTCGT
+
IIIIIIII
"""

GENBANK = """LOCUS       chrDemo                   12 bp    DNA     linear   SYN 01-JAN-2025
DEFINITION  Referensi sintetis untuk pembelajaran.
ACCESSION   DEMO0001
VERSION     DEMO0001.1
FEATURES             Location/Qualifiers
     source          1..12
                     /organism="synthetic construct"
     gene            1..8
                     /gene="demoGene"
ORIGIN
        1 acgtacgtac gt
//
"""

SAM = (
    "@HD\tVN:1.6\tSO:unsorted\n"
    "@SQ\tSN:chrDemo\tLN:12\n"
    "read001\t0\tchrDemo\t1\t60\t8M\t*\t0\t0\tACGTTCGT\tIIIIIIII\tNM:i:1\n"
)

VCF = """##fileformat=VCFv4.3
##reference=demo-v1
##contig=<ID=chrDemo,length=12>
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\tsampleDemo
chrDemo\t5\t.\tA\tT\t40\tPASS\t.\tGT\t0/1
"""


@dataclass(frozen=True)
class Read:
    nama: str
    sekuens: str
    kualitas: str

    def skor_phred(self) -> list[int]:
        """Contoh ini memakai pengodean Phred+33 secara eksplisit."""
        return [ord(karakter) - 33 for karakter in self.kualitas]


def pastikan(kondisi: bool, pesan: str) -> None:
    """Validasi eksplisit tetap aktif ketika Python dijalankan dengan -O."""
    if not kondisi:
        raise ValueError(pesan)


def validasi_dna(sekuens: str) -> None:
    pastikan(bool(sekuens), "Sekuens DNA kosong.")
    pastikan(set(sekuens) <= DNA_IUPAC, "Ada simbol DNA yang tidak didukung.")


def parse_fasta(teks: str) -> dict[str, tuple[str, str]]:
    """Membaca FASTA DNA multirekaman; identifier harus unik."""
    hasil: dict[str, tuple[str, str]] = {}
    identifier = ""
    deskripsi = ""
    potongan: list[str] = []

    def simpan() -> None:
        if identifier:
            sekuens = "".join(potongan).upper()
            validasi_dna(sekuens)
            pastikan(identifier not in hasil, "Identifier FASTA duplikat.")
            hasil[identifier] = (deskripsi, sekuens)

    for mentah in teks.splitlines():
        baris = mentah.strip()
        if not baris:
            continue
        if baris.startswith(">"):
            simpan()
            header = baris[1:].split(maxsplit=1)
            pastikan(bool(header), "Header FASTA kosong.")
            identifier = header[0]
            deskripsi = header[1] if len(header) == 2 else ""
            potongan = []
        else:
            pastikan(bool(identifier), "Sekuens muncul sebelum header FASTA.")
            potongan.append(baris)
    simpan()
    pastikan(bool(hasil), "Tidak ada rekaman FASTA.")
    return hasil


def parse_fastq(teks: str) -> list[Read]:
    """Subset FASTQ empat baris per rekaman, dengan Phred+33."""
    baris = teks.splitlines()
    pastikan(bool(baris) and len(baris) % 4 == 0, "FASTQ harus berkelompok empat baris.")
    hasil = []
    for i in range(0, len(baris), 4):
        header, sekuens, pemisah, kualitas = baris[i:i + 4]
        pastikan(header.startswith("@") and bool(header[1:].strip()),
                 "Header FASTQ tidak valid.")
        pastikan(pemisah.startswith("+"), "Pemisah FASTQ harus diawali '+'.")
        if pemisah[1:]:
            pastikan(pemisah[1:] == header[1:], "Header setelah '+' tidak cocok.")
        sekuens = sekuens.upper()
        validasi_dna(sekuens)
        pastikan(len(sekuens) == len(kualitas),
                 "Panjang sekuens dan kualitas FASTQ berbeda.")
        pastikan(all(33 <= ord(c) <= 126 for c in kualitas),
                 "Karakter kualitas di luar rentang Phred+33.")
        hasil.append(Read(header[1:].split()[0], sekuens, kualitas))
    return hasil


def parse_genbank_demo(teks: str) -> tuple[str, str, tuple[int, int]]:
    """Hanya satu rekaman dengan fitur gene sederhana berupa awal..akhir."""
    locus = re.search(r"^LOCUS\s+(\S+)\s+(\d+)\s+bp\b", teks, re.MULTILINE)
    origin = re.search(r"^ORIGIN\s*\n(.*?)^//\s*$",
                       teks, re.MULTILINE | re.DOTALL)
    gene = re.search(r"^     gene\s+(\d+)\.\.(\d+)\s*$", teks, re.MULTILINE)
    pastikan(locus is not None and origin is not None and gene is not None,
             "GenBank tidak cocok dengan subset demonstrasi.")
    nama, panjang = locus.group(1), int(locus.group(2))
    sekuens = re.sub(r"[\s\d]", "", origin.group(1)).upper()
    validasi_dna(sekuens)
    awal, akhir = map(int, gene.groups())
    pastikan(len(sekuens) == panjang, "Panjang LOCUS tidak cocok dengan ORIGIN.")
    pastikan(1 <= awal <= akhir <= panjang, "Koordinat gene di luar referensi.")
    return nama, sekuens, (awal, akhir)


def parse_sam_demo(teks: str, referensi: dict[str, str]) -> list[dict]:
    """Subset SAM: read terpetakan maju, CIGAR hanya operasi M."""
    hasil = []
    kamus_sq = {}
    for baris in teks.splitlines():
        kolom = baris.split("\t")
        if baris.startswith("@SQ\t"):
            tag = dict(item.split(":", 1) for item in kolom[1:])
            kamus_sq[tag["SN"]] = int(tag["LN"])
            continue
        if baris.startswith("@"):
            continue

        pastikan(len(kolom) >= 11, "SAM membutuhkan sedikitnya 11 kolom.")
        nama, flag, krom, pos, mapq, cigar, _, _, _, seq, qual = kolom[:11]
        flag, pos, mapq = int(flag), int(pos), int(mapq)
        pastikan(flag == 0, "Demo SAM hanya mendukung FLAG=0.")
        pastikan(krom in referensi and krom in kamus_sq, "Referensi SAM tidak dikenal.")
        pastikan(kamus_sq[krom] == len(referensi[krom]), "Panjang @SQ tidak cocok.")
        pastikan(0 <= mapq <= 255, "MAPQ di luar rentang SAM.")
        cocok = re.fullmatch(r"([1-9]\d*)M", cigar)
        pastikan(cocok is not None, "Demo SAM hanya mendukung CIGAR nM.")
        panjang = int(cocok.group(1))
        validasi_dna(seq)
        pastikan(len(seq) == panjang == len(qual), "Panjang CIGAR/SEQ/QUAL berbeda.")
        pastikan(all(33 <= ord(c) <= 126 for c in qual), "QUAL SAM tidak valid.")
        pastikan(1 <= pos and pos + panjang - 1 <= len(referensi[krom]),
                 "Alignment keluar dari referensi.")
        hasil.append({
            "nama": nama, "krom": krom, "pos": pos, "mapq": mapq,
            "cigar": cigar, "seq": seq, "qual": qual,
        })
    return hasil


def parse_vcf_demo(teks: str, referensi: dict[str, str]) -> list[dict]:
    """Subset VCF: SNV bialelik, satu sampel diploid dengan FORMAT=GT."""
    baris = teks.splitlines()
    pastikan(bool(baris) and baris[0] == "##fileformat=VCFv4.3",
             "Versi VCF contoh harus dideklarasikan.")
    header = next((b for b in baris if b.startswith("#CHROM\t")), "")
    pastikan(header.split("\t") == [
        "#CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER",
        "INFO", "FORMAT", "sampleDemo",
    ], "Header VCF tidak cocok dengan subset demonstrasi.")

    hasil = []
    for baris_data in baris:
        if baris_data.startswith("#"):
            continue
        kolom = baris_data.split("\t")
        pastikan(len(kolom) == 10, "VCF contoh membutuhkan sepuluh kolom.")
        krom, pos, _, ref, alt, qual, status, _, fmt, gt = kolom
        pos = int(pos)
        pastikan(krom in referensi, "Kontig VCF tidak dikenal.")
        pastikan(len(ref) == len(alt) == 1 and ref in "ACGT" and alt in "ACGT",
                 "Demo VCF hanya mendukung SNV bialelik A/C/G/T.")
        pastikan(ref != alt, "REF dan ALT harus berbeda.")
        pastikan(1 <= pos <= len(referensi[krom]), "POS VCF di luar referensi.")
        pastikan(referensi[krom][pos - 1] == ref, "REF VCF tidak cocok dengan FASTA.")
        pastikan(fmt == "GT" and re.fullmatch(r"[01.][/|][01.]", gt) is not None,
                 "Genotipe di luar subset demonstrasi.")
        if qual != ".":
            pastikan(float(qual) >= 0, "QUAL VCF harus nonnegatif.")
        hasil.append({
            "krom": krom, "pos": pos, "ref": ref, "alt": alt,
            "qual": qual, "filter": status, "gt": gt,
        })
    return hasil


def main() -> None:
    print("FORMAT BIOLOGIS — data sintetis, seluruh proses di memori")
    print("Parser edukatif terbatas; bukan validator semua variasi format.\n")

    fasta = parse_fasta(FASTA)
    referensi = {nama: seq for nama, (_, seq) in fasta.items()}
    print("1. FASTA: identifier, deskripsi, dan sekuens; tanpa kualitas basa.")
    for nama, (deskripsi, seq) in fasta.items():
        print(f"   {nama}: {len(seq)} basa, {seq}; {deskripsi}")
    print("   N = tidak diketahui; R = A atau G. Parser ini khusus DNA, bukan protein.")

    reads = parse_fastq(FASTQ)
    read = reads[0]
    print("\n2. FASTQ: satu kualitas untuk setiap basa; demo memakai Phred+33.")
    print(f"   {read.nama}: {read.sekuens}, kualitas={read.kualitas}")
    print(f"   Skor per basa: {read.skor_phred()}")
    for q in (20, 30, 40):
        print(f"   Q{q}: estimasi P(error) = {10 ** (-q / 10):.4g}")
    print("   Skor kualitas adalah estimasi, bukan jaminan kebenaran.")

    nama, seq, (awal, akhir) = parse_genbank_demo(GENBANK)
    pastikan(seq == referensi[nama], "GenBank dan FASTA tidak konsisten.")
    print("\n3. GenBank: sekuens beserta anotasi terstruktur.")
    print(f"   LOCUS {nama}, {len(seq)} bp; cocok dengan FASTA.")
    print(f"   gene {awal}..{akhir}: {seq[awal - 1:akhir]}")
    print("   Lokasi sederhana ini 1-based inklusif; Python memakai irisan 0-based.")
    print("   join(), complement(), dan lokasi parsial tidak diparse dalam demo.")

    alignment = parse_sam_demo(SAM, referensi)[0]
    pastikan((alignment["nama"], alignment["seq"], alignment["qual"]) ==
             (read.nama, read.sekuens, read.kualitas),
             "Read SAM tidak cocok dengan FASTQ.")
    print("\n4. SAM/BAM: representasi hasil pemetaan read.")
    print(f"   {alignment['nama']} -> {alignment['krom']}:{alignment['pos']}, "
          f"CIGAR={alignment['cigar']}, FLAG=0, MAPQ={alignment['mapq']}")
    print("   FLAG=0: read terpetakan maju, bukan pasangan dalam contoh ini.")
    print("   M mencakup basa cocok maupun mismatch; bukan berarti semuanya cocok.")
    print("   MAPQ menilai pemetaan, berbeda dari kualitas pemanggilan setiap basa.")
    print("   BAM adalah representasi biner data alignment, umumnya berkompresi BGZF.")
    print("   BAM tidak didemokan sebagai teks; mengganti ekstensi bukan konversi.")

    mismatch = []
    for indeks, basa in enumerate(alignment["seq"]):
        pos = alignment["pos"] + indeks
        ref = referensi[alignment["krom"]][pos - 1]
        if ref != basa:
            mismatch.append((alignment["krom"], pos, ref, basa))
    print(f"   Perbandingan ke referensi menemukan: {mismatch}")

    varian = parse_vcf_demo(VCF, referensi)[0]
    kandidat = (varian["krom"], varian["pos"], varian["ref"], varian["alt"])
    pastikan(kandidat in mismatch, "Varian contoh tidak didukung mismatch read.")
    print("\n5. VCF: kandidat variasi relatif terhadap rakitan demo-v1.")
    print(f"   {varian['krom']}:{varian['pos']} "
          f"{varian['ref']}>{varian['alt']}; "
          f"QUAL={varian['qual']}, FILTER={varian['filter']}, GT={varian['gt']}")
    print("   POS SAM/VCF bersifat 1-based; referensi Python diakses dengan POS-1.")
    print("   GT 0/1 menyatakan heterozigot tak berfase: alel REF dan ALT pertama.")
    print("   QUAL VCF bukan kualitas basa FASTQ; FILTER=PASS bukan bukti kepastian.")
    print("   GT dan QUAL di sini data ilustratif, bukan hasil inferensi satu read.")
    print("   Satu mismatch belum membuktikan varian: perlu kedalaman, kualitas,")
    print("   dukungan antar-read, bias strand, dan kecocokan rakitan referensi.")

    print("\n6. Contoh pemeriksaan yang sengaja gagal:")
    kasus = [
        ("FASTQ: panjang kualitas salah",
         lambda: parse_fastq("@rusak\nACGT\n+\nIII\n")),
        ("VCF: REF salah terhadap FASTA",
         lambda: parse_vcf_demo(
             VCF.replace("chrDemo\t5\t.\tA\tT", "chrDemo\t5\t.\tC\tT"),
             referensi,
         )),
    ]
    for label, pemeriksaan in kasus:
        try:
            pemeriksaan()
        except ValueError as kesalahan:
            print(f"   Terdeteksi [{label}]: {kesalahan}")
        else:
            raise RuntimeError(f"Contoh tidak valid justru diterima: {label}")

    print("\nAlur representasi: FASTA referensi + FASTQ read -> SAM/BAM -> kandidat VCF.")
    print("GenBank menambahkan konteks anotasi; ID kontig dan versi rakitan harus cocok.")
    print("Semua pemeriksaan contoh selesai tanpa berkas, jaringan, atau alat eksternal.")


if __name__ == "__main__":
    main()
