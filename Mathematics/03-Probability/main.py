"""Probabilitas & Distribusi — Mathematics (Python 3.12, standard library)."""

from collections import Counter
from itertools import product
from math import comb, exp, factorial, isclose, sqrt
from statistics import NormalDist


def judul(teks):
    """Mencetak pemisah agar hasil mudah dibaca."""
    print(f"\n=== {teks} ===")


def probabilitas_kejadian(kejadian, model):
    """Menjumlahkan peluang hasil yang termasuk dalam kejadian."""
    return sum(model.get(hasil, 0.0) for hasil in kejadian)


def binomial_pmf(k, n, p):
    """Menghitung P(X=k) untuk X ~ Binomial(n, p)."""
    if not isinstance(n, int) or n < 0 or not 0 <= p <= 1:
        raise ValueError("n harus bilangan bulat nonnegatif dan 0 <= p <= 1.")
    if not isinstance(k, int):
        raise ValueError("k harus bilangan bulat.")
    if not 0 <= k <= n:
        return 0.0
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def poisson_pmf(k, laju):
    """Menghitung P(X=k) untuk X ~ Poisson(laju)."""
    if laju < 0:
        raise ValueError("Laju harus nonnegatif.")
    if not isinstance(k, int):
        raise ValueError("k harus bilangan bulat.")
    if k < 0:
        return 0.0
    return exp(-laju) * laju**k / factorial(k)


def momen_diskret(distribusi):
    """Menghitung E[X] dan Var(X) dari pasangan nilai: probabilitas."""
    if any(p < 0 for p in distribusi.values()):
        raise ValueError("Probabilitas tidak boleh negatif.")
    if not isclose(sum(distribusi.values()), 1.0, abs_tol=1e-12):
        raise ValueError("Total probabilitas harus sama dengan satu.")
    harapan = sum(x * p for x, p in distribusi.items())
    varians = sum((x - harapan) ** 2 * p for x, p in distribusi.items())
    return harapan, varians


def contoh_kejadian():
    judul("1. Ruang sampel dan aturan dasar")

    # Model ini tidak seragam: peluang basa ditentukan secara eksplisit.
    model = {"A": 0.30, "C": 0.20, "G": 0.20, "T": 0.30}
    omega = set(model)
    purin = {"A", "G"}
    gc = {"G", "C"}
    peluang = lambda kejadian: probabilitas_kejadian(kejadian, model)

    print("Ruang sampel satu basa: {A, C, G, T}")
    print(f"Model peluang: {model}; total = {peluang(omega):.2f}")
    print("E = purin {A, G}; F = basa GC {C, G}")
    print(f"P(E) = {peluang(purin):.2f}")
    print(f"P(E komplemen) = 1 - P(E) = {peluang(omega - purin):.2f}")

    gabungan = peluang(purin) + peluang(gc) - peluang(purin & gc)
    print(
        "P(E atau F) = P(E) + P(F) - P(E dan F)"
        f" = {gabungan:.2f}"
    )
    bersyarat = peluang(purin & gc) / peluang(gc)
    print(f"P(E | F) = P(E dan F) / P(F) = {bersyarat:.2f}")
    print(f"Aturan perkalian: P(E | F)P(F) = {bersyarat * peluang(gc):.2f}")
    print(
        f"P(E dan F) = {peluang(purin & gc):.2f}, "
        f"sedangkan P(E)P(F) = {peluang(purin) * peluang(gc):.2f}."
    )
    print("Jadi E dan F tidak independen dalam model ini.")
    print("Kejadian 'basa A' dan 'basa G' saling lepas, tetapi tidak independen.")

    # Model kedua: semua pasangan basa berurutan sama mungkin.
    pasangan = list(product("ACGT", repeat=2))
    a = {hasil for hasil in pasangan if hasil[0] == "G"}
    b = {hasil for hasil in pasangan if hasil[1] == "G"}
    pa, pb = len(a) / 16, len(b) / 16
    pab = len(a & b) / 16
    assert isclose(pab, pa * pb)
    print(
        "Model dua posisi independen dan seragam: "
        f"P(G di posisi 1 dan 2) = {pab:.4f} = {pa:.2f} × {pb:.2f}."
    )
    print("Kedua kejadian ini independen, tetapi tidak saling lepas.")


def contoh_data_dan_binomial():
    judul("2. Data DNA, probabilitas bersyarat, dan binomial")

    pengode = "ATGGCCGCGTAA"
    nonpengode = "ATATATGCAATT"
    semua = pengode + nonpengode
    hitungan = Counter(semua)

    print(f"Sekuens pengode contoh    : {pengode}")
    print(f"Sekuens nonpengode contoh : {nonpengode}")
    print(f"Statistika deskriptif: proporsi G gabungan = {hitungan['G'] / len(semua):.3f}")

    # Posisi dipilih seragam dari gabungan kedua sekuens contoh.
    p_pengode = len(pengode) / len(semua)
    p_g_diberi_pengode = pengode.count("G") / len(pengode)
    p_g_dan_pengode = pengode.count("G") / len(semua)
    print(f"P(G | pengode), dari data contoh = {p_g_diberi_pengode:.3f}")
    print(
        "P(G dan pengode) = P(G | pengode)P(pengode)"
        f" = {p_g_dan_pengode:.3f}"
    )
    assert isclose(p_g_dan_pengode, p_g_diberi_pengode * p_pengode)

    # Model nol: setiap posisi independen dengan peluang GC tetap 0,5.
    n = len(pengode)
    k = sum(basa in "GC" for basa in pengode)
    p = 0.5
    distribusi = {x: binomial_pmf(x, n, p) for x in range(n + 1)}
    harapan, varians = momen_diskret(distribusi)
    ekor = sum(distribusi[x] for x in range(k, n + 1))

    print(f"\nModel: X = jumlah basa GC dalam {n} posisi baru.")
    print(f"Asumsi: posisi independen dan P(GC) = {p:.2f} di semua posisi.")
    print(f"X ~ Binomial(n={n}, p={p}); data pengode memiliki {k} basa GC.")
    print(f"P(X = {k}) = {distribusi[k]:.6f}")
    print(f"P(X >= {k}) = {ekor:.6f} (peluang ekor kanan di bawah model)")
    print(f"E[X] = np = {harapan:.2f}; Var(X) = np(1-p) = {varians:.2f}")
    print("Peluang ekor tersebut bukan peluang bahwa model benar.")


def contoh_bayes():
    judul("3. Teorema Bayes: skrining varian")

    prevalensi = 0.01
    sensitivitas = 0.95
    spesifisitas = 0.98
    positif_palsu = 1 - spesifisitas

    p_positif = (
        sensitivitas * prevalensi
        + positif_palsu * (1 - prevalensi)
    )
    posterior = sensitivitas * prevalensi / p_positif

    print("V = memiliki varian; + = hasil tes positif.")
    print(f"P(V) = {prevalensi:.1%}")
    print(f"Sensitivitas P(+ | V) = {sensitivitas:.1%}")
    print(f"Spesifisitas P(- | bukan V) = {spesifisitas:.1%}")
    print(
        "P(+) = P(+ | V)P(V) + P(+ | bukan V)P(bukan V)"
        f" = {p_positif:.2%}"
    )
    print(f"Bayes: P(V | +) = P(+ | V)P(V) / P(+) = {posterior:.2%}")
    print("Sensitivitas tinggi tidak berarti setiap hasil positif pasti benar.")
    print("Interpretasi bergantung pada prevalensi dan akurasi tes yang diasumsikan.")


def contoh_distribusi_lain():
    judul("4. Bernoulli: satu percobaan biner")

    p = 0.02
    harapan, varians = momen_diskret({0: 1 - p, 1: p})
    print("X = 1 jika satu basa salah dibaca, dan X = 0 jika benar.")
    print(f"X ~ Bernoulli(p={p}); P(X=1) = {p:.2%}")
    print(f"E[X] = p = {harapan:.4f}; Var(X) = p(1-p) = {varians:.4f}")

    judul("5. Poisson: jumlah kejadian dalam interval")

    laju = 2.0
    print("X = jumlah kesalahan baca per fragmen dengan panjang tetap.")
    print(f"Model Poisson dengan rata-rata lambda = {laju:.1f} kesalahan/fragmen.")
    print(f"P(X=0) = {poisson_pmf(0, laju):.6f}")
    print(f"P(X=3) = {poisson_pmf(3, laju):.6f}")
    print(f"P(X>=3) = {1 - sum(poisson_pmf(k, laju) for k in range(3)):.6f}")
    print(f"E[X] = Var(X) = lambda = {laju:.1f}")
    print("Asumsi: kejadian independen dan laju konstan sepanjang fragmen.")

    judul("6. Normal: variabel acak kontinu")

    # Contoh kontinu: konsentrasi DNA hasil pengukuran, bukan hitungan basa.
    mu, sigma = 50.0, 5.0
    normal = NormalDist(mu=mu, sigma=sigma)
    bawah, atas = 45.0, 55.0
    peluang_interval = normal.cdf(atas) - normal.cdf(bawah)

    print(f"Y = konsentrasi DNA (ng/uL), dimodelkan Normal(mu={mu}, sigma={sigma}).")
    print(f"E[Y] = {mu:.1f}; Var(Y) = sigma² = {sigma**2:.1f}")
    print(f"P({bawah:.0f} <= Y <= {atas:.0f}) = {peluang_interval:.6f}")
    print(f"Persentil ke-95 = {normal.inv_cdf(0.95):.3f} ng/uL")
    print(f"Kepadatan di rata-rata = {normal.pdf(mu):.6f} per (ng/uL).")
    print("Untuk distribusi kontinu, P(Y = tepat 50) = 0.")
    print("Kepadatan bukan probabilitas; probabilitas diperoleh dari luas interval.")
    print(f"Simpangan baku = akar varians = {sqrt(sigma**2):.1f} ng/uL.")


def main():
    print("PROBABILITAS & DISTRIBUSI — Mathematics")
    print("Contoh deterministik; seluruh angka dihitung tanpa simulasi acak.")
    contoh_kejadian()
    contoh_data_dan_binomial()
    contoh_bayes()
    contoh_distribusi_lain()

    judul("7. Memilih model dan memeriksa asumsi")
    print("- Bernoulli: satu hasil biner; binomial: jumlah sukses dalam n percobaan.")
    print("- Poisson: hitungan kejadian per interval; normal: pengukuran kontinu.")
    print("- DNA nyata dapat memiliki komposisi berbeda dan ketergantungan antarposisi.")
    print("- Binomial dapat gagal jika peluang berubah atau posisi saling bergantung.")
    print("- Pengelompokan kesalahan dapat membuat varians melebihi rata-rata Poisson.")
    print("- Normal simetris dan mendukung nilai negatif: periksa kecocokan biologis.")
    print("- Data kecil di sini hanya ilustrasi, bukan estimasi populasi yang andal.")
    print("- Bandingkan model dengan data dan pengetahuan biologis sebelum menyimpulkan.")


if __name__ == "__main__":
    main()
