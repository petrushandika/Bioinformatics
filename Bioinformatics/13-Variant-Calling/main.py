"""Demo edukatif: variant calling SNV diploid dan anotasi varian.

Seluruh data bersifat sintetis dan dibuat di memori.
Tidak melakukan alignment, membaca berkas, atau mengakses jaringan.
Bukan pipeline klinis dan tidak ditujukan untuk interpretasi pasien.
"""

from dataclasses import dataclass
from itertools import product
from math import exp, log, log10


REFERENSI = "ATGGAATTTCCGGCTTGGCAAGGTAACTAAACCGTA"
KROMOSOM = "demo"
AKHIR_CDS = 30  # CDS pada posisi genom 1–30, strand positif.
MIN_BQ = 20
MIN_MQ = 30
MIN_DP = 8
MIN_GQ = 20

# Kode genetik standar; urutan kodon mengikuti produk kartesius T, C, A, G.
KODON = ("".join(basa) for basa in product("TCAG", repeat=3))
ASAM_AMINO = (
    "FFLLSSSSYY**CC*W"
    "LLLLPPPPHHQQRRRR"
    "IIIMTTTTNNKKSSRR"
    "VVVVAAAADDEEGGGG"
)
KODE_GENETIK = dict(zip(KODON, ASAM_AMINO))

# Frekuensi populasi rekaan untuk pasangan posisi/alel tertentu.
# Tidak adanya entri berarti tidak diketahui, bukan frekuensi nol.
FREKUENSI_POPULASI = {
    (6, "G"): 0.12,
    (8, "C"): 0.003,
    (17, "A"): 0.00001,
    (24, "C"): 0.04,
}


@dataclass(frozen=True)
class Observasi:
    basa: str
    bq: int
    mq: int
    strand: str
    duplikat: bool = False


def buat_observasi(
    basa, jumlah, bq=35, mq=60, satu_strand=False, duplikat=False
):
    """Buat bukti read sintetis yang sudah disejajarkan pada satu lokus."""
    return [
        Observasi(
            basa=basa,
            bq=bq,
            mq=mq,
            strand="+" if satu_strand or i % 2 == 0 else "-",
            duplikat=duplikat,
        )
        for i in range(jumlah)
    ]


def buat_data():
    """Skenario sengaja mencakup varian kuat dan artefak potensial."""
    rancangan = [
        # posisi, ALT, jumlah REF, jumlah ALT, kualitas ALT, strand ALT
        (6, "G", 10, 10, 35, False),   # GAA -> GAG: sinonim
        (8, "C", 0, 20, 35, False),    # TTT -> TCT: missense
        (17, "A", 9, 9, 35, False),    # TGG -> TAG: stop gained
        (24, "C", 18, 2, 35, True),    # ALT sedikit, satu orientasi
        (31, "G", 2, 2, 35, False),    # Kedalaman rendah, di luar CDS
        (34, "A", 10, 8, 12, False),   # ALT berkualitas basa rendah
    ]
    data = {}
    for posisi, alt, n_ref, n_alt, bq_alt, satu_strand in rancangan:
        ref = REFERENSI[posisi - 1]
        data[posisi] = (
            buat_observasi(ref, n_ref)
            + buat_observasi(alt, n_alt, bq=bq_alt, satu_strand=satu_strand)
        )

    # Contoh bukti yang tidak dipakai setelah QC.
    data[6] += buat_observasi("G", 2, duplikat=True)
    data[8] += buat_observasi("A", 2, mq=10)
    return data


def lolos_qc(observasi):
    """Kebijakan duplikat ini hanya asumsi untuk contoh non-UMI."""
    return (
        observasi.bq >= MIN_BQ
        and observasi.mq >= MIN_MQ
        and not observasi.duplikat
        and observasi.basa in "ACGT"
    )


def logsumexp(nilai):
    """Penjumlahan probabilitas secara stabil di ruang log."""
    terbesar = max(nilai)
    return terbesar + log(sum(exp(x - terbesar) for x in nilai))


def phred_dari_log_probabilitas(log_p):
    """Batasi nilai tampilan, bukan probabilitas dalam model."""
    return min(999.0, max(0.0, -10.0 * log_p / log(10)))


def panggil_genotipe(reads, ref, alt):
    """Model diploid bialelik dengan kesalahan basa independen.

    Untuk alel yang benar, P(basa cocok) = 1-e; setiap basa salah = e/3.
    Genotipe heterozigot merupakan campuran dua alel dengan bobot sama.
    Prior ketiga genotipe dibuat seragam untuk demonstrasi.
    """
    genotipe = [
        ("0/0", (ref, ref)),
        ("0/1", (ref, alt)),
        ("1/1", (alt, alt)),
    ]
    log_bobot = []
    for _, alel in genotipe:
        nilai = log(1 / 3)
        for read in reads:
            error = 10 ** (-read.bq / 10)
            peluang = sum(
                1 - error if read.basa == a else error / 3 for a in alel
            ) / 2
            nilai += log(peluang)
        log_bobot.append(nilai)

    normalisasi = logsumexp(log_bobot)
    log_posterior = [x - normalisasi for x in log_bobot]
    terbaik = max(range(3), key=lambda i: log_posterior[i])

    # GQ menilai ketidakpastian genotipe terbaik.
    log_salah = logsumexp(
        [p for i, p in enumerate(log_posterior) if i != terbaik]
    )
    gq = phred_dari_log_probabilitas(log_salah)

    # QUAL di sini = -10 log10 P(0/0 | data), bersyarat pada ALT/model ini.
    qual = phred_dari_log_probabilitas(log_posterior[0])
    return (
        genotipe[terbaik][0],
        gq,
        qual,
        [exp(p) for p in log_posterior],
    )


def anotasi(posisi, alt):
    """Anotasi satu SNV pada satu transkrip rekaan, tanpa konteks splicing."""
    if posisi > AKHIR_CDS:
        return "outside_CDS", "di luar CDS; bukan bukti tanpa fungsi"

    indeks = posisi - 1
    awal_kodon = (indeks // 3) * 3
    kodon_ref = REFERENSI[awal_kodon:awal_kodon + 3]
    mutan = list(kodon_ref)
    mutan[indeks % 3] = alt
    kodon_alt = "".join(mutan)
    aa_ref = KODE_GENETIK[kodon_ref]
    aa_alt = KODE_GENETIK[kodon_alt]

    if aa_ref == aa_alt:
        efek = "synonymous"
    elif aa_alt == "*":
        efek = "stop_gained"
    elif aa_ref == "*":
        efek = "stop_lost"
    elif awal_kodon == 0 and aa_ref == "M":
        efek = "start_lost"
    else:
        efek = "missense"

    nomor_aa = indeks // 3 + 1
    detail = (
        f"TX_DEMO(+), kodon {nomor_aa}: {kodon_ref}>{kodon_alt}, "
        f"asam amino {aa_ref}{nomor_aa}{aa_alt}"
    )
    return efek, detail


def filter_varian(reads, alt, gt, gq):
    """Heuristik QC ilustratif, bukan ambang universal."""
    alasan = []
    alt_reads = [r for r in reads if r.basa == alt]
    fraksi_alt = len(alt_reads) / len(reads)

    if len(reads) < MIN_DP:
        alasan.append("LowDP")
    if gq < MIN_GQ:
        alasan.append("LowGQ")
    if gt == "0/0":
        alasan.append("HomRef")
    if fraksi_alt < 0.20:
        alasan.append("LowAltFraction")
    if gt == "0/1" and not 0.25 <= fraksi_alt <= 0.75:
        alasan.append("AlleleImbalance")
    if len(alt_reads) >= 2 and len({r.strand for r in alt_reads}) == 1:
        alasan.append("AltOneStrand")
    return alasan


def main():
    print("=== VARIANT CALLING & ANOTASI VARIAN: DATA SINTETIS ===")
    print(f"Referensi {KROMOSOM}: {REFERENSI}")
    print("Koordinat 1-based; TX_DEMO memiliki CDS 1–30 pada strand positif.")
    print("Referensi adalah pembanding, bukan definisi alel sehat/normal.")
    print(
        f"QC read: BQ >= {MIN_BQ}, MQ >= {MIN_MQ}, duplikat ditolak."
    )
    print("Setiap observasi yang dipakai diasumsikan independen.\n")

    hasil = []
    for posisi, mentah in buat_data().items():
        ref = REFERENSI[posisi - 1]
        bersih = [r for r in mentah if lolos_qc(r)]
        hitungan = {
            basa: sum(r.basa == basa for r in bersih) for basa in "ACGT"
        }
        kandidat = [
            basa for basa in "ACGT" if basa != ref and hitungan[basa] > 0
        ]
        print(
            f"Lokus {posisi:2d}: read awal={len(mentah):2d}, "
            f"dipakai={len(bersih):2d}, dibuang={len(mentah) - len(bersih):2d}; "
            + ", ".join(f"{b}:{hitungan[b]}" for b in "ACGT")
        )
        if not kandidat:
            print("  Tidak ada kandidat ALT setelah QC; tidak diterbitkan.")
            continue
        if len(kandidat) > 1:
            print("  Multialelik: dilewati karena model demo hanya bialelik.")
            continue

        alt = kandidat[0]
        gt, gq, qual, posterior = panggil_genotipe(bersih, ref, alt)
        alasan = filter_varian(bersih, alt, gt, gq)
        efek, detail = anotasi(posisi, alt)
        pop_af = FREKUENSI_POPULASI.get((posisi, alt))
        hasil.append({
            "pos": posisi, "ref": ref, "alt": alt, "gt": gt,
            "gq": gq, "qual": qual, "dp": len(bersih),
            "ad": (hitungan[ref], hitungan[alt]),
            "filter": ";".join(alasan) if alasan else "PASS",
            "efek": efek, "pop_af": pop_af,
        })
        print(
            "  Posterior [0/0, 0/1, 1/1] = "
            + ", ".join(f"{p:.4f}" for p in posterior)
        )
        print(f"  Anotasi: {efek}; {detail}")

    print("\n=== TABEL BERGAYA VCF (BUKAN BERKAS VCF LENGKAP) ===")
    print("GT: 0=REF, 1=ALT; '/' berarti fase haplotipe tidak diketahui.")
    print("DP: kedalaman setelah QC; AD: jumlah REF,ALT; GQ/QUAL: skala Phred.")
    print("POPAF: frekuensi populasi rekaan; '.' berarti tidak diketahui.")
    print("ANN: konsekuensi pada transkrip demo; PASS: lolos heuristik QC.")
    print("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\tSAMPEL")
    for v in hasil:
        pop = "." if v["pop_af"] is None else f'{v["pop_af"]:.5g}'
        info = f'ANN={v["efek"]};POPAF={pop}'
        sampel = (
            f'{v["gt"]}:{v["dp"]}:{v["ad"][0]},{v["ad"][1]}:{v["gq"]:.1f}'
        )
        print(
            f'{KROMOSOM}\t{v["pos"]}\t.\t{v["ref"]}\t{v["alt"]}\t'
            f'{v["qual"]:.1f}\t{v["filter"]}\t{info}\tGT:DP:AD:GQ\t{sampel}'
        )

    lolos = sum(v["filter"] == "PASS" for v in hasil)
    print(f"\nRingkasan: {len(hasil)} kandidat SNV; {lolos} lolos QC.")
    print("\n=== BATASAN DAN INTERPRETASI ===")
    print("1. Bukti read -> posterior genotipe -> anotasi -> interpretasi berbeda.")
    print("2. QUAL/GQ bergantung model dan prior; tinggi bukan berarti patogen.")
    print("3. Anotasi stop_gained atau varian langka tidak membuktikan penyakit.")
    print("4. Frekuensi populasi tidak sama dengan fraksi ALT dalam sampel.")
    print("5. Strand imbalance hanya sinyal QC, bukan bukti pasti artefak.")
    print("6. Tidak ada alignment, local assembly, indel, SV, atau model somatik.")
    print("7. Efek transkrip lain, splicing, paralog, dan kontaminasi belum dinilai.")
    print("8. UMI memerlukan penanganan molekul; koordinat saja tidak cukup.")
    print("9. Germline/somatik memerlukan desain sampling dan model yang sesuai.")
    print("10. Validasi lanjutan perlu konteks fenotipe, bukti biologis, dan mutu data.")


if __name__ == "__main__":
    main()
