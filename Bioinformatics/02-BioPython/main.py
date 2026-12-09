"""Pengenalan Biopython melalui simulasi kecil berbasis standard library.

Biopython asli tidak digunakan karena contoh ini harus bebas dependensi.
SeqDemo dan SeqRecordDemo hanya meniru sebagian konsep, bukan API lengkap Bio.
Semua data dan pertukaran teks FASTA diproses di memori, tanpa akses berkas.
"""

from dataclasses import dataclass
from textwrap import wrap


# Kode genetik standar (tabel 1), dengan urutan basa T, C, A, G.
BASA = "TCAG"
KODON = [a + b + c for a in BASA for b in BASA for c in BASA]
ASAM_AMINO = (
    "FFLLSSSSYY**CC*W"
    "LLLLPPPPHHQQRRRR"
    "IIIMTTTTNNKKSSRR"
    "VVVVAAAADDEEGGGG"
)
TABEL_KODON = dict(zip(KODON, ASAM_AMINO, strict=True))
TABEL_KOMPLEMEN = str.maketrans("ACGT", "TGCA")


@dataclass(frozen=True)
class SeqDemo:
    """Representasi DNA sederhana: hanya menerima basa A, C, G, dan T."""

    dna: str

    def __post_init__(self) -> None:
        # Huruf kecil dinormalisasi; simbol ambigu dan spasi sengaja ditolak.
        dna = self.dna.upper()
        if not dna:
            raise ValueError("Sekuens DNA tidak boleh kosong.")
        simbol_salah = set(dna) - set("ACGT")
        if simbol_salah:
            raise ValueError(
                f"Simbol DNA tidak didukung: {', '.join(sorted(simbol_salah))}"
            )
        object.__setattr__(self, "dna", dna)

    def __str__(self) -> str:
        return self.dna

    def __len__(self) -> int:
        return len(self.dna)

    def gc_percent(self) -> float:
        """Penyebutnya seluruh basa; DNA ambigu tidak diterima."""
        return 100 * (self.dna.count("G") + self.dna.count("C")) / len(self)

    def reverse_complement(self) -> "SeqDemo":
        return SeqDemo(self.dna.translate(TABEL_KOMPLEMEN)[::-1])

    def transcribe(self) -> str:
        """Menghasilkan RNA yang bersesuaian dengan untai pengode."""
        return self.dna.replace("T", "U")

    def translate(self) -> str:
        """Translasi dari indeks 0; tanda '*' tetap ditampilkan untuk stop."""
        if len(self) % 3:
            raise ValueError(
                "Panjang DNA bukan kelipatan tiga; kodon parsial ditolak."
            )
        return "".join(
            TABEL_KODON[self.dna[i:i + 3]]
            for i in range(0, len(self), 3)
        )


@dataclass(frozen=True)
class SeqRecordDemo:
    """Menggabungkan sekuens dengan ID dan deskripsi sederhana."""

    seq: SeqDemo
    id: str
    description: str = ""

    def __post_init__(self) -> None:
        if not self.id or any(c.isspace() for c in self.id):
            raise ValueError("ID harus tidak kosong dan tanpa spasi.")
        if ">" in self.id or any(c in self.description for c in "\r\n"):
            raise ValueError("Metadata tidak valid untuk FASTA sederhana.")


def parse_fasta(teks: str) -> list[SeqRecordDemo]:
    """Membaca subset FASTA DNA dari string, bukan dari berkas.

    Mendukung beberapa rekaman dan baris sekuens terbungkus.
    ID adalah kata pertama pada header; sisa header menjadi deskripsi.
    """
    hasil: list[SeqRecordDemo] = []
    header: str | None = None
    potongan: list[str] = []
    id_terpakai: set[str] = set()

    def simpan_rekaman() -> None:
        if header is None:
            return
        bagian = header.split(maxsplit=1)
        identitas = bagian[0]
        deskripsi = bagian[1] if len(bagian) == 2 else ""
        if identitas in id_terpakai:
            raise ValueError(f"ID duplikat ditolak oleh demo: {identitas}")
        hasil.append(
            SeqRecordDemo(SeqDemo("".join(potongan)), identitas, deskripsi)
        )
        id_terpakai.add(identitas)

    for nomor, baris in enumerate(teks.splitlines(), start=1):
        baris = baris.strip()
        if not baris:
            continue
        if baris.startswith(">"):
            simpan_rekaman()
            header = baris[1:].strip()
            if not header:
                raise ValueError(f"Header kosong pada baris {nomor}.")
            potongan = []
        else:
            if header is None:
                raise ValueError(f"Sekuens tanpa header pada baris {nomor}.")
            potongan.append(baris)

    simpan_rekaman()
    if not hasil:
        raise ValueError("Tidak ada rekaman FASTA.")
    return hasil


def write_fasta(rekaman: list[SeqRecordDemo], lebar: int = 12) -> str:
    """Menghasilkan teks FASTA di memori tanpa menulis berkas."""
    if lebar <= 0:
        raise ValueError("Lebar baris harus positif.")

    baris: list[str] = []
    for record in rekaman:
        deskripsi = f" {record.description}" if record.description else ""
        baris.append(f">{record.id}{deskripsi}")
        baris.extend(wrap(str(record.seq), width=lebar))
    return "\n".join(baris) + ("\n" if baris else "")


def tampilkan_analisis(record: SeqRecordDemo) -> None:
    dna = record.seq
    print(f"\nID              : {record.id}")
    print(f"Deskripsi       : {record.description}")
    print(f"DNA (5' -> 3')  : {dna}")
    print(f"Panjang         : {len(dna)} nukleotida")
    print(f"GC              : {dna.gc_percent():.2f}%")
    print(f"dna[0:3]        : {dna.dna[0:3]} (posisi biologis 1–3)")
    print(f"dna[3:6]        : {dna.dna[3:6]} (posisi biologis 4–6)")
    print(f"Komplemen balik : {dna.reverse_complement()} (5' -> 3')")
    print(f"RNA pengode     : {dna.transcribe()}")
    protein = dna.translate()
    print(f"Translasi       : {protein}")
    print(f"Residu non-stop : {len(protein.replace('*', ''))}")


def main() -> None:
    print("=== Pengenalan Biopython | Bioinformatics ===")
    print("Python: bahasa pemrograman umum.")
    print("Biopython: kumpulan modul biologi; nama paket impornya adalah Bio.")
    print("Biopython bukan aplikasi satu tombol: komponennya dirangkai dalam skrip.")
    print("Demo ini memakai standard library saja, bukan Biopython asli.")
    print("Pemetaan konsep: SeqDemo ~ Seq; SeqRecordDemo ~ SeqRecord.")
    print("parse_fasta/write_fasta mencontohkan peran SeqIO secara terbatas.")
    print("Sumber data: dua sekuens sintetis yang ditulis langsung dalam kode.")

    fasta_contoh = (
        ">contoh_1 DNA sintetis untuk latihan\n"
        "ATGGCTTTT\n"
        "GAATGGCCCTAA\n"
        ">contoh_2 DNA sintetis pembanding\n"
        "ATGAAACCCGGGTGA\n"
    )

    rekaman = parse_fasta(fasta_contoh)
    print(f"\nJumlah rekaman yang dibaca dari teks FASTA: {len(rekaman)}")
    for record in rekaman:
        tampilkan_analisis(record)

    print("\n=== Menulis kembali sebagai teks FASTA ===")
    teks_hasil = write_fasta(rekaman)
    print(teks_hasil, end="")
    cocok = parse_fasta(teks_hasil) == rekaman
    print(f"Uji baca -> tulis -> baca mempertahankan data: {cocok}")
    if not cocok:
        raise AssertionError("Uji pertukaran FASTA gagal.")

    print("\n=== Validasi dan asumsi biologis ===")
    for label, dna in (
        ("Simbol ambigu", "ATGNNNTAA"),
        ("Kodon parsial", "ATGA"),
    ):
        try:
            SeqDemo(dna).translate()
        except ValueError as error:
            print(f"{label} ({dna}): ditolak — {error}")

    print("\nCatatan interpretasi:")
    print("- Translasi memakai kode genetik standar dan kerangka baca indeks 0.")
    print("- '*' berarti kodon stop, bukan residu asam amino.")
    print("- Translasi ini tidak memvalidasi CDS, mencari ORF, atau memodelkan splicing.")
    print("- Mengganti T dengan U bukan simulasi lengkap proses transkripsi.")
    print("- GC saja tidak membuktikan fungsi gen atau hubungan evolusi.")
    print("- Demo hanya mendukung DNA A/C/G/T dan subset FASTA sederhana.")
    print("- Biopython asli mendukung lebih banyak format dan anotasi.")
    print("- Untuk reproduksibilitas, catat versi perangkat lunak dan asal data.")


if __name__ == "__main__":
    main()
