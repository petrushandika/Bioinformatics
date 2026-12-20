"""main.py: demonstrasi database biologis secara luring dengan data sintetis."""

from dataclasses import dataclass
from textwrap import wrap


@dataclass(frozen=True)
class Transkrip:
    identifier: str
    protein_id: str
    cds: str  # Hanya daerah pengode; bukan keseluruhan transkrip.


@dataclass(frozen=True)
class Protein:
    identifier: str
    sekuens: str
    reviewed: bool
    fungsi: str
    bukti: str


@dataclass(frozen=True)
class Struktur:
    identifier: str
    protein_id: str
    rantai: str
    awal: int
    akhir: int
    metode: str
    resolusi_angstrom: float


# Semua data dan identifier berikut rekaan, bukan rekaman database nyata.
# Awalan DEMO mencegah identifier contoh disalahartikan sebagai accession asli.
GEN = {
    "simbol": "GEN_DEMO",
    "organisme": "Organisme simulasi",
    "ncbi_gene": "DEMO_NCBI_GENE_001",
    "ensembl_gene": "DEMO_ENSG_001.1",
}

TRANSKRIP = (
    Transkrip("DEMO_ENST_001.1", "DEMO_UNIPROT_A", "ATGGCTAAAGGTTTTTAA"),
    Transkrip("DEMO_ENST_002.1", "DEMO_UNIPROT_B", "ATGGCTGGTTTTTAA"),
)

PROTEIN = {
    "DEMO_UNIPROT_A": Protein(
        "DEMO_UNIPROT_A",
        "MAKGF",
        True,
        "Pengikatan ligan hipotetis",
        "Kurasi manual atas uji pengikatan simulasi",
    ),
    "DEMO_UNIPROT_B": Protein(
        "DEMO_UNIPROT_B",
        "MAGF",
        False,
        "Pengikatan ligan yang diprediksi",
        "Inferensi komputasional simulasi; belum diuji langsung",
    ),
}

STRUKTUR = (
    Struktur(
        "DEMO_PDB_001", "DEMO_UNIPROT_A", "A", 2, 5,
        "Difraksi sinar-X (simulasi)", 2.0,
    ),
)

# Tabel sengaja terbatas pada kodon yang dipakai oleh contoh.
KODON_DEMO = {
    "ATG": "M",
    "GCT": "A",
    "AAA": "K",
    "GGT": "G",
    "TTT": "F",
    "TAA": "*",
}


def judul(teks: str) -> None:
    print(f"\n{'=' * 68}\n{teks}\n{'=' * 68}")


def terjemahkan_cds(cds: str) -> str:
    """Validasi dan terjemahkan CDS contoh dengan stop terminal wajib."""
    cds = cds.upper()
    if set(cds) - set("ACGT"):
        raise ValueError("CDS mengandung karakter selain A, C, G, T.")
    if not cds or len(cds) % 3:
        raise ValueError("Panjang CDS harus positif dan kelipatan tiga.")

    asam_amino = []
    for posisi in range(0, len(cds), 3):
        kodon = cds[posisi:posisi + 3]
        if kodon not in KODON_DEMO:
            raise ValueError(f"Kodon {kodon} tidak tersedia pada tabel demo.")
        asam_amino.append(KODON_DEMO[kodon])

    if asam_amino[0] != "M":
        raise ValueError("CDS contoh harus dimulai dengan ATG.")
    if asam_amino[-1] != "*" or "*" in asam_amino[:-1]:
        raise ValueError("CDS contoh harus memiliki satu stop, di ujung.")
    return "".join(asam_amino[:-1])


def buat_fasta(identifier: str, sekuens: str, deskripsi: str) -> str:
    """FASTA menyimpan identifier dan sekuens, bukan anotasi lengkap."""
    return f">{identifier} {deskripsi}\n" + "\n".join(wrap(sekuens, 60))


def tampilkan_peta_database() -> None:
    judul("1. Memilih sumber data sesuai pertanyaan")
    sumber = (
        ("NCBI Gene", "Identitas gen, lokasi genom, dan tautan antarreka­man."),
        ("NCBI GenBank", "Arsip sekuens nukleotida yang diserahkan peneliti."),
        ("NCBI RefSeq", "Sekuens referensi genom, transkrip, dan protein."),
        ("NCBI SRA / GEO", "Pembacaan sekuensing / data genomik fungsional."),
        ("NCBI ClinVar", "Laporan interpretasi variasi, bukti, dan penilaiannya."),
        ("UniProtKB", "Sekuens protein, fungsi, fitur, dan bukti anotasi."),
        ("Ensembl", "Genom, model gen/transkrip, variasi, dan perbandingan."),
        ("PDB", "Struktur makromolekul serta metadata eksperimennya."),
    )
    for nama, cakupan in sumber:
        print(f"- {nama}: {cakupan}")
    print("\nNCBI adalah ekosistem layanan, bukan satu database tunggal.")
    print("BLAST adalah alat pencarian kemiripan; database target tetap dipilih.")
    print("GenBank dan RefSeq berbeda tujuan dan tidak selalu identik.")


def telusuri_relasi() -> None:
    judul("2. Menelusuri gen -> transkrip -> protein -> struktur")
    print(f"Gen: {GEN['simbol']} | Organisme: {GEN['organisme']}")
    print(f"NCBI Gene: {GEN['ncbi_gene']}")
    print(f"Ensembl gene: {GEN['ensembl_gene']}")
    print("Satu gen contoh memiliki dua transkrip dan dua isoform protein.")

    for transkrip in TRANSKRIP:
        protein = PROTEIN[transkrip.protein_id]
        hasil = terjemahkan_cds(transkrip.cds)
        if hasil != protein.sekuens:
            raise ValueError(f"Translasi tidak cocok: {transkrip.identifier}")

        print(f"\n  Transkrip: {transkrip.identifier}")
        print(f"  CDS: {transkrip.cds} ({len(transkrip.cds)} nt, termasuk stop)")
        print(f"  Protein: {protein.identifier} -> {hasil} ({len(hasil)} aa)")
        print("  Pemeriksaan lokal: translasi cocok dengan sekuens protein.")

        terkait = [s for s in STRUKTUR if s.protein_id == protein.identifier]
        if not terkait:
            print("  Struktur: tidak ada tautan pada dataset contoh.")
            print("  Ini tidak membuktikan bahwa struktur tidak ada di dunia nyata.")
        for struktur in terkait:
            # Koordinat demo: penomoran protein 1-based, kedua batas inklusif.
            if not 1 <= struktur.awal <= struktur.akhir <= len(hasil):
                raise ValueError("Rentang struktur berada di luar protein.")
            fragmen = hasil[struktur.awal - 1:struktur.akhir]
            cakupan = 100 * len(fragmen) / len(hasil)
            print(f"  Struktur: {struktur.identifier}, rantai {struktur.rantai}")
            print(
                f"  Residu {struktur.awal}-{struktur.akhir}: {fragmen}; "
                f"cakupan protein {cakupan:.1f}%"
            )
            print(
                f"  Metode: {struktur.metode}; "
                f"resolusi {struktur.resolusi_angstrom:.1f} Å"
            )

    print("\nPemetaan ini diberikan eksplisit, bukan ditebak dari nama identifier.")
    print("Pada data nyata, periksa isoform, versi, spesies, dan pemetaan residu.")
    print("Penomoran PDB dapat memiliki celah atau kode insersi.")
    print("Kecocokan translasi menguji konsistensi, bukan kebenaran fungsi.")


def evaluasi_anotasi() -> None:
    judul("3. Membaca kualitas anotasi dan bukti")
    for protein in PROTEIN.values():
        kategori = (
            "Swiss-Prot: reviewed"
            if protein.reviewed
            else "TrEMBL: unreviewed"
        )
        print(f"\n{protein.identifier} | {kategori}")
        print(f"  Fungsi: {protein.fungsi}")
        print(f"  Bukti: {protein.bukti}")

    print("\nReviewed berarti telah dikurasi manual, bukan jaminan tanpa kesalahan.")
    print("Unreviewed tidak otomatis salah; bukti setiap anotasi tetap diperiksa.")
    print("Struktur parsial tidak membuktikan fungsi seluruh protein.")
    print("Resolusi saja juga tidak cukup untuk menilai kualitas struktur.")


def pilih_format() -> None:
    judul("4. Memilih format data")
    pilihan = (
        ("Membandingkan sekuens protein", "UniProt / RefSeq", "FASTA"),
        ("Menelaah fitur dan anotasi nukleotida", "GenBank / RefSeq", "GenBank"),
        ("Menganalisis model gen pada genom", "Ensembl", "GFF3/GTF + FASTA"),
        ("Menganalisis posisi atom", "PDB", "PDBx/mmCIF"),
        ("Mengolah variasi genom", "Ensembl atau sumber terkait", "VCF"),
        ("Membaca bukti fungsi protein", "UniProtKB", "TSV / JSON / XML"),
    )
    for pertanyaan, sumber, format_data in pilihan:
        print(f"- {pertanyaan}\n  Sumber: {sumber}; format: {format_data}")

    print("\nContoh FASTA, dicetak saja tanpa membuat berkas:")
    protein = PROTEIN["DEMO_UNIPROT_A"]
    print(buat_fasta(protein.identifier, protein.sekuens, "protein sintetis"))
    print("FASTA tidak memuat koordinat atom atau bukti fungsi yang lengkap.")
    print("Analisis genom juga harus mencocokkan assembly dan sistem koordinat.")


def tampilkan_provenans() -> None:
    judul("5. Catatan reproduksibilitas")
    manifest = {
        "dataset": "Demo luring database biologis",
        "versi_dataset": "1.0",
        "asal": "Literal Python sintetis; bukan unduhan database",
        "tanggal_pengambilan": "Tidak berlaku: tidak ada akses jaringan",
        "assembly": "Tidak tersedia: contoh tidak memodelkan genom",
        "koordinat_struktur": "Posisi protein 1-based, batas inklusif",
        "validasi": "Translasi CDS dan batas fragmen struktur diperiksa",
    }
    for kunci, nilai in manifest.items():
        print(f"- {kunci}: {nilai}")

    print("\nUntuk penelitian nyata, catat pula:")
    print("- Accession beserta versi jika tersedia dan rilis database.")
    print("- Tanggal akses, kueri/filter, organisme, assembly, serta format.")
    print("- Bukti anotasi, publikasi, pemetaan isoform, dan langkah analisis.")
    print("- Simpan hasil pengambilan sesuai kebijakan sumber data.")
    print("\nKesimpulan: identifier menghubungkan rekaman; bukti dan versi")
    print("menentukan sejauh mana hubungan itu dapat diinterpretasikan.")


def main() -> None:
    print("DATABASE BIOLOGIS: NCBI, UniProt, Ensembl, PDB")
    print("DEMO EDUKATIF: seluruh sekuens, identifier, dan bukti adalah rekaan.")
    print("Tanpa input pengguna, akses berkas, atau jaringan.")
    tampilkan_peta_database()
    telusuri_relasi()
    evaluasi_anotasi()
    pilih_format()
    tampilkan_provenans()


if __name__ == "__main__":
    main()
