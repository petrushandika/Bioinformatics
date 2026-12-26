"""Demo bulk RNA-seq: normalisasi, TPM, dan uji diferensial sederhana.

Hanya memakai standard library Python 3.12; seluruh data bersifat sintetis.
Uji permutasi ini untuk pembelajaran, bukan pengganti DESeq2 atau edgeR.
"""

from itertools import combinations, product
from math import exp, log, log2
from statistics import mean, median


# Setiap sampel berasal dari unit biologis independen.
# Setiap batch berisi tiga kontrol dan tiga perlakuan.
SAMPEL = (
    ("K1", "Kontrol", "A"),
    ("K2", "Kontrol", "A"),
    ("K3", "Kontrol", "A"),
    ("K4", "Kontrol", "B"),
    ("K5", "Kontrol", "B"),
    ("K6", "Kontrol", "B"),
    ("P1", "Perlakuan", "A"),
    ("P2", "Perlakuan", "A"),
    ("P3", "Perlakuan", "A"),
    ("P4", "Perlakuan", "B"),
    ("P5", "Perlakuan", "B"),
    ("P6", "Perlakuan", "B"),
)

# Panjang gen ilustratif dalam pasangan basa.
PANJANG_BP = {
    "Stabil_1": 1000,
    "Stabil_2": 1800,
    "Stabil_3": 900,
    "Stabil_4": 2400,
    "Stabil_5": 1500,
    "Stabil_6": 1200,
    "Stabil_7": 2100,
    "Stabil_8": 1600,
    "Respons_A": 1300,
    "Respons_B": 1900,
    "Represi_A": 1100,
    "Represi_B": 2200,
    "Sangat_rendah": 800,
}

# Matriks hitungan fragmen mentah; urutan kolom mengikuti SAMPEL.
HITUNGAN = {
    "Stabil_1": (101, 93, 112, 117, 106, 125, 98, 109, 96, 123, 111, 119),
    "Stabil_2": (205, 181, 219, 239, 211, 246, 194, 224, 188, 244, 218, 232),
    "Stabil_3": (312, 277, 326, 351, 321, 363, 291, 338, 282, 358, 335, 349),
    "Stabil_4": (414, 365, 447, 473, 428, 491, 389, 443, 382, 481, 449, 468),
    "Stabil_5": (155, 141, 163, 181, 161, 187, 147, 169, 143, 184, 167, 178),
    "Stabil_6": (257, 229, 279, 298, 264, 307, 246, 281, 238, 304, 276, 291),
    "Stabil_7": (359, 322, 391, 417, 374, 433, 341, 395, 332, 424, 386, 410),
    "Stabil_8": (184, 162, 198, 214, 191, 222, 174, 203, 168, 219, 199, 208),
    "Respons_A": (42, 35, 47, 49, 44, 51, 170, 205, 164, 216, 191, 208),
    "Respons_B": (64, 51, 68, 73, 61, 77, 195, 231, 183, 254, 218, 241),
    "Represi_A": (211, 178, 225, 248, 216, 251, 49, 58, 46, 63, 53, 60),
    "Represi_B": (156, 132, 171, 181, 164, 188, 47, 56, 43, 61, 51, 57),
    "Sangat_rendah": (0, 1, 0, 2, 0, 1, 0, 0, 1, 0, 2, 0),
}


def validasi_data():
    """Pastikan dimensi, metadata, dan nilai hitungan konsisten."""
    if set(HITUNGAN) != set(PANJANG_BP):
        raise ValueError("Nama gen pada hitungan dan panjang harus sama.")

    if len({nama for nama, _, _ in SAMPEL}) != len(SAMPEL):
        raise ValueError("Identitas sampel harus unik.")

    for gen, baris in HITUNGAN.items():
        if len(baris) != len(SAMPEL):
            raise ValueError(f"Jumlah kolom salah untuk {gen}.")
        if any(type(x) is not int or x < 0 for x in baris):
            raise ValueError("Hitungan harus berupa bilangan bulat nonnegatif.")
        if PANJANG_BP[gen] <= 0:
            raise ValueError("Panjang gen harus positif.")


def faktor_ukuran_median_rasio(matriks):
    """Estimasi skala pustaka dengan median rasio terhadap rerata geometrik.

    Gen yang memiliki nol dilewati pada estimator sederhana ini.
    Asumsi penting: mayoritas gen tidak berubah atau perubahan cukup seimbang.
    """
    rasio = [[] for _ in SAMPEL]
    for baris in matriks.values():
        if any(x == 0 for x in baris):
            continue
        rerata_geometrik = exp(mean(log(x) for x in baris))
        for i, x in enumerate(baris):
            rasio[i].append(x / rerata_geometrik)

    if any(not kolom for kolom in rasio):
        raise ValueError("Tidak cukup gen positif untuk normalisasi.")

    faktor = [median(kolom) for kolom in rasio]
    pusat = exp(mean(log(x) for x in faktor))
    return [x / pusat for x in faktor]


def hitung_tpm(matriks):
    """TPM ilustratif: hitungan/panjang kb, lalu jumlah per sampel = sejuta.

    Panjang gen tetap di sini menyederhanakan panjang efektif transkrip
    dan kompleksitas isoform pada analisis RNA-seq sebenarnya.
    """
    rpk = {
        gen: [x / (PANJANG_BP[gen] / 1000) for x in baris]
        for gen, baris in matriks.items()
    }
    total_rpk = [sum(baris[i] for baris in rpk.values()) for i in range(len(SAMPEL))]
    return {
        gen: [
            nilai / total_rpk[i] * 1_000_000 if total_rpk[i] else 0.0
            for i, nilai in enumerate(baris)
        ]
        for gen, baris in rpk.items()
    }


def susunan_permutasi_dalam_batch():
    """Enumerasi semua pelabelan dengan jumlah perlakuan tetap per batch."""
    pilihan_per_batch = []
    for batch in sorted({s[2] for s in SAMPEL}):
        indeks = [i for i, s in enumerate(SAMPEL) if s[2] == batch]
        jumlah_perlakuan = sum(SAMPEL[i][1] == "Perlakuan" for i in indeks)
        pilihan_per_batch.append(list(combinations(indeks, jumlah_perlakuan)))

    return [
        tuple(i for kelompok in gabungan for i in kelompok)
        for gabungan in product(*pilihan_per_batch)
    ]


def statistik_selisih(nilai, indeks_perlakuan):
    """Selisih rerata nilai log antara perlakuan dan kontrol."""
    n_perlakuan = len(indeks_perlakuan)
    total_perlakuan = sum(nilai[i] for i in indeks_perlakuan)
    total_kontrol = sum(nilai) - total_perlakuan
    return (
        total_perlakuan / n_perlakuan
        - total_kontrol / (len(nilai) - n_perlakuan)
    )


def p_permutasi_dua_sisi(nilai, susunan):
    """P exact melalui enumerasi lengkap, termasuk pelabelan teramati."""
    teramati = tuple(
        i for i, s in enumerate(SAMPEL) if s[1] == "Perlakuan"
    )
    ambang = abs(statistik_selisih(nilai, teramati))
    ekstrem = sum(
        abs(statistik_selisih(nilai, indeks)) >= ambang - 1e-12
        for indeks in susunan
    )
    return ekstrem / len(susunan)


def koreksi_benjamini_hochberg(p_values):
    """Adjusted p-value BH dengan monotonisitas dari peringkat terbesar."""
    urutan = sorted(p_values, key=p_values.get)
    jumlah_uji = len(urutan)
    hasil = {}
    batas = 1.0
    for peringkat in range(jumlah_uji, 0, -1):
        gen = urutan[peringkat - 1]
        batas = min(batas, p_values[gen] * jumlah_uji / peringkat)
        hasil[gen] = batas
    return hasil


def main():
    validasi_data()
    print("BULK RNA-seq — DEMO DATA SINTETIS")
    print("Alur: desain -> FASTQ/QC -> pemetaan/kuantifikasi -> hitungan")
    print("      -> normalisasi -> pengujian -> interpretasi biologis")
    print("Demo dimulai dari matriks hitungan, bukan pembacaan FASTQ.")
    print("Referensi genom dan anotasi harus kompatibel pada data nyata.\n")

    faktor = faktor_ukuran_median_rasio(HITUNGAN)
    normal = {
        gen: [x / faktor[i] for i, x in enumerate(baris)]
        for gen, baris in HITUNGAN.items()
    }
    tpm = hitung_tpm(HITUNGAN)

    print("1. Metadata dan QC sederhana")
    print(f"{'Sampel':<8} {'Kondisi':<11} {'Batch':<6} {'Total*':>8} "
          f"{'Gen>0':>6} {'Faktor':>8}")
    for i, (nama, kondisi, batch) in enumerate(SAMPEL):
        total = sum(baris[i] for baris in HITUNGAN.values())
        terdeteksi = sum(baris[i] > 0 for baris in HITUNGAN.values())
        print(f"{nama:<8} {kondisi:<11} {batch:<6} {total:>8} "
              f"{terdeteksi:>6} {faktor[i]:>8.3f}")
    print("*Total hanya untuk panel gen sintetis, bukan seluruh pustaka.")
    print("Setiap batch seimbang; replikasi teknis tidak mengganti replikasi biologis.")
    print("QC nyata juga memeriksa kualitas basa, adaptor, dan kontaminasi.\n")

    print("2. Hitungan, normalisasi, dan TPM: contoh sampel K1")
    print(f"{'Gen':<16} {'Mentah':>7} {'Normal':>9} {'TPM':>11}")
    for gen in ("Stabil_1", "Stabil_2", "Respons_A"):
        print(f"{gen:<16} {HITUNGAN[gen][0]:>7} "
              f"{normal[gen][0]:>9.2f} {tpm[gen][0]:>11.2f}")
    print(f"Jumlah TPM K1: {sum(baris[0] for baris in tpm.values()):,.0f}")
    print("TPM menyesuaikan panjang dan komposisi; bukan input uji pada demo ini.")
    print("Normalisasi median-rasio menyesuaikan skala, bukan panjang gen.\n")

    # Filter ditetapkan tanpa memakai label kondisi atau hasil pengujian.
    lolos = [
        gen for gen, baris in HITUNGAN.items()
        if sum(x >= 10 for x in baris) >= 6
    ]
    susunan = susunan_permutasi_dalam_batch()
    kontrol = [i for i, s in enumerate(SAMPEL) if s[1] == "Kontrol"]
    perlakuan = [i for i, s in enumerate(SAMPEL) if s[1] == "Perlakuan"]

    p_values = {}
    efek = {}
    for gen in lolos:
        nilai = normal[gen]
        # Pseudocount mencegah log(0), tetapi memengaruhi gen berhitungan kecil.
        log_nilai = [log2(x + 0.5) for x in nilai]
        p_values[gen] = p_permutasi_dua_sisi(log_nilai, susunan)
        efek[gen] = log2(
            (mean(nilai[i] for i in perlakuan) + 0.5)
            / (mean(nilai[i] for i in kontrol) + 0.5)
        )

    adjusted = koreksi_benjamini_hochberg(p_values)
    print("3. Ekspresi diferensial")
    print(f"Filter: >=10 fragmen pada >=6 sampel; {len(lolos)} gen diuji.")
    print(f"Uji dua sisi: {len(susunan)} permutasi label di dalam batch.")
    print("Statistik uji: selisih rerata log2(hitungan normal + 0,5).")
    print("log2FC tabel: log2 rasio rerata hitungan normal dengan pseudocount.")
    print(f"{'Gen':<16} {'log2FC':>8} {'p-value':>10} {'BH adj.p':>10} {'Ringkasan':>12}")
    for gen in sorted(lolos, key=lambda g: (adjusted[g], -abs(efek[g]))):
        lolos_ambang = adjusted[gen] <= 0.05 and abs(efek[gen]) >= 1
        label = ("Naik" if efek[gen] > 0 else "Turun") if lolos_ambang else "-"
        print(f"{gen:<16} {efek[gen]:>8.3f} {p_values[gen]:>10.4f} "
              f"{adjusted[gen]:>10.4f} {label:>12}")

    print("\n4. Interpretasi dan batasan")
    print("- Naik/turun: BH adjusted p <=0,05 DAN |log2FC| >=1.")
    print("- log2FC +1 berarti sekitar 2 kali; -1 berarti sekitar setengah.")
    print("- p-value bukan peluang bahwa hipotesis nol benar.")
    print("- BH mengendalikan FDR di antara penolakan, dengan asumsi yang sesuai;")
    print("  adjusted p bukan peluang bahwa satu gen tertentu adalah positif palsu.")
    print("- Uji permutasi memerlukan pertukaran label yang sah dalam tiap batch.")
    print("  Faktor normalisasi dianggap tetap; demo ini bukan model lengkap RNA-seq.")
    print("- Analisis baku memodelkan hitungan dengan binomial negatif:")
    print("  Var(Y) = mu + alpha * mu^2, dengan offset skala pustaka,")
    print("  dispersi biologis, serta kovariat kondisi/batch/donor yang relevan.")
    print("- Faktor ukuran bukan koreksi batch. Perancuan total kondisi-batch")
    print("  tidak dapat diperbaiki hanya dengan normalisasi.")
    print("- RNA-seq mengukur kelimpahan relatif; perubahan komposisi sel dapat")
    print("  menyerupai perubahan ekspresi. Hasil panel kecil ini hanya ilustrasi.")
    print("- Hasil tidak signifikan bukan bukti tidak ada efek; pertimbangkan")
    print("  variasi biologis, ukuran sampel, ketidakpastian, dan validasi lanjutan.")


if __name__ == "__main__":
    main()
