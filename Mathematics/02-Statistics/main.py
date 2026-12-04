"""main.py — Statistika deskriptif konsentrasi DNA, Python 3.12."""

from collections import Counter
from math import isfinite
from statistics import (
    mean,
    median,
    multimode,
    pvariance,
    pstdev,
    quantiles,
    stdev,
    variance,
)


def bersihkan_numerik(data: list[float | None]) -> tuple[list[float], int]:
    """Pisahkan nilai tersedia dari None/NaN; jangan ubah nilai hilang menjadi nol."""
    tersedia = []
    jumlah_hilang = 0

    for nilai in data:
        if nilai is None:
            jumlah_hilang += 1
            continue
        if isinstance(nilai, bool) or not isinstance(nilai, (int, float)):
            raise TypeError("Data konsentrasi harus berupa angka atau None.")
        if nilai != nilai:  # NaN adalah satu-satunya float yang tidak sama dengan dirinya.
            jumlah_hilang += 1
            continue
        if not isfinite(nilai):
            raise ValueError("Nilai tak hingga bukan pengukuran konsentrasi yang valid.")
        if nilai < 0:
            raise ValueError("Konsentrasi DNA tidak boleh negatif pada contoh ini.")
        tersedia.append(float(nilai))

    return tersedia, jumlah_hilang


def tampilkan_frekuensi(data: list[str | None]) -> None:
    """Ringkas kategori nominal dengan penyebut yang dinyatakan eksplisit."""
    print("\n=== 1. Frekuensi status pemeriksaan kualitas (nominal) ===")
    total = len(data)
    tersedia = [nilai for nilai in data if nilai is not None]
    frekuensi = Counter(tersedia)

    if total == 0:
        print("Tidak ada sampel untuk diringkas.")
        return

    for kategori, jumlah in sorted(frekuensi.items()):
        print(
            f"{kategori}: {jumlah}/{total} sampel "
            f"({jumlah / total:.1%} dari seluruh sampel)"
        )

    hilang = total - len(tersedia)
    print(f"Status tidak tersedia: {hilang}/{total} ({hilang / total:.1%})")

    if tersedia:
        lolos = frekuensi["Lolos"]
        print(
            f"Proporsi lolos di antara status yang tersedia: "
            f"{lolos}/{len(tersedia)} = {lolos / len(tersedia):.1%}."
        )
    print("Kategori status tidak dirata-ratakan; kode sampel juga hanya label.")


def tampilkan_ringkasan(data: list[float | None], satuan: str) -> None:
    """Hitung pemusatan, penyebaran, kuartil, dan calon pencilan."""
    nilai, hilang = bersihkan_numerik(data)
    n = len(nilai)

    print("\n=== 2. Konsentrasi DNA (numerik kontinu) ===")
    print(f"Jumlah pengamatan: {len(data)}; tersedia: {n}; hilang: {hilang}.")
    print("Nilai hilang dikeluarkan dari perhitungan, bukan diganti dengan nol.")

    if not nilai:
        print("Tidak ada nilai tersedia; ringkasan numerik tidak dapat dihitung.")
        return

    urut = sorted(nilai)
    rata_rata = mean(nilai)
    nilai_median = median(nilai)
    modus = multimode(nilai)
    frekuensi = Counter(nilai)

    print(f"Data tersedia terurut ({satuan}): {urut}")
    print(f"Mean                  : {rata_rata:.2f} {satuan}")
    print(f"Median                : {nilai_median:.2f} {satuan}")
    if max(frekuensi.values()) == 1:
        print("Modus                 : tidak ada nilai yang berulang.")
    else:
        teks_modus = ", ".join(f"{x:.2f}" for x in modus)
        print(
            f"Modus                 : {teks_modus} {satuan} "
            f"(masing-masing muncul {frekuensi[modus[0]]} kali)"
        )

    print(f"Minimum / maksimum    : {urut[0]:.2f} / {urut[-1]:.2f} {satuan}")
    print(f"Rentang               : {urut[-1] - urut[0]:.2f} {satuan}")
    print(f"Varians populasi (÷n) : {pvariance(nilai):.2f} ({satuan})²")
    print(f"SD populasi (÷n)      : {pstdev(nilai):.2f} {satuan}")

    if n < 2:
        print("Varians/SD sampel dan kuartil di contoh ini memerlukan n >= 2.")
        return

    print(f"Varians sampel (÷n−1) : {variance(nilai):.2f} ({satuan})²")
    print(f"SD sampel (÷n−1)      : {stdev(nilai):.2f} {satuan}")
    print(
        "Pembagi n merangkum kumpulan ini sebagai populasi lengkap; "
        "n−1 digunakan untuk varians sampel."
    )

    # Metode kuartil perlu disebutkan karena definisinya dapat berbeda antaralat.
    q1, q2, q3 = quantiles(nilai, n=4, method="inclusive")
    iqr = q3 - q1
    batas_bawah = q1 - 1.5 * iqr
    batas_atas = q3 + 1.5 * iqr
    pencilan = [x for x in urut if x < batas_bawah or x > batas_atas]

    print("\n=== 3. Posisi data dan calon pencilan ===")
    print("Kuartil memakai interpolasi linear, metode 'inclusive'.")
    print(f"Q1 / Q2 / Q3          : {q1:.2f} / {q2:.2f} / {q3:.2f} {satuan}")
    print(f"IQR = Q3 − Q1         : {iqr:.2f} {satuan}")
    print(
        f"Pagar 1,5 × IQR        : "
        f"[{batas_bawah:.2f}, {batas_atas:.2f}] {satuan}"
    )
    print(f"Nilai di luar pagar   : {pencilan or 'tidak ada'}")
    print("Pagar IQR adalah aturan penandaan, bukan batas biologis.")

    if pencilan:
        # Perbandingan ini hanya ilustrasi sensitivitas, bukan anjuran menghapus.
        tanpa_calon_pencilan = [
            x for x in nilai if batas_bawah <= x <= batas_atas
        ]
        if tanpa_calon_pencilan:
            print(
                "Ilustrasi sensitivitas mean: "
                f"{rata_rata:.2f} dengan semua nilai, "
                f"{mean(tanpa_calon_pencilan):.2f} tanpa nilai yang ditandai "
                f"({satuan})."
            )
        print("Ringkasan utama tetap menggunakan semua nilai yang tersedia.")

    if rata_rata > nilai_median:
        print(
            "Mean lebih besar dari median: konsisten dengan tarikan nilai tinggi, "
            "tetapi selisih ini saja tidak membuktikan bentuk distribusi."
        )


def main() -> None:
    # Unit pengamatan: satu sampel DNA. Semua konsentrasi sudah dalam ng/µL.
    # None berarti pengukuran/status belum tersedia, bukan konsentrasi nol.
    sampel = [
        ("DNA-01", 18.0, "Lolos"),
        ("DNA-02", 20.0, "Lolos"),
        ("DNA-03", 21.0, "Lolos"),
        ("DNA-04", 22.0, "Lolos"),
        ("DNA-05", 22.0, "Lolos"),
        ("DNA-06", 24.0, "Lolos"),
        ("DNA-07", 25.0, "Tidak lolos"),
        ("DNA-08", 90.0, "Tidak lolos"),
        ("DNA-09", None, None),
        ("DNA-10", None, None),
    ]

    print("STATISTIKA DESKRIPTIF — Mathematics")
    print("Contoh sintetis: konsentrasi DNA dari 10 sampel laboratorium.")
    print("Unit pengamatan: sampel DNA; satuan konsentrasi: ng/µL.")
    print("Status kualitas adalah kategori nominal yang dicatat terpisah.")

    tampilkan_frekuensi([status for _, _, status in sampel])
    tampilkan_ringkasan([nilai for _, nilai, _ in sampel], "ng/µL")

    print("\n=== 4. Interpretasi dan batasan ===")
    print("- Periksa satuan, kalibrasi alat, dan kualitas pengukuran.")
    print("- Nilai tinggi dapat mencerminkan variasi biologis atau masalah teknis.")
    print("- Pencilan tidak otomatis salah; jangan langsung menghapusnya.")
    print("- Penyebab nilai hilang perlu diperiksa karena dapat menimbulkan bias.")
    print("- Ringkasan ini mendeskripsikan data tersedia, bukan seluruh populasi.")
    print("- Tidak dilakukan uji hipotesis atau penarikan kesimpulan inferensial.")


if __name__ == "__main__":
    main()
