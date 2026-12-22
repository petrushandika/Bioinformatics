"""Statistik dengan R: demonstrasi konsep menggunakan Python standard library."""

from itertools import combinations
from math import comb, isfinite
from random import Random
from statistics import mean, median, stdev


def kuantil(data, peluang):
    """Interpolasi linear yang setara dengan quantile(..., type = 7) di R."""
    if not data:
        raise ValueError("Data tidak boleh kosong.")
    if not 0 <= peluang <= 1:
        raise ValueError("Peluang harus berada dalam rentang [0, 1].")

    urut = sorted(data)
    posisi = (len(urut) - 1) * peluang
    bawah = int(posisi)
    atas = min(bawah + 1, len(urut) - 1)
    bobot = posisi - bawah
    return urut[bawah] * (1 - bobot) + urut[atas] * bobot


def bersihkan_data(baris_data):
    """Validasi identitas dan nilai; pisahkan pengukuran yang hilang."""
    kelompok = {"kontrol": [], "perlakuan": []}
    identitas = set()
    hilang = []

    for baris in baris_data:
        sampel = baris["sampel"]
        nama_kelompok = baris["kelompok"]
        nilai = baris["ekspresi"]

        if sampel in identitas:
            raise ValueError(f"Identitas sampel duplikat: {sampel}")
        identitas.add(sampel)

        if nama_kelompok not in kelompok:
            raise ValueError(f"Kelompok tidak dikenal: {nama_kelompok}")

        # None mewakili NA, bukan angka nol.
        if nilai is None:
            hilang.append(sampel)
            continue

        if isinstance(nilai, bool) or not isinstance(nilai, (int, float)):
            raise ValueError(f"Nilai bukan angka pada sampel {sampel}.")
        if not isfinite(nilai):
            raise ValueError(f"Nilai tidak hingga pada sampel {sampel}.")

        kelompok[nama_kelompok].append(float(nilai))

    if any(len(nilai) < 2 for nilai in kelompok.values()):
        raise ValueError("Setiap kelompok memerlukan minimal dua pengamatan.")

    return kelompok, hilang


def statistik_deskriptif(data):
    """Hitung ringkasan serta kandidat pencilan berdasarkan pagar 1,5 IQR."""
    q1 = kuantil(data, 0.25)
    q3 = kuantil(data, 0.75)
    iqr = q3 - q1
    batas_bawah = q1 - 1.5 * iqr
    batas_atas = q3 + 1.5 * iqr
    pencilan = [x for x in data if x < batas_bawah or x > batas_atas]

    return {
        "n": len(data),
        "rata_rata": mean(data),
        "median": median(data),
        "sd": stdev(data),  # Simpangan baku sampel menggunakan pembagi n - 1.
        "q1": q1,
        "q3": q3,
        "pencilan": pencilan,
    }


def interval_bootstrap(kontrol, perlakuan, ulangan=5000, seed=2025):
    """CI persentil 95% untuk selisih rata-rata dua kelompok independen."""
    if ulangan < 2:
        raise ValueError("Jumlah ulangan bootstrap minimal dua.")

    rng = Random(seed)
    selisih = []
    for _ in range(ulangan):
        # Ambil ulang dengan pengembalian secara terpisah per kelompok.
        ulang_kontrol = rng.choices(kontrol, k=len(kontrol))
        ulang_perlakuan = rng.choices(perlakuan, k=len(perlakuan))
        selisih.append(mean(ulang_perlakuan) - mean(ulang_kontrol))

    return kuantil(selisih, 0.025), kuantil(selisih, 0.975)


def uji_permutasi_eksak(kontrol, perlakuan):
    """Uji dua sisi dengan semua pembagian label berukuran tetap."""
    gabungan = kontrol + perlakuan
    n_kontrol = len(kontrol)
    n_perlakuan = len(perlakuan)
    jumlah_total = sum(gabungan)
    efek_teramati = mean(perlakuan) - mean(kontrol)
    total_pembagian = comb(len(gabungan), n_perlakuan)

    # Pembatas ini menjaga contoh tetap cepat jika data diubah.
    if total_pembagian > 100_000:
        raise ValueError("Terlalu banyak pembagian untuk demonstrasi eksak.")

    ekstrem = 0
    for indeks in combinations(range(len(gabungan)), n_perlakuan):
        jumlah_perlakuan = sum(gabungan[i] for i in indeks)
        efek_acak = (
            jumlah_perlakuan / n_perlakuan
            - (jumlah_total - jumlah_perlakuan) / n_kontrol
        )
        if abs(efek_acak) >= abs(efek_teramati) - 1e-12:
            ekstrem += 1

    # Tidak memakai koreksi +1 karena seluruh pembagian telah dienumerasi.
    return ekstrem / total_pembagian, ekstrem, total_pembagian


def main():
    # Satu baris = satu sampel biologis independen; bukan ulangan teknis.
    # Nilai adalah ekspresi gen ternormalisasi dalam satuan ilustratif.
    data = [
        {"sampel": "K1", "kelompok": "kontrol", "ekspresi": 8},
        {"sampel": "K2", "kelompok": "kontrol", "ekspresi": 9},
        {"sampel": "K3", "kelompok": "kontrol", "ekspresi": 10},
        {"sampel": "K4", "kelompok": "kontrol", "ekspresi": 10},
        {"sampel": "K5", "kelompok": "kontrol", "ekspresi": 11},
        {"sampel": "K6", "kelompok": "kontrol", "ekspresi": 12},
        {"sampel": "P1", "kelompok": "perlakuan", "ekspresi": 10},
        {"sampel": "P2", "kelompok": "perlakuan", "ekspresi": 11},
        {"sampel": "P3", "kelompok": "perlakuan", "ekspresi": 12},
        {"sampel": "P4", "kelompok": "perlakuan", "ekspresi": 13},
        {"sampel": "P5", "kelompok": "perlakuan", "ekspresi": 14},
        {"sampel": "P6", "kelompok": "perlakuan", "ekspresi": 24},
        {"sampel": "P7", "kelompok": "perlakuan", "ekspresi": None},
    ]

    print("STATISTIK DENGAN R — simulasi konsep dalam Python")
    print("Tidak menjalankan R dan tidak memerlukan paket eksternal.")
    print("Padanan R: data.frame -> list of dict; NA -> None; sd -> stdev.")
    print("Pertanyaan: berapa selisih ekspresi perlakuan terhadap kontrol?\n")

    kelompok, hilang = bersihkan_data(data)
    print("1. Pemeriksaan dan pembersihan")
    print(f"Jumlah baris mentah: {len(data)}; identitas sampel unik.")
    print(f"Pengukuran hilang: {len(hilang)}; sampel: {', '.join(hilang)}.")
    print("Nilai hilang tidak diganti nol; analisis memakai pengukuran tersedia.")
    print("Ini keputusan demonstrasi, bukan bukti bahwa kehilangan data acak.\n")

    print("2. Statistik deskriptif")
    for nama, nilai in kelompok.items():
        ringkas = statistik_deskriptif(nilai)
        print(
            f"{nama.capitalize():10s}: n={ringkas['n']}, "
            f"rata-rata={ringkas['rata_rata']:.2f}, "
            f"median={ringkas['median']:.2f}, SD={ringkas['sd']:.2f}, "
            f"Q1={ringkas['q1']:.2f}, Q3={ringkas['q3']:.2f}"
        )
        print(f"  Kandidat pencilan (pagar 1,5 IQR): {ringkas['pencilan']}")
    print("Kandidat pencilan tetap disertakan; perlu pemeriksaan biologis/teknis.\n")

    kontrol = kelompok["kontrol"]
    perlakuan = kelompok["perlakuan"]
    efek = mean(perlakuan) - mean(kontrol)
    bawah, atas = interval_bootstrap(kontrol, perlakuan)
    p_value, ekstrem, total = uji_permutasi_eksak(kontrol, perlakuan)

    print("3. Estimasi efek dan ketidakpastian")
    print(f"Selisih rata-rata (perlakuan - kontrol): {efek:.2f} satuan.")
    print(f"CI bootstrap persentil 95%: [{bawah:.2f}, {atas:.2f}] satuan.")
    print("Bootstrap: 5.000 ulangan, seed=2025; hasil dapat direproduksi.")
    print("CI ini pendekatan; sampel kecil dan pencilan membatasi keandalannya.\n")

    print("4. Uji permutasi dua sisi")
    print(f"Pembagian label ekstrem: {ekstrem} dari {total}.")
    print(f"p-value eksak: {p_value:.4f}.")
    print(
        "Hipotesis nol: label dapat dipertukarkan antar pengamatan "
        "(distribusi kelompok sama)."
    )
    print("Asumsi: sampel independen dan label dapat dipertukarkan di bawah H0.")
    print("Data berpasangan atau berkelompok memerlukan desain analisis lain.\n")

    print("5. Interpretasi")
    print(
        f"Pada data tersedia, rata-rata perlakuan lebih tinggi {efek:.2f} satuan."
    )
    print("p-value bukan probabilitas H0 benar atau ukuran besarnya efek.")
    print("Nilai p kecil tidak otomatis berarti efek penting secara biologis.")
    print("CI bukan probabilitas 95% bahwa parameter tetap ada di interval ini.")
    print("Pertimbangkan efek, CI, pencilan, data hilang, dan desain bersama-sama.")
    print("Data sintetis ini tidak membuktikan hubungan sebab-akibat.")


if __name__ == "__main__":
    main()
