"""Biostatistik: Multiple Testing & False Discovery Rate (Python 3.12).

Data ilustratif ditulis langsung di kode; tidak ada pembacaan berkas,
akses jaringan, maupun pustaka pihak ketiga.
"""

from math import isfinite


def sesuaikan_p(p_values: list[float]) -> dict[str, list[float]]:
    """Hitung p-value Bonferroni, Holm, dan Benjamini–Hochberg (BH).

    Hasil dikembalikan dalam urutan hipotesis semula.
    BH memakai minimum kumulatif dari belakang, sedangkan Holm
    memakai maksimum kumulatif dari depan.
    """
    if any(not isfinite(p) or not 0.0 <= p <= 1.0 for p in p_values):
        raise ValueError("Semua p-value harus berupa angka hingga dalam [0, 1].")

    m = len(p_values)
    bonferroni = [min(1.0, m * p) for p in p_values]
    holm = [0.0] * m
    bh = [0.0] * m
    urutan = sorted(range(m), key=lambda indeks: p_values[indeks])

    # Holm adalah prosedur step-down: faktor koreksi makin kecil.
    maksimum = 0.0
    for peringkat, indeks in enumerate(urutan, start=1):
        kandidat = (m - peringkat + 1) * p_values[indeks]
        maksimum = max(maksimum, kandidat)
        holm[indeks] = min(1.0, maksimum)

    # BH adalah prosedur step-up. Minimum kumulatif menjamin bahwa
    # p-value tersesuaikan tidak menurun seiring kenaikan p-value mentah.
    minimum = 1.0
    for posisi in range(m - 1, -1, -1):
        indeks = urutan[posisi]
        peringkat = posisi + 1
        minimum = min(minimum, m * p_values[indeks] / peringkat)
        bh[indeks] = minimum

    return {"Bonferroni": bonferroni, "Holm": holm, "BH": bh}


def uji_internal() -> None:
    """Periksa contoh yang dapat dihitung manual, termasuk urutan acak."""
    hasil = sesuaikan_p([0.04, 0.001, 0.02])
    harapan = {
        "Bonferroni": [0.12, 0.003, 0.06],
        "Holm": [0.04, 0.003, 0.04],
        "BH": [0.04, 0.003, 0.03],
    }
    for metode, nilai in harapan.items():
        assert all(
            abs(aktual - target) < 1e-12
            for aktual, target in zip(hasil[metode], nilai, strict=True)
        )

    assert sesuaikan_p([]) == {"Bonferroni": [], "Holm": [], "BH": []}
    assert sesuaikan_p([0.0, 1.0])["BH"] == [0.0, 1.0]


def jelaskan_risiko(alpha: float) -> None:
    """Tampilkan risiko tanpa koreksi ketika seluruh H0 benar."""
    print("1. MENGAPA BANYAK PENGUJIAN BERISIKO?")
    print(f"Taraf setiap uji: alpha = {alpha:.2f}")
    print("Asumsi tabel: semua H0 benar, uji independen, ukuran uji tepat alpha.")
    print(f"{'Jumlah uji':>12} {'P(>=1 positif palsu)':>24} {'E[positif palsu]':>20}")

    for m in (1, 10, 100, 1000):
        peluang = 1.0 - (1.0 - alpha) ** m
        ekspektasi = m * alpha
        print(f"{m:12d} {peluang:24.2%} {ekspektasi:20.2f}")

    print("Rumus peluang: 1 - (1 - alpha)^m; memerlukan independensi.")
    print("E[V] = m0 * alpha tidak memerlukan independensi jika ukuran uji tepat alpha.")
    print("Jika p-value hanya konservatif, E[V] <= m0 * alpha.\n")


def tampilkan_analisis(alpha: float) -> None:
    """Bandingkan keputusan pada satu keluarga hipotesis ilustratif."""
    # Setiap baris: label gen, log2 fold change, p-value dua sisi.
    # Nilai ini dibuat untuk pembelajaran, bukan hasil estimasi dari sampel.
    # Urutan sengaja tidak diurutkan menurut p-value.
    data = [
        ("GEN_A", 1.80, 0.0002),
        ("GEN_B", -0.90, 0.014),
        ("GEN_C", 0.15, 0.600),
        ("GEN_D", -1.40, 0.001),
        ("GEN_E", 0.65, 0.033),
        ("GEN_F", 1.10, 0.004),
        ("GEN_G", -0.30, 0.120),
        ("GEN_H", 0.80, 0.009),
        ("GEN_I", -0.55, 0.048),
        ("GEN_J", 0.05, 0.910),
        ("GEN_K", -0.75, 0.021),
        ("GEN_L", 0.25, 0.250),
    ]
    p_values = [baris[2] for baris in data]
    hasil = sesuaikan_p(p_values)
    m = len(data)

    print("2. SATU KELUARGA: SELURUH 12 GEN, PERLAKUAN VS KONTROL")
    print("H0 tiap gen: tidak ada perbedaan ekspresi antara kedua kelompok.")
    print("P-value dan ukuran efek bersifat ilustratif; tidak dihitung dari data mentah.")
    print("log2FC positif = ekspresi naik; negatif = turun.")
    print("Contoh: log2FC = 1 berarti ekspresi dua kali lipat.\n")
    print(
        f"{'Gen':<8} {'log2FC':>8} {'p mentah':>10} "
        f"{'p Bonf':>10} {'p Holm':>10} {'p BH':>10}"
    )
    print("-" * 61)

    for i, (gen, efek, p) in enumerate(data):
        print(
            f"{gen:<8} {efek:8.2f} {p:10.4f} "
            f"{hasil['Bonferroni'][i]:10.4f} "
            f"{hasil['Holm'][i]:10.4f} "
            f"{hasil['BH'][i]:10.4f}"
        )

    print(f"\nKeputusan: tolak H0 jika p yang bersangkutan <= {alpha:.2f}.")
    print(f"Ambang Bonferroni pada p mentah: alpha/m = {alpha / m:.6f}.")
    semua_metode = {"Tanpa koreksi": p_values, **hasil}
    for metode, nilai in semua_metode.items():
        terpilih = [
            data[i][0] for i, p in enumerate(nilai) if p <= alpha
        ]
        print(
            f"  {metode:<14}: {len(terpilih):2d} penolakan H0"
            f" -> {', '.join(terpilih) or '(tidak ada)'}"
        )


def jelaskan_interpretasi() -> None:
    """Bedakan jaminan statistik dan interpretasi biologis."""
    print("\n3. FWER, FDR, DAN BATAS INTERPRETASI")
    print("- V = jumlah positif palsu; R = seluruh penolakan H0.")
    print("- FWER = P(V >= 1): peluang sedikitnya satu positif palsu.")
    print("- FDR = E[V / max(R, 1)]: ekspektasi proporsi positif palsu.")
    print("  Ketika R = 0, proporsi positif palsu didefinisikan sebagai 0.")
    print("- Bonferroni dan Holm mengendalikan FWER untuk p-value valid,")
    print("  tanpa memerlukan independensi; Holm tidak lebih konservatif")
    print("  daripada Bonferroni dalam himpunan penolakan pada alpha yang sama.")
    print("- BH mengendalikan FDR pada q = 0.05 untuk p-value valid di bawah")
    print("  independensi atau jenis ketergantungan positif tertentu (PRDS).")
    print("  Ketergantungan arbitrer tidak otomatis memenuhi jaminan BH.")
    print("- FDR 5% bukan jaminan bahwa tepat 5% daftar ini salah, dan bukan")
    print("  probabilitas bahwa masing-masing gen terpilih merupakan temuan palsu.")
    print("- Status H0 sebenarnya tidak diketahui di contoh ini; V maupun")
    print("  proporsi positif palsu aktual tidak dapat dihitung dari p-value saja.")
    print("- p-value BH tersesuaikan di sini bukan estimasi q-value Storey.")

    print("\n4. ALUR ANALISIS YANG MENGURANGI BIAS SELEKSI")
    print("1) Tetapkan keluarga hipotesis, kontras, metode uji, dan ambang di awal.")
    print("2) Periksa desain, kualitas data, asumsi uji, dan validitas p-value.")
    print("3) Koreksi seluruh keluarga; jangan hanya memasukkan p-value kecil.")
    print("4) Jangan pecah keluarga setelah melihat hasil demi menambah temuan.")
    print("5) Laporkan ukuran efek, ketidakpastian, dan konteks biologis bersama")
    print("   p-value tersesuaikan. Signifikansi bukan ukuran kepentingan biologis.")
    print("6) Tidak menolak H0 bukan bukti bahwa efek pasti tidak ada.")
    print("7) Validasi temuan dengan data independen; jangan pilih metode koreksi")
    print("   setelah melihat metode mana yang memberikan hasil paling menarik.")


def main() -> None:
    uji_internal()
    alpha = 0.05
    print("BIOSTATISTIK: MULTIPLE TESTING & FALSE DISCOVERY RATE")
    print("Pemeriksaan internal perhitungan: lulus.\n")
    jelaskan_risiko(alpha)
    tampilkan_analisis(alpha)
    jelaskan_interpretasi()


if __name__ == "__main__":
    main()
