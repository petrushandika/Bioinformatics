"""Pairwise Sequence Alignment: global, lokal, dan semi-global.

Hanya menggunakan standard library Python 3.12.
Skor gap bersifat linear: setiap simbol '-' dikenai biaya yang sama.
"""

from dataclasses import dataclass


@dataclass
class Alignment:
    mode: str
    skor: int
    atas: str
    bawah: str
    rentang_a: tuple[int, int]
    rentang_b: tuple[int, int]
    matriks: list[list[int]]


def align(
    a: str,
    b: str,
    mode: str = "global",
    match: int = 2,
    mismatch: int = -1,
    gap: int = 2,
) -> Alignment:
    """Hitung satu alignment optimal menggunakan pemrograman dinamis.

    Pada mode semi-global, seluruh B harus disejajarkan dengan sebagian A.
    Awalan dan akhiran A bebas penalti dan tidak ditampilkan dalam alignment.
    Koordinat hasil menggunakan indeks Python: awal inklusif, akhir eksklusif.
    """
    if mode not in {"global", "lokal", "semi-global"}:
        raise ValueError("Mode harus global, lokal, atau semi-global.")
    if not a or not b:
        raise ValueError("Kedua sekuens harus tidak kosong.")
    if "-" in a or "-" in b:
        raise ValueError("Sekuen masukan tidak boleh mengandung simbol gap '-'.")
    if gap <= 0:
        raise ValueError("Biaya gap harus positif.")

    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    arah = [[""] * (n + 1) for _ in range(m + 1)]

    # Global: semua gap terminal dikenai penalti.
    # Semi-global: awalan A bebas, tetapi awalan B tetap dikenai penalti.
    if mode == "global":
        for i in range(1, m + 1):
            dp[i][0] = -gap * i
            arah[i][0] = "atas"

    if mode != "lokal":
        for j in range(1, n + 1):
            dp[0][j] = -gap * j
            arah[0][j] = "kiri"

    # dp[i][j] menyimpan skor terbaik untuk prefiks A[:i] dan B[:j].
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            substitusi = match if a[i - 1] == b[j - 1] else mismatch
            kandidat = [
                (dp[i - 1][j - 1] + substitusi, "diagonal"),
                (dp[i - 1][j] - gap, "atas"),
                (dp[i][j - 1] - gap, "kiri"),
            ]
            # Jika seri, pilih diagonal, lalu atas, lalu kiri.
            nilai, langkah = max(kandidat, key=lambda pasangan: pasangan[0])
            if mode == "lokal" and nilai <= 0:
                dp[i][j] = 0
                arah[i][j] = ""
            else:
                dp[i][j] = nilai
                arah[i][j] = langkah

    if mode == "global":
        i, j = m, n
    elif mode == "lokal":
        # Smith–Waterman: mulai dari sel terbaik di seluruh matriks.
        i, j = max(
            ((r, c) for r in range(m + 1) for c in range(n + 1)),
            key=lambda posisi: dp[posisi[0]][posisi[1]],
        )
    else:
        # Seluruh B telah dipakai; sisa akhiran A bebas penalti.
        i = max(range(m + 1), key=lambda r: dp[r][n])
        j = n

    skor = dp[i][j]
    akhir_a, akhir_b = i, j
    hasil_a, hasil_b = [], []

    # Traceback merekonstruksi pasangan kolom dari akhir menuju awal.
    while i > 0 or j > 0:
        if mode == "lokal" and dp[i][j] == 0:
            break
        if mode == "semi-global" and j == 0:
            break

        langkah = arah[i][j]
        if langkah == "diagonal":
            hasil_a.append(a[i - 1])
            hasil_b.append(b[j - 1])
            i -= 1
            j -= 1
        elif langkah == "atas":
            hasil_a.append(a[i - 1])
            hasil_b.append("-")
            i -= 1
        elif langkah == "kiri":
            hasil_a.append("-")
            hasil_b.append(b[j - 1])
            j -= 1
        else:
            raise RuntimeError("Arah traceback tidak valid.")

    return Alignment(
        mode=mode,
        skor=skor,
        atas="".join(reversed(hasil_a)),
        bawah="".join(reversed(hasil_b)),
        rentang_a=(i, akhir_a),
        rentang_b=(j, akhir_b),
        matriks=dp,
    )


def tampilkan(
    hasil: Alignment,
    match: int = 2,
    mismatch: int = -1,
    gap: int = 2,
) -> None:
    """Cetak alignment, statistik, serta pemeriksaan ulang skornya."""
    cocok = berbeda = jumlah_gap = 0
    penanda = []

    for x, y in zip(hasil.atas, hasil.bawah):
        assert not (x == y == "-"), "Kolom dua gap tidak diperlukan."
        if x == "-" or y == "-":
            jumlah_gap += 1
            penanda.append(" ")
        elif x == y:
            cocok += 1
            penanda.append("|")
        else:
            berbeda += 1
            penanda.append(".")

    panjang = len(hasil.atas)
    identitas = 100 * cocok / panjang if panjang else 0.0
    skor_ulang = cocok * match + berbeda * mismatch - jumlah_gap * gap
    assert skor_ulang == hasil.skor, "Skor traceback tidak konsisten."

    print(f"\nMode: {hasil.mode}")
    print(f"Skema: match {match:+d}, mismatch {mismatch:+d}, gap {-gap:+d}/posisi")
    print(f"Rentang A: {hasil.rentang_a}; rentang B: {hasil.rentang_b}")
    print(f"A  {hasil.atas or '(kosong)'}")
    print(f"   {''.join(penanda)}")
    print(f"B  {hasil.bawah or '(kosong)'}")
    print(f"Skor optimal: {hasil.skor} (terverifikasi dari kolom alignment)")
    print(f"Match: {cocok}; mismatch: {berbeda}; posisi gap: {jumlah_gap}")
    if panjang:
        print(f"Identitas: {cocok}/{panjang} = {identitas:.1f}%")
    else:
        print("Identitas: tidak terdefinisi karena alignment kosong.")
    print("Penyebut identitas: seluruh kolom yang ditampilkan, termasuk gap.")


def tampilkan_matriks(a: str, b: str, matriks: list[list[int]]) -> None:
    """Tampilkan tabel DP kecil; baris adalah A dan kolom adalah B."""
    print("\nMatriks DP global (∅ = prefiks kosong):")
    print("     " + "".join(f"{simbol:>5}" for simbol in "∅" + b))
    for simbol, baris in zip("∅" + a, matriks):
        print(f"{simbol:>5}" + "".join(f"{nilai:>5}" for nilai in baris))


def main() -> None:
    print("PAIRWISE SEQUENCE ALIGNMENT — DNA")
    print("=" * 58)
    print("Legenda: | = match, . = mismatch, spasi = gap.")
    print("Koordinat berbentuk [awal, akhir), dimulai dari indeks 0.")
    print("Implementasi manual; tidak memerlukan NumPy atau Biopython.")

    a = "TTACGTACGG"
    b = "ACGTTC"
    print(f"\nSekuen A: {a}")
    print(f"Sekuen B: {b}")

    print("\n1. GLOBAL — membandingkan kedua sekuens secara utuh")
    tampilkan(align(a, b, mode="global"))

    print("\n2. LOKAL — mencari pasangan subsekuens berskor tertinggi")
    tampilkan(align(a, b, mode="lokal"))
    print("Bagian di luar rentang lokal tidak ikut dinilai.")

    print("\n3. SEMI-GLOBAL — menempatkan seluruh fragmen B pada A")
    tampilkan(align(a, b, mode="semi-global"))
    print("Awalan/akhiran A bebas penalti dan dihilangkan dari tampilan.")
    print("Gap terminal pada B tetap dikenai penalti.")

    print("\n4. CONTOH PERHITUNGAN DP GLOBAL")
    kecil_a, kecil_b = "ACG", "AG"
    contoh = align(kecil_a, kecil_b)
    print("D[i,j] = maksimum dari:")
    print("  D[i-1,j-1] + skor substitusi,")
    print("  D[i-1,j] - biaya gap,")
    print("  D[i,j-1] - biaya gap.")
    tampilkan_matriks(kecil_a, kecil_b, contoh.matriks)
    tampilkan(contoh)
    print("Global memakai sel kanan bawah; lokal menambahkan pilihan skor 0.")
    print("Waktu dan memori implementasi ini: O(len(A) × len(B)).")

    print("\n5. PENGARUH SKEMA SKOR")
    print("Pasangan sama: A = GACT, B = GAGT; mode tetap global.")
    print("Skema pertama relatif menerima mismatch:")
    tampilkan(align("GACT", "GAGT"))
    print("\nSkema kedua: mismatch lebih mahal daripada dua posisi gap:")
    alternatif = align("GACT", "GAGT", mismatch=-5, gap=1)
    tampilkan(alternatif, mismatch=-5, gap=1)
    print("Alignment optimal dapat berubah karena fungsi skor berubah.")

    print("\n6. INTERPRETASI BIOLOGIS")
    print("- Skor bukan persentase identitas; keduanya mengukur hal berbeda.")
    print("- Identitas lokal tinggi dapat berasal dari wilayah yang sangat pendek.")
    print("- Skor dari skema atau mode berbeda tidak langsung sebanding.")
    print("- Homologi adalah hubungan leluhur, bukan sekadar kemiripan angka.")
    print("- Sekuens pendek ini hanya ilustrasi, bukan bukti hubungan evolusi.")
    print("- Gap saja tidak menentukan apakah terjadi insersi atau delesi.")
    print("- Protein lazimnya memakai matriks substitusi seperti BLOSUM62.")
    print("- Gap affine membedakan biaya membuka dan memperpanjang gap;")
    print("  contoh ini hanya memakai gap linear.")
    print("- Jika beberapa alignment sama optimal, hanya satu yang ditampilkan.")


if __name__ == "__main__":
    main()
