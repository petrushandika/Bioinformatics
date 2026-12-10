"""Analisis sekuens DNA edukatif tanpa pustaka eksternal (Python 3.12)."""

from collections import Counter


# Kode IUPAC DNA: simbol ambigu tetap dipertahankan, bukan dihapus.
BASA_PASTI = frozenset("ACGT")
SIMBOL_DNA = frozenset("ACGTRYSWKMBDHVN")
KOMPLEMEN = str.maketrans("ACGTRYSWKMBDHVN", "TGCAYRSWMKVHDBN")

# Urutan kodon standar: basa pertama, kedua, dan ketiga mengikuti T, C, A, G.
URUTAN_BASA = "TCAG"
ASAM_AMINO = (
    "FFLLSSSSYY**CC*W"
    "LLLLPPPPHHQQRRRR"
    "IIIMTTTTNNKKSSRR"
    "VVVVAAAADDEEGGGG"
)
KODON = [
    a + b + c
    for a in URUTAN_BASA
    for b in URUTAN_BASA
    for c in URUTAN_BASA
]
KODE_GENETIK = dict(zip(KODON, ASAM_AMINO, strict=True))


def validasi_dna(sekuens: str) -> str:
    """Normalisasi kapital; tolak karakter non-IUPAC tanpa menghapus posisi."""
    dna = sekuens.upper()
    kesalahan = [
        f"{simbol!r} di posisi {posisi}"
        for posisi, simbol in enumerate(dna, start=1)
        if simbol not in SIMBOL_DNA
    ]
    if kesalahan:
        raise ValueError("Simbol DNA tidak valid: " + ", ".join(kesalahan))
    return dna


def statistik_dna(sekuens: str) -> dict:
    """GC dihitung hanya dari A/C/G/T; simbol ambigu tidak masuk penyebut."""
    dna = validasi_dna(sekuens)
    hitungan = Counter(dna)
    panjang = len(dna)
    pasti = sum(hitungan[basa] for basa in BASA_PASTI)
    ambigu = panjang - pasti

    return {
        "panjang": panjang,
        "komposisi": dict(sorted(hitungan.items())),
        "basa_pasti": pasti,
        "basa_ambigu": ambigu,
        "gc_persen": (
            100 * (hitungan["G"] + hitungan["C"]) / pasti
            if pasti else None
        ),
        "ambigu_persen": 100 * ambigu / panjang if panjang else None,
    }


def reverse_complement(sekuens: str) -> str:
    """Hasil ditulis 5'→3', yaitu orientasi berlawanan dari masukan."""
    return validasi_dna(sekuens).translate(KOMPLEMEN)[::-1]


def transkripsi(sekuens: str) -> str:
    """Anggap masukan sebagai untai pengode 5'→3', bukan untai cetakan."""
    return validasi_dna(sekuens).replace("T", "U")


def cari_motif(sekuens: str, motif: str) -> list[int]:
    """Pencocokan literal, termasuk hit bertumpang tindih; posisi berbasis 1."""
    dna = validasi_dna(sekuens)
    pola = validasi_dna(motif)
    if not pola:
        raise ValueError("Motif tidak boleh kosong.")

    return [
        indeks + 1
        for indeks in range(len(dna) - len(pola) + 1)
        if dna.startswith(pola, indeks)
    ]


def translasi(sekuens: str, kerangka: int = 0) -> tuple[str, str]:
    """Terjemahkan kodon lengkap; kembalikan protein dan sisa basa di ujung."""
    if kerangka not in (0, 1, 2):
        raise ValueError("Kerangka baca harus 0, 1, atau 2.")

    dna = validasi_dna(sekuens)
    bagian = dna[kerangka:]
    batas = len(bagian) - len(bagian) % 3

    # Kebijakan konservatif: semua kodon ambigu menjadi X.
    # Stop tetap ditulis sebagai *; translasi tidak dihentikan otomatis.
    protein = "".join(
        KODE_GENETIK.get(bagian[i:i + 3], "X")
        for i in range(0, batas, 3)
    )
    return protein, bagian[batas:]


def format_persen(nilai: float | None) -> str:
    """Bedakan nilai nol dari persentase yang tidak terdefinisi."""
    return "tidak terdefinisi" if nilai is None else f"{nilai:.2f}%"


def laporkan_rekaman(rekaman: dict[str, str]) -> None:
    """Cetak hasil beserta asumsi biologis dan definisi statistiknya."""
    asli = rekaman["sekuens"]
    dna = validasi_dna(asli)
    statistik = statistik_dna(dna)

    print(f"\n=== {rekaman['id']} ===")
    print(f"Konteks          : {rekaman['deskripsi']}")
    print(f"Data asli        : {asli}")
    print(f"DNA 5'→3'        : {dna}")
    print(f"Panjang simbol   : {statistik['panjang']}")
    print(f"Komposisi simbol : {statistik['komposisi']}")
    print(f"Basa pasti       : {statistik['basa_pasti']} (A/C/G/T)")
    print(f"Basa ambigu      : {statistik['basa_ambigu']}")
    print(
        "Proporsi ambigu  : "
        f"{format_persen(statistik['ambigu_persen'])} dari seluruh simbol"
    )
    print(
        "GC               : "
        f"{format_persen(statistik['gc_persen'])}; "
        "100 × (G + C) / (A + C + G + T)"
    )
    print(f"Reverse complement 5'→3': {reverse_complement(dna)}")
    print(f"RNA dari untai pengode : {transkripsi(dna)}")

    for kerangka in range(3):
        protein, sisa = translasi(dna, kerangka)
        print(
            f"Translasi offset {kerangka}: {protein or '(kosong)'}"
            f" | sisa ujung: {sisa or '(tidak ada)'}"
        )

    for motif in ("ATG", "TAA"):
        posisi = cari_motif(dna, motif)
        print(f"Motif literal {motif}: posisi awal {posisi} (berbasis 1)")


def main() -> None:
    print("ANALISIS SEKUENS DENGAN PYTHON — BIOINFORMATICS")
    print("Data sintetis ditulis langsung di kode; tidak ada berkas atau jaringan.")
    print("Huruf kecil dinormalisasi untuk analisis; data asli tetap disimpan.")

    rekaman_contoh = [
        {
            "id": "CDS_sintetis",
            "deskripsi": "DNA untai pengode 5'→3'; contoh CDS kode genetik standar.",
            "sekuens": "atgaaaggcttttaa",
        },
        {
            "id": "Fragmen_ambigu",
            "deskripsi": "Fragmen DNA dengan simbol IUPAC; status CDS tidak diketahui.",
            "sekuens": "ATGGCNTAANRYA",
        },
    ]

    for rekaman in rekaman_contoh:
        laporkan_rekaman(rekaman)

    print("\n=== Pemeriksaan perilaku dan kasus batas ===")
    assert translasi("ATGAAAGGCTTTTAA") == ("MKGF*", "")
    assert reverse_complement("ARYN") == "NRYT"
    assert cari_motif("AAAA", "AAA") == [1, 2]
    assert statistik_dna("")["gc_persen"] is None
    print("Pemeriksaan internal: seluruh assert berhasil.")
    print(f"Motif AAA pada AAAA: {cari_motif('AAAA', 'AAA')} (tumpang tindih).")

    for contoh in ("NNN", ""):
        hasil = statistik_dna(contoh)
        print(
            f"DNA {contoh!r}: GC={format_persen(hasil['gc_persen'])}, "
            f"ambigu={format_persen(hasil['ambigu_persen'])}"
        )

    # U tidak dikonversi diam-diam, dan gap tidak dibuang karena mengubah koordinat.
    try:
        validasi_dna("ATGU-")
    except ValueError as galat:
        print(f"Contoh penolakan data: {galat}")

    print("\n=== Pedoman interpretasi ===")
    print("- Motif dicari hanya pada untai masukan, bukan otomatis pada kedua untai.")
    print("- Pencarian motif bersifat literal; N bukan wildcard.")
    print("- Offset 0/1/2 melewati 0/1/2 basa awal; ini bukan pencarian ORF.")
    print("- Translasi memakai kode genetik standar: *=stop, X=kodon ambigu.")
    print("- Kodon tidak lengkap dilaporkan sebagai sisa, bukan diterjemahkan.")
    print("- Motif ATG atau hasil translasi saja tidak membuktikan adanya gen.")
    print("- GC mengabaikan basa ambigu; ambiguitas tinggi membatasi interpretasi.")
    print("- Tidak ada skor kualitas FASTQ; mutu pembacaan tidak dapat dinilai.")
    print("- Untuk data nyata, catat asal, orientasi, anotasi, dan kode genetik.")


if __name__ == "__main__":
    main()
