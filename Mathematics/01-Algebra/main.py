"""Aljabar Dasar untuk Bioinformatika — kategori Mathematics.

Contoh mandiri menggunakan standard library Python 3.12.
Semua data bersifat ilustratif, bukan hasil eksperimen nyata.
"""

from collections import Counter
from math import isclose, isfinite, log2


def judul(teks: str) -> None:
    """Mencetak pemisah agar hasil mudah dibaca."""
    print(f"\n{'=' * 64}\n{teks}\n{'=' * 64}")


def kandungan_gc(sekuens: str) -> tuple[Counter, float]:
    """Menghitung GC untuk DNA nonkosong yang hanya berisi A, C, G, T."""
    dna = sekuens.upper()
    if not dna:
        raise ValueError("Sekuens DNA tidak boleh kosong: L harus > 0.")
    if set(dna) - set("ACGT"):
        raise ValueError("Contoh ini hanya menerima basa A, C, G, dan T.")

    jumlah = Counter(dna)
    gc_persen = 100 * (jumlah["G"] + jumlah["C"]) / len(dna)
    return jumlah, gc_persen


def selesaikan_linear(a: float, b: float, c: float) -> float:
    """Menyelesaikan a*x + b = c jika terdapat solusi tunggal."""
    if not all(isfinite(nilai) for nilai in (a, b, c)):
        raise ValueError("Semua koefisien harus berupa bilangan berhingga.")
    if a == 0:
        raise ValueError("Koefisien a = 0: tidak ada solusi tunggal.")
    return (c - b) / a


def selesaikan_sistem(
    a: float, b: float, c: float,
    d: float, e: float, f: float,
) -> tuple[float, float]:
    """Menyelesaikan a*x + b*y = c dan d*x + e*y = f."""
    if not all(isfinite(nilai) for nilai in (a, b, c, d, e, f)):
        raise ValueError("Semua koefisien harus berupa bilangan berhingga.")

    determinan = a * e - b * d
    # Pemeriksaan relatif sederhana; bukan solver numerik skala besar.
    skala = max(abs(a * e), abs(b * d))
    if skala == 0 or abs(determinan) <= 1e-12 * skala:
        raise ValueError("Sistem singular atau hampir singular.")

    x = (c * e - b * f) / determinan
    y = (a * f - c * d) / determinan
    return x, y


def log2_fold_change(kontrol: float, perlakuan: float) -> float:
    """Menghitung log2(perlakuan/kontrol) untuk dua nilai positif."""
    if not all(isfinite(nilai) and nilai > 0 for nilai in (kontrol, perlakuan)):
        raise ValueError("Log2 fold change memerlukan dua nilai positif.")
    return log2(perlakuan / kontrol)


def perkalian_matriks_vektor(
    matriks: list[list[float]], vektor: list[float]
) -> list[float]:
    """Menghitung A*v dengan memeriksa kecocokan dimensi."""
    if not matriks or not vektor:
        raise ValueError("Matriks dan vektor tidak boleh kosong.")
    if any(len(baris) != len(vektor) for baris in matriks):
        raise ValueError("Jumlah kolom matriks harus sama dengan panjang vektor.")
    return [
        sum(a * b for a, b in zip(baris, vektor, strict=True))
        for baris in matriks
    ]


def normalisasi_cpm(matriks: list[list[int]]) -> list[list[float]]:
    """Mengubah hitungan gen × sampel menjadi counts per million (CPM)."""
    if not matriks or not matriks[0]:
        raise ValueError("Matriks hitungan tidak boleh kosong.")

    jumlah_sampel = len(matriks[0])
    if any(len(baris) != jumlah_sampel for baris in matriks):
        raise ValueError("Setiap baris harus memiliki jumlah kolom yang sama.")
    if any(nilai < 0 for baris in matriks for nilai in baris):
        raise ValueError("Hitungan reads tidak boleh negatif.")

    total = [
        sum(baris[j] for baris in matriks)
        for j in range(jumlah_sampel)
    ]
    if any(nilai == 0 for nilai in total):
        raise ValueError("Total reads setiap sampel harus > 0.")

    return [
        [nilai / total[j] * 1_000_000 for j, nilai in enumerate(baris)]
        for baris in matriks
    ]


def main() -> None:
    print("ALJABAR DASAR UNTUK BIOINFORMATIKA")
    print("Kategori: Mathematics | Data contoh sintetis")

    judul("1. Variabel, ekspresi, dan kandungan GC")
    dna = "ATGCGCATATGC"
    jumlah, gc = kandungan_gc(dna)
    print(f"DNA: {dna}")
    print(f"L = {len(dna)} basa; n_G = {jumlah['G']}; n_C = {jumlah['C']}")
    print(f"GC = (n_G + n_C) / L × 100 = {gc:.2f}%")
    print("Interpretasi: persentase posisi yang mengandung G atau C.")
    print("Asumsi: semua posisi diketahui; tidak ada basa ambigu seperti N.")

    judul("2. Urutan operasi dan penyederhanaan")
    x = 4
    awal = 2 * (x + 3) + x
    sederhana = 3 * x + 6
    print(f"2 + 3 × 4 = {2 + 3 * 4}; (2 + 3) × 4 = {(2 + 3) * 4}")
    print(f"Untuk x = {x}: 2(x + 3) + x = {awal}; 3x + 6 = {sederhana}")
    print("Kesamaan umum berasal dari sifat distributif dan suku sejenis.")
    print("Catatan: ab/ac = b/c hanya jika a != 0 dan c != 0.")
    assert awal == sederhana

    judul("3. Persamaan linear dan konsistensi satuan")
    konsentrasi = 25.0  # ng/µL
    massa_target = 150.0  # ng
    # C*V + 0 = m, sehingga V = m/C.
    volume = selesaikan_linear(konsentrasi, 0, massa_target)
    print("Model massa DNA: m = C × V")
    print(f"C = {konsentrasi:.1f} ng/µL; m = {massa_target:.1f} ng")
    print(f"Volume yang dibutuhkan: V = m/C = {volume:.2f} µL")
    print(f"Substitusi: {konsentrasi:.1f} × {volume:.2f} = "
          f"{konsentrasi * volume:.1f} ng")
    print("Satuan: (ng/µL) × µL = ng; massa tidak dapat dijumlahkan dengan volume.")

    judul("4. Sistem persamaan: mencampur dua larutan DNA")
    # x dan y adalah volume larutan berkonsentrasi 20 dan 80 ng/µL.
    # Diasumsikan volume aditif dan tidak ada kehilangan DNA.
    x, y = selesaikan_sistem(1, 1, 10, 20, 80, 500)
    print("Target: 10 µL campuran dengan konsentrasi 50 ng/µL.")
    print("Persamaan volume: x + y = 10 µL")
    print("Persamaan massa: 20x + 80y = 500 ng")
    print(f"Solusi: x = {x:.2f} µL (20 ng/µL), y = {y:.2f} µL (80 ng/µL)")
    print(f"Konsentrasi akhir: {(20 * x + 80 * y) / (x + y):.2f} ng/µL")
    print("Asumsi: volume aditif; solusi volume harus nonnegatif.")
    assert x >= 0 and y >= 0
    assert isclose(x + y, 10)
    assert isclose(20 * x + 80 * y, 500)

    judul("5. Fungsi, pangkat, dan logaritma")
    jumlah_awal = 100
    siklus = 5
    jumlah_akhir = jumlah_awal * 2**siklus
    print("Model amplifikasi ideal: N(k) = N0 × 2^k")
    print(f"N0 = {jumlah_awal} molekul; k = {siklus} siklus → N = {jumlah_akhir}")
    print(f"Pemulihan k: log2(N/N0) = {log2(jumlah_akhir / jumlah_awal):.1f}")
    print("Asumsi ideal: penggandaan sempurna setiap siklus; PCR nyata bisa berbeda.")

    for kontrol, perlakuan in [(50, 100), (50, 25), (50, 50)]:
        perubahan = log2_fold_change(kontrol, perlakuan)
        print(f"Ekspresi {kontrol} → {perlakuan}: "
              f"rasio = {perlakuan / kontrol:.2f}, log2FC = {perubahan:+.2f}")
    print("Log2FC +1 berarti dua kali; -1 berarti setengah; 0 berarti sama.")

    judul("6. Vektor dan matriks: hitungan ekspresi gen")
    gen = ["gen_A", "gen_B", "gen_C"]
    # Baris = gen; kolom = kontrol, perlakuan.
    hitungan = [[100, 400], [300, 200], [600, 400]]
    cpm = normalisasi_cpm(hitungan)

    # A × [1, 1] menjumlahkan hitungan dua sampel untuk setiap gen.
    total_per_gen = perkalian_matriks_vektor(hitungan, [1, 1])
    print("Matriks A berukuran 3 × 2: baris gen, kolom kontrol/perlakuan.")
    print("Vektor [1, 1] menghasilkan total per gen melalui A × v.")
    print(f"{'Gen':<8} {'Reads K/P':<14} {'Total':>7} "
          f"{'CPM K':>12} {'CPM P':>12} {'log2FC':>9}")

    for nama, reads, total, nilai_cpm in zip(
        gen, hitungan, total_per_gen, cpm, strict=True
    ):
        perubahan = log2_fold_change(nilai_cpm[0], nilai_cpm[1])
        print(f"{nama:<8} {str(reads):<14} {total:7.0f} "
              f"{nilai_cpm[0]:12.1f} {nilai_cpm[1]:12.1f} {perubahan:9.2f}")

    print("CPM = hitungan / total hitungan sampel × 1.000.000.")
    print("Pada contoh ini, total sampel dihitung dari tiga gen yang ditampilkan.")
    print("CPM mengoreksi ukuran pustaka, bukan panjang gen atau bias komposisi.")
    print("Perubahan ini deskriptif, bukan bukti signifikansi statistik.")

    judul("7. Batas domain dan pemeriksaan hasil")
    try:
        log2_fold_change(0, 10)
    except ValueError as kesalahan:
        print(f"Contoh input yang ditolak: {kesalahan}")

    try:
        kandungan_gc("")
    except ValueError as kesalahan:
        print(f"Contoh input yang ditolak: {kesalahan}")

    for kolom in range(2):
        assert isclose(sum(baris[kolom] for baris in cpm), 1_000_000)
    print("Pemeriksaan berhasil: total CPM setiap sampel = 1.000.000.")
    print("Nilai nol memerlukan strategi eksplisit sebelum memakai logaritma.")
    print("Pseudocount dapat dipakai, tetapi pilihannya memengaruhi interpretasi.")
    print("Kesimpulan: periksa data, model, satuan, domain, dan makna biologis.")


if __name__ == "__main__":
    main()
