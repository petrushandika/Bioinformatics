"""Demo metagenomik sederhana; hanya memakai standard library Python 3.12."""

from collections import Counter
from math import exp, log


# Semua referensi dan data baca berikut bersifat sintetis.
# Label ini bukan identifikasi organisme atau gen yang sesungguhnya.
REFERENSI = {
    "Takson_A": "ATGCCGTAGCTAACGTTACCGGAT",
    "Takson_B": "CGTATTCGAGGCTTACAGGCTAAC",
    "Takson_C": "TTAACCGGTCATGACCTGATCGTA",
    "Takson_D": "GGCATATACCTTCGGAATCGCTAG",
}

# Pengulangan baca mensimulasikan hitungan, bukan replikasi biologis.
SAMPEL = {
    "Usus_1": (
        ["ATGCCGTAGCTA"] * 8
        + ["CGTATTCGAGGC"] * 4
        + ["TTAACCGGTCAT"] * 2
        + ["GGCATATACCTT"]
        + ["AAAAAAAAAAAA", "ATGCNNNNNNNN", "ATGC"]
    ),
    "Usus_2": (
        ["ATGCCGTAGCTA"] * 3
        + ["CGTATTCGAGGC"] * 8
        + ["TTAACCGGTCAT"] * 5
        + ["GGCATATACCTT"]
        + ["AAAAAAAAAAAA"]
    ),
    "Kontrol_negatif": ["GGCATATACCTT"] * 3 + ["AAAAAAAAAAAA"],
}


def komplemen_balik(sekuens):
    """Kembalikan DNA komplemen balik untuk memeriksa kedua orientasi."""
    return sekuens.translate(str.maketrans("ACGT", "TGCA"))[::-1]


def lolos_qc(baca, panjang_minimum=12):
    """QC minimal: panjang dan alfabet DNA; bukan QC skor kualitas basa."""
    return len(baca) >= panjang_minimum and set(baca) <= set("ACGT")


def klasifikasi_baca(baca, referensi):
    """Pencocokan substring eksak, bukan algoritme klasifikasi produksi."""
    orientasi = (baca, komplemen_balik(baca))
    kandidat = [
        takson
        for takson, sekuens in referensi.items()
        if any(arah in sekuens for arah in orientasi)
    ]
    if not kandidat:
        return "Tidak_terklasifikasi"
    if len(kandidat) > 1:
        return "Ambigu"
    return kandidat[0]


def profilkan(daftar_baca, referensi):
    """Pisahkan hasil QC, baca terklasifikasi, ambigu, dan tak dikenal."""
    hitungan = Counter({takson: 0 for takson in referensi})
    statistik = Counter({
        "total": len(daftar_baca),
        "gagal_qc": 0,
        "lolos_qc": 0,
        "Ambigu": 0,
        "Tidak_terklasifikasi": 0,
    })
    for baca in daftar_baca:
        baca = baca.upper()
        if not lolos_qc(baca):
            statistik["gagal_qc"] += 1
            continue
        statistik["lolos_qc"] += 1
        label = klasifikasi_baca(baca, referensi)
        if label in referensi:
            hitungan[label] += 1
        else:
            statistik[label] += 1
    return hitungan, statistik


def diversitas_alfa(hitungan):
    """Richness, Shannon (log natural), dan Simpson 1 - sum(p_i^2)."""
    total = sum(hitungan.values())
    if total == 0:
        return None
    proporsi = [nilai / total for nilai in hitungan.values() if nilai > 0]
    shannon = -sum(p * log(p) for p in proporsi)
    return {
        "richness": len(proporsi),
        "shannon": shannon,
        "simpson": 1 - sum(p * p for p in proporsi),
        "efektif_shannon": exp(shannon),
    }


def bray_curtis_proporsi(profil_a, profil_b):
    """Bray-Curtis atas proporsi; None bila salah satu profil kosong."""
    total_a = sum(profil_a.values())
    total_b = sum(profil_b.values())
    if total_a == 0 or total_b == 0:
        return None
    taksa = set(profil_a) | set(profil_b)
    a = {t: profil_a.get(t, 0) / total_a for t in taksa}
    b = {t: profil_b.get(t, 0) / total_b for t in taksa}
    return sum(abs(a[t] - b[t]) for t in taksa) / sum(
        a[t] + b[t] for t in taksa
    )


def cetak_profil(nama, hitungan, statistik):
    """Tampilkan penyebut proporsi agar interpretasi tidak menyesatkan."""
    total = sum(hitungan.values())
    print(f"\n{nama}")
    print(
        f"  Baca masuk={statistik['total']}; "
        f"gagal QC={statistik['gagal_qc']}; "
        f"lolos QC={statistik['lolos_qc']}"
    )
    print(
        f"  Terklasifikasi unik={total}; ambigu={statistik['Ambigu']}; "
        f"tidak terklasifikasi={statistik['Tidak_terklasifikasi']}"
    )
    print("  Proporsi berikut hanya memakai baca terklasifikasi unik:")
    for takson, jumlah in hitungan.items():
        persentase = 100 * jumlah / total if total else 0.0
        print(f"    {takson}: {jumlah:2d} baca ({persentase:5.1f}%)")
    alfa = diversitas_alfa(hitungan)
    if alfa is None:
        print("  Diversitas alfa tidak terdefinisi: profil kosong.")
    else:
        print(
            f"  Richness={alfa['richness']}; "
            f"Shannon={alfa['shannon']:.3f}; "
            f"Simpson (1-D)={alfa['simpson']:.3f}"
        )
        print(
            "  Jumlah taksa efektif berdasarkan Shannon="
            f"{alfa['efektif_shannon']:.2f}"
        )


def main():
    print("METAGENOMIK & ANALISIS MIKROBIOMA — DATA SINTETIS")
    print("=" * 61)
    print("Mikrobiota: komunitas mikroorganisme.")
    print("Metagenom: kumpulan materi genetik komunitas.")
    print("Mikrobioma: mikroorganisme, materi genetik, dan konteks lingkungan.")
    print("\nMemilih pendekatan:")
    print("- Amplicon 16S/ITS: survei komposisi; bias primer/salinan gen.")
    print("- Shotgun DNA: profil taksonomi dan potensi fungsi yang dikodekan.")
    print("- Metatranskriptomik RNA: transkripsi, bukan laju metabolisme.")
    print("\nDemo: QC sederhana -> pencocokan referensi -> profil -> diversitas.")
    print("Referensi buatan; pencocokan eksak tidak memodelkan galat sekuensing.")

    hasil = {}
    for nama, baca in SAMPEL.items():
        hitungan, statistik = profilkan(baca, REFERENSI)
        hasil[nama] = hitungan
        # Pemeriksaan konsistensi jumlah baca, bukan uji biologis.
        assert statistik["total"] == statistik["gagal_qc"] + statistik["lolos_qc"]
        assert statistik["lolos_qc"] == (
            sum(hitungan.values())
            + statistik["Ambigu"]
            + statistik["Tidak_terklasifikasi"]
        )
        cetak_profil(nama, hitungan, statistik)

    jarak = bray_curtis_proporsi(hasil["Usus_1"], hasil["Usus_2"])
    print("\nDIVERSITAS BETA")
    if jarak is None:
        print("Bray-Curtis tidak terdefinisi karena ada profil kosong.")
    else:
        print(f"Bray-Curtis proporsi Usus_1 vs Usus_2 = {jarak:.3f}")
        print("Rentang 0–1: 0 = profil sama; 1 = tanpa taksa bersama.")
    print("Ini jarak deskriptif, bukan bukti perbedaan kelompok signifikan.")

    print("\nKONTROL NEGATIF")
    kandidat = [
        takson
        for takson, jumlah in hasil["Kontrol_negatif"].items()
        if jumlah > 0
    ]
    print("Taksa terdeteksi pada kontrol: " + ", ".join(kandidat))
    print("Tandai untuk investigasi; jangan otomatis hapus atau kurangi hitungan.")
    print("Periksa biomassa, prevalensi antar-kontrol, batch, dan data kuantitatif.")

    print("\nSIFAT KOMPOSISIONAL")
    print("Contoh terpisah dengan kelimpahan absolut hipotetis:")
    awal = {"A": 10, "B": 10}
    akhir = {"A": 10, "B": 30}
    for label, komposisi in (("Awal", awal), ("Akhir", akhir)):
        proporsi_a = komposisi["A"] / sum(komposisi.values())
        print(f"  {label}: {komposisi}, proporsi A={proporsi_a:.0%}")
    print("A tetap 10, tetapi proporsinya turun karena B bertambah.")
    print("Hitungan baca sendiri bukan pengukuran kelimpahan absolut.")

    print("\nINTERPRETASI DAN LANGKAH LANJUT")
    print("- Gunakan replikasi biologis; dua sampel demo tidak cukup untuk inferensi.")
    print("- Seimbangkan batch; catat diet, antibiotik, waktu, dan identitas individu.")
    print("- Data berulang dari individu yang sama tidak saling independen.")
    print("- QC nyata juga menilai kualitas basa, adaptor, dan baca inang.")
    print("- Analisis diferensial perlu model sesuai desain dan komposisionalitas.")
    print("- Untuk banyak hipotesis, kendalikan FDR, misalnya Benjamini-Hochberg.")
    print("- Shotgun dapat dilanjutkan ke perakitan, binning, dan anotasi gen.")
    print("- Evaluasi kelengkapan/kontaminasi bin serta ketidakpastian anotasi.")
    print("- Potensi fungsi dari DNA tidak membuktikan ekspresi atau aktivitas.")
    print("- Demo ini tidak merakit genom, menganotasi gen, atau menguji hipotesis.")


if __name__ == "__main__":
    main()
