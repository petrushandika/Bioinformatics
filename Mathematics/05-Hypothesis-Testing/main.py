"""Demonstrasi uji hipotesis berpasangan menggunakan standard library Python."""

from itertools import product
from random import Random
from statistics import mean, stdev


def hitung_selisih(sebelum, sesudah):
    """Hitung perubahan pada donor yang sama; satuan internal = 0,1 log2."""
    if len(sebelum) != len(sesudah) or len(sebelum) < 2:
        raise ValueError("Diperlukan minimal dua pasangan dengan panjang sama.")
    return [akhir - awal for awal, akhir in zip(sebelum, sesudah)]


def uji_pembalikan_tanda(selisih):
    """Hitung p-value dua arah secara eksak dengan seluruh 2**n pola tanda.

    Model nol mensyaratkan selisih donor independen dan simetris terhadap nol.
    Bersyarat pada besar setiap selisih, tanda positif/negatif sama mungkin.
    Ini lebih kuat daripada hanya mengasumsikan rerata populasi sama dengan nol.
    """
    statistik_observasi = abs(sum(selisih))
    jumlah_ekstrem = 0
    jumlah_pola = 2 ** len(selisih)

    # Jumlah dan rerata memiliki urutan keekstreman yang sama karena n tetap.
    # Bilangan bulat menghindari masalah pembulatan saat membandingkan hasil.
    for tanda in product((-1, 1), repeat=len(selisih)):
        statistik_nol = abs(sum(t * d for t, d in zip(tanda, selisih)))
        if statistik_nol >= statistik_observasi:
            jumlah_ekstrem += 1

    return jumlah_ekstrem / jumlah_pola, jumlah_ekstrem, jumlah_pola


def kuantil(data_terurut, probabilitas):
    """Kuantil dengan interpolasi linear, untuk probabilitas antara 0 dan 1."""
    posisi = (len(data_terurut) - 1) * probabilitas
    bawah = int(posisi)
    atas = min(bawah + 1, len(data_terurut) - 1)
    bobot = posisi - bawah
    return (
        data_terurut[bawah] * (1 - bobot)
        + data_terurut[atas] * bobot
    )


def interval_bootstrap(selisih, pengulangan=8000, seed=2026):
    """Interval persentil bootstrap 95% untuk rerata perubahan dalam log2.

    Resampling dilakukan pada donor, bukan pada bacaan teknis.
    Interval ini pendekatan; cakupannya bisa kurang baik pada sampel kecil.
    """
    acak = Random(seed)
    n = len(selisih)
    rerata_bootstrap = []

    for _ in range(pengulangan):
        sampel = [acak.choice(selisih) for _ in range(n)]
        rerata_bootstrap.append(mean(sampel) / 10)

    rerata_bootstrap.sort()
    return (
        kuantil(rerata_bootstrap, 0.025),
        kuantil(rerata_bootstrap, 0.975),
    )


def main():
    # Data sintetis: delapan donor independen, diukur sebelum dan sesudah.
    # Contoh: nilai 42 berarti ekspresi ternormalisasi 4,2 pada skala log2.
    # Selisih log2 sebesar 1 berarti rasio ekspresi sebesar 2 kali.
    sebelum = [42, 51, 38, 60, 47, 55, 40, 49]
    sesudah = [54, 59, 53, 57, 58, 61, 54, 58]
    alfa = 0.05

    selisih = hitung_selisih(sebelum, sesudah)
    perubahan = [d / 10 for d in selisih]
    n = len(perubahan)
    efek = mean(perubahan)
    simpangan = stdev(perubahan)
    standard_error = simpangan / n ** 0.5
    statistik_t = efek / standard_error
    p_value, ekstrem, total = uji_pembalikan_tanda(selisih)
    batas_bawah, batas_atas = interval_bootstrap(selisih)

    print("UJI HIPOTESIS & p-VALUE: EKSPRESI GEN BERPASANGAN")
    print("=" * 62)
    print("Data sintetis; setiap baris adalah satu donor independen.")
    print("Ekspresi menggunakan skala log2; selisih = sesudah - sebelum.")
    print("\nDonor   Sebelum   Sesudah   Selisih")
    for donor, (awal, akhir, beda) in enumerate(
        zip(sebelum, sesudah, perubahan), start=1
    ):
        print(f"{donor:>5}   {awal / 10:>7.2f}   {akhir / 10:>7.2f}   {beda:>+7.2f}")

    print("\n1. HIPOTESIS DAN ASUMSI")
    print("Pertanyaan: apakah ekspresi berubah setelah perlakuan?")
    print("Target: rerata perubahan populasi, mu_d.")
    print("H0 model simetris: distribusi selisih berpusat pada 0 (mu_d = 0).")
    print("H1: pusat distribusi selisih berbeda dari 0; uji dua arah.")
    print("Asumsi: donor independen dan selisih simetris di bawah H0.")
    print("Asumsi ini tidak otomatis benar hanya karena data berpasangan.")
    print(f"Taraf signifikansi ditetapkan sebelum analisis: alfa = {alfa:.2f}.")

    print("\n2. UKURAN EFEK DAN KETIDAKPASTIAN")
    print(f"Jumlah pasangan independen : {n}")
    print(f"Rerata perubahan           : {efek:+.3f} log2")
    print(f"Simpangan baku selisih     : {simpangan:.3f}")
    print(f"Standard error rerata      : {standard_error:.3f}")
    print(f"Rasio geometrik sesudah/sebelum: {2 ** efek:.3f} kali")
    print(
        "Interval bootstrap 95% untuk rerata perubahan: "
        f"[{batas_bawah:.3f}, {batas_atas:.3f}] log2"
    )
    print("Bootstrap: 8.000 resampling donor; seed tetap agar dapat diulang.")
    print("Interval ini perkiraan, bukan jaminan; n = 8 masih kecil.")

    print("\n3. STATISTIK UJI DAN DISTRIBUSI NOL")
    print(f"Statistik t berpasangan = rerata / SE = {statistik_t:.3f}.")
    print(f"Jika selisih normal, acuan uji t adalah distribusi t(df={n - 1}).")
    print("Namun, p-value di bawah TIDAK dihitung dari distribusi t.")
    print("Di sini digunakan enumerasi eksak pembalikan tanda.")
    print("Statistiknya adalah nilai absolut jumlah selisih.")
    print(f"Jumlah pola tanda: 2^{n} = {total}; pola ekstrem: {ekstrem}.")
    print(f"p-value dua arah = {ekstrem}/{total} = {p_value:.6f}.")
    print("Tidak ada galat Monte Carlo: semua pola tanda diperiksa.")
    print("Keeksakan tetap bergantung pada kebenaran model nol.")

    print("\n4. KEPUTUSAN DAN INTERPRETASI")
    if p_value <= alfa:
        print("Keputusan satu uji: tolak H0 pada alfa = 0,05.")
    else:
        print("Keputusan satu uji: gagal menolak H0 pada alfa = 0,05.")
    print(
        "Jika H0 dan asumsi berlaku, p-value adalah peluang statistik"
        "\nsetidaknya se-ekstrem hasil observasi, termasuk kedua arah."
    )
    print("p-value BUKAN probabilitas bahwa H0 benar.")
    print("Gagal menolak H0 juga bukan bukti bahwa tidak ada perubahan.")
    print("Signifikansi statistik tidak menjamin kepentingan biologis")
    print("atau membuktikan bahwa perlakuan menyebabkan perubahan.")

    print("\n5. PENGUJIAN BERGANDA")
    # Ilustrasi jika gen ini termasuk keluarga lima uji yang direncanakan.
    # Bonferroni mengendalikan galat tipe I keluarga tanpa asumsi independensi.
    jumlah_uji = 5
    p_bonferroni = min(1.0, jumlah_uji * p_value)
    print(f"Andaikan gen ini termasuk {jumlah_uji} uji gen yang direncanakan.")
    print(f"p terkoreksi Bonferroni = min(1, 5 x p) = {p_bonferroni:.6f}.")
    keputusan = "tolak H0" if p_bonferroni <= alfa else "gagal menolak H0"
    print(f"Keputusan setelah koreksi: {keputusan}.")
    print("Koreksi ini tidak berarti lima gen benar-benar diuji di contoh ini.")

    print("\n6. BATASAN DAN PRAKTIK BAIK")
    print("- Tipe I: menolak H0 yang benar; alfa mengontrol risikonya")
    print("  dalam pengulangan prosedur, bila model dan rancangan sesuai.")
    print("- Tipe II: gagal menolak H0 yang salah; risikonya bergantung")
    print("  pada besar efek, variasi, ukuran sampel, dan metode uji.")
    print("- Replikasi teknis dari donor sama bukan donor independen:")
    print("  menghitungnya sebagai tambahan n menyebabkan pseudoreplikasi.")
    print("- Tetapkan arah uji, ambang, dan keluarga uji sebelum melihat hasil.")
    print("- Hindari kebocoran data: jangan memilih gen pada data evaluasi")
    print("  lalu memperlakukan pengujiannya sebagai konfirmasi independen.")
    print("- Laporkan ukuran efek, interval, asumsi, dan konteks biologis,")
    print("  bukan hanya label 'signifikan' atau 'tidak signifikan'.")


if __name__ == "__main__":
    main()
