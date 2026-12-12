"""Demonstrasi Multiple Sequence Alignment (MSA), hanya standard library."""

from collections import Counter
from itertools import combinations

MATCH = 2
MISMATCH = -1
GAP = -2


def skor_pasangan(a: str, b: str) -> int:
    """Gunakan penalti gap linear; pasangan gap–gap tidak diberi skor."""
    if a == b == "-":
        return 0
    if "-" in (a, b):
        return GAP
    return MATCH if a == b else MISMATCH


def sejajarkan_profil(
    kiri: list[str], kanan: list[str]
) -> tuple[list[str], list[str]]:
    """Selaraskan dua profil dengan dynamic programming global.

    Profil adalah sekumpulan baris alignment yang panjangnya sama.
    Skor transisi menjumlahkan semua pasangan karakter lintas profil.
    Kolom dalam setiap profil lama dipertahankan, tetapi dapat disisipi
    kolom gap baru. Ini bukan optimasi global atas semua kemungkinan MSA.
    """
    kolom_kiri = list(zip(*kiri))
    kolom_kanan = list(zip(*kanan))
    m, n = len(kolom_kiri), len(kolom_kanan)
    gap_kiri = ("-",) * len(kiri)
    gap_kanan = ("-",) * len(kanan)

    def skor_kolom(a: tuple[str, ...], b: tuple[str, ...]) -> int:
        return sum(skor_pasangan(x, y) for x in a for y in b)

    biaya_kiri = [skor_kolom(c, gap_kanan) for c in kolom_kiri]
    biaya_kanan = [skor_kolom(gap_kiri, c) for c in kolom_kanan]

    dp = [[0] * (n + 1) for _ in range(m + 1)]
    jejak = [[""] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        dp[i][0] = dp[i - 1][0] + biaya_kiri[i - 1]
        jejak[i][0] = "atas"
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j - 1] + biaya_kanan[j - 1]
        jejak[0][j] = "kiri"

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            kandidat = [
                (
                    dp[i - 1][j - 1]
                    + skor_kolom(kolom_kiri[i - 1], kolom_kanan[j - 1]),
                    "diagonal",
                ),
                (dp[i - 1][j] + biaya_kiri[i - 1], "atas"),
                (dp[i][j - 1] + biaya_kanan[j - 1], "kiri"),
            ]
            # Jika seri, pilih diagonal, lalu atas, lalu kiri.
            dp[i][j], jejak[i][j] = max(kandidat, key=lambda item: item[0])

    hasil_kiri: list[tuple[str, ...]] = []
    hasil_kanan: list[tuple[str, ...]] = []
    i, j = m, n

    while i > 0 or j > 0:
        arah = jejak[i][j]
        if arah == "diagonal":
            hasil_kiri.append(kolom_kiri[i - 1])
            hasil_kanan.append(kolom_kanan[j - 1])
            i -= 1
            j -= 1
        elif arah == "atas":
            hasil_kiri.append(kolom_kiri[i - 1])
            hasil_kanan.append(gap_kanan)
            i -= 1
        else:
            hasil_kiri.append(gap_kiri)
            hasil_kanan.append(kolom_kanan[j - 1])
            j -= 1

    baris_kiri = ["".join(c) for c in zip(*reversed(hasil_kiri))]
    baris_kanan = ["".join(c) for c in zip(*reversed(hasil_kanan))]
    return baris_kiri, baris_kanan


def msa_progresif(
    sekuens: dict[str, str],
) -> tuple[dict[str, str], list[str], dict[str, float]]:
    """Pilih pusat menurut jarak pairwise, lalu tambahkan sekuens satu per satu."""
    nama = list(sekuens)
    jarak: dict[tuple[str, str], float] = {}

    for a, b in combinations(nama, 2):
        kiri, kanan = sejajarkan_profil([sekuens[a]], [sekuens[b]])
        identik = sum(x == y for x, y in zip(kiri[0], kanan[0]))
        # Penyebut mencakup semua kolom pairwise, termasuk kolom bergap.
        d = 1.0 - identik / len(kiri[0])
        jarak[a, b] = jarak[b, a] = d

    rerata = {
        a: sum(jarak[a, b] for b in nama if b != a) / (len(nama) - 1)
        for a in nama
    }
    pusat = min(nama, key=lambda a: (rerata[a], a))
    urutan = [pusat] + sorted(
        (a for a in nama if a != pusat),
        key=lambda a: (jarak[pusat, a], a),
    )

    profil = [sekuens[pusat]]
    for a in urutan[1:]:
        profil_lama, tambahan = sejajarkan_profil(profil, [sekuens[a]])
        profil = profil_lama + tambahan

    return dict(zip(urutan, profil)), urutan, rerata


def skor_sum_of_pairs(alignment: dict[str, str]) -> int:
    """Jumlahkan skor semua pasangan baris pada setiap kolom."""
    return sum(
        skor_pasangan(a, b)
        for kolom in zip(*alignment.values())
        for a, b in combinations(kolom, 2)
    )


def jumlah_blok_gap(baris: str) -> int:
    """Hitung rentang gap berurutan, bukan hanya jumlah karakter gap."""
    return sum(
        karakter == "-" and (i == 0 or baris[i - 1] != "-")
        for i, karakter in enumerate(baris)
    )


def tampilkan_analisis(
    asli: dict[str, str], alignment: dict[str, str]
) -> None:
    """Cetak alignment, konservasi kolom, dan ringkasan kualitas sederhana."""
    panjang = len(next(iter(alignment.values())))
    jumlah = len(alignment)
    lebar_nama = max(map(len, alignment))
    kolom = list(zip(*alignment.values()))

    # Pastikan gap tidak menghilangkan atau mengubah residu sekuens awal.
    assert all(len(baris) == panjang for baris in alignment.values())
    assert all(alignment[nama].replace("-", "") == asli[nama] for nama in asli)
    assert all(any(c != "-" for c in k) for k in kolom)

    penanda = "".join("*" if len(set(k)) == 1 and "-" not in k else " " for k in kolom)
    konsensus = []
    for k in kolom:
        hitungan = Counter(c for c in k if c != "-")
        maksimum = max(hitungan.values())
        pemenang = sorted(c for c, banyak in hitungan.items() if banyak == maksimum)
        konsensus.append(pemenang[0] if len(pemenang) == 1 else "N")

    print("\n=== Hasil MSA ===")
    for nama, baris in alignment.items():
        print(f"{nama:<{lebar_nama}}  {baris}")
    print(f"{'':<{lebar_nama}}  {penanda}")
    print(f"{'Konsensus':<{lebar_nama}}  {''.join(konsensus)}")
    print("* = identik pada seluruh sekuens dan tanpa gap.")
    print("Konsensus = basa terbanyak tanpa gap; N = frekuensi tertinggi seri.")

    print("\n=== Pembacaan setiap kolom ===")
    print("Kolom  Isi       Okupansi   Konservasi non-gap")
    for nomor, k in enumerate(kolom, start=1):
        residu = [c for c in k if c != "-"]
        frekuensi = Counter(residu)
        okupansi = len(residu) / jumlah
        konservasi = max(frekuensi.values()) / len(residu)
        print(
            f"{nomor:>5}  {''.join(k):<8}  "
            f"{okupansi:>8.0%}   {konservasi:>18.0%}"
        )

    print("\nOkupansi = proporsi sekuens yang memiliki basa pada kolom.")
    print("Konservasi non-gap = frekuensi basa terbanyak / jumlah basa non-gap.")
    print("Konservasi 100% dengan okupansi rendah bukan konservasi seluruh sekuens.")

    print("\n=== Ringkasan kualitas ===")
    print(f"Dimensi alignment: {jumlah} sekuens × {panjang} kolom")
    print(f"Skor sum-of-pairs: {skor_sum_of_pairs(alignment)}")
    print(f"Kolom identik tanpa gap: {penanda.count('*')}/{panjang}")
    for nama, baris in alignment.items():
        print(
            f"- {nama}: {baris.count('-')} gap dalam "
            f"{jumlah_blok_gap(baris)} blok; "
            f"{len(asli[nama])}/{len(asli[nama])} basa asli terwakili."
        )
    print("Semua basa terwakili karena alignment global; ini bukan cakupan genom.")


def main() -> None:
    # DNA sintetis pendek, bukan data biologis yang telah divalidasi.
    sekuens = {
        "DNA_A": "ATGCTACGTTAC",
        "DNA_B": "ATGCTACGTAC",
        "DNA_C": "ATGCCACGTTAC",
        "DNA_D": "ATGCTAACGTTAC",
        "DNA_E": "ATGCTACGTTGC",
    }
    assert len(sekuens) >= 3
    assert all(s and set(s) <= set("ACGT") for s in sekuens.values())

    print("MULTIPLE SEQUENCE ALIGNMENT — DNA sintetis")
    print("Tujuan: mengusulkan kolom posisi yang bersesuaian pada beberapa sekuens.")
    print(f"Skor: match {MATCH:+}, mismatch {MISMATCH:+}, basa–gap {GAP:+}, gap–gap 0.")
    print("Demo memakai penalti gap linear, bukan affine.")
    print("\nData awal:")
    for nama, s in sekuens.items():
        print(f"- {nama}: {s}")

    alignment, urutan, rerata = msa_progresif(sekuens)
    print("\n=== Strategi progresif sederhana ===")
    print("Jarak panduan = 1 − identitas dari alignment global setiap pasangan.")
    print("Jarak ini heuristik, bukan estimasi jarak evolusioner.")
    for nama in sekuens:
        print(f"- Rerata jarak {nama}: {rerata[nama]:.3f}")
    print("Pusat = rerata jarak terkecil; berikutnya diurutkan menurut jarak ke pusat.")
    print("Urutan penggabungan:", " -> ".join(urutan))
    print("Setiap tambahan diselaraskan ke profil yang sudah terbentuk.")

    tampilkan_analisis(sekuens, alignment)

    print("\n=== Interpretasi dan batasan ===")
    print("- Kolom alignment adalah hipotesis korespondensi, bukan bukti homologi.")
    print("- Konservasi dapat menandai batasan biologis, tetapi tidak membuktikan fungsi.")
    print("- Gap tidak otomatis berarti delesi; arah perubahan memerlukan bukti tambahan.")
    print("- Progresif: cepat, tetapi keputusan awal dan urutan dapat memengaruhi hasil.")
    print("- Iteratif: membagi dan menyelaraskan ulang alignment untuk memperbaiki skor.")
    print("- Berbasis konsistensi: memakai dukungan korespondensi melalui sekuens lain.")
    print("  Dua pendekatan terakhir hanya dijelaskan, tidak diimplementasikan di demo.")
    print("- Skor tertinggi pada satu langkah tidak menjamin MSA optimal secara global.")
    print("- Untuk protein, gunakan model substitusi yang sesuai, misalnya BLOSUM.")
    print("- MSA mendukung studi motif, variasi, dan filogenetika; periksa homologi,")
    print("  kualitas data, cakupan, serta kolom ambigu sebelum analisis lanjutan.")
    print("Implementasi edukatif ini tidak memerlukan Biopython atau pustaka eksternal.")


if __name__ == "__main__":
    main()
