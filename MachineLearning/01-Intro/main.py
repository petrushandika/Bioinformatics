"""Pengenalan Machine Learning untuk Bioinformatika.

Kategori: MachineLearning
Hanya menggunakan standard library Python 3.12.
Data sintetis: tidak boleh digunakan untuk menyimpulkan fungsi biologis nyata.
"""

from collections import Counter
from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class Sampel:
    nama: str
    keluarga: str
    dna: str
    label: int


NAMA_KELAS = {0: "fenotipe A", 1: "fenotipe B"}
NAMA_FITUR = ("proporsi GC", "frekuensi CG", "panjang DNA")


def buat_data():
    """Varian dalam satu keluarga sengaja mirip dan harus tetap satu partisi."""
    return [
        Sampel("A1", "A", "ATATTAATATTAATATTAAT", 0),
        Sampel("A2", "A", "ATATTAATATTAATATTAAA", 0),
        Sampel("B1", "B", "AATATATTAACATATTAATA", 0),
        Sampel("B2", "B", "AATATATTAACATATTAATT", 0),
        Sampel("C1", "C", "TTAATATGATTAATATATTA", 0),
        Sampel("C2", "C", "TTAATATGATTAATATATTT", 0),
        Sampel("D1", "D", "GCGCCGCGGCGCCGCGGCGC", 1),
        Sampel("D2", "D", "GCGCCGCGGCGCCGCGGCGA", 1),
        Sampel("E1", "E", "CCGCGGCCGACCGCGGCCGC", 1),
        Sampel("E2", "E", "CCGCGGCCGACCGCGGCCGT", 1),
        Sampel("F1", "F", "GGCCGCGTCGGCCGCGCCGG", 1),
        Sampel("F2", "F", "GGCCGCGTCGGCCGCGCCGA", 1),
        Sampel("G1", "G", "TATTAACATATTAATTAATA", 0),
        Sampel("G2", "G", "TATTAACATATTAATTAATT", 0),
        Sampel("H1", "H", "CGGCGCCAGGCGCCGCGGCC", 1),
        Sampel("H2", "H", "CGGCGCCAGGCGCCGCGGCT", 1),
    ]


def ekstrak_fitur(dna):
    """Hitung fitur numerik; dinukleotida dihitung dengan jendela bertumpang tindih."""
    if not dna or set(dna) - set("ACGT"):
        raise ValueError("DNA harus tidak kosong dan hanya berisi A, C, G, T.")

    panjang = len(dna)
    gc = (dna.count("G") + dna.count("C")) / panjang
    jumlah_cg = sum(
        dna[i:i + 2] == "CG" for i in range(panjang - 1)
    )
    frekuensi_cg = jumlah_cg / max(1, panjang - 1)
    return (gc, frekuensi_cg, float(panjang))


def pelajari_skala(matriks):
    """Rata-rata dan simpangan baku dipelajari HANYA dari data latih."""
    kolom = list(zip(*matriks))
    rata_rata = tuple(sum(nilai) / len(nilai) for nilai in kolom)
    simpangan = tuple(
        sqrt(sum((x - mean) ** 2 for x in nilai) / len(nilai)) or 1.0
        for nilai, mean in zip(kolom, rata_rata)
    )
    # Kolom konstan memakai pembagi 1 agar tidak terjadi pembagian dengan nol.
    return rata_rata, simpangan


def standardisasi(fitur, rata_rata, simpangan):
    return tuple(
        (x - mean) / std
        for x, mean, std in zip(fitur, rata_rata, simpangan)
    )


def prediksi_knn(fitur, x_latih, y_latih, k):
    """k-NN menyimpan contoh latih dan memilih kelas mayoritas tetangga terdekat."""
    if not 1 <= k <= len(x_latih):
        raise ValueError("k harus berada antara 1 dan jumlah sampel latih.")

    jarak = [
        (sum((a - b) ** 2 for a, b in zip(fitur, contoh)), indeks)
        for indeks, contoh in enumerate(x_latih)
    ]
    terdekat = sorted(jarak)[:k]
    suara = Counter(y_latih[indeks] for _, indeks in terdekat)
    # Jika seri, pilih kode kelas terkecil secara deterministik.
    return min(suara, key=lambda kelas: (-suara[kelas], kelas))


def evaluasi(y_asli, y_prediksi):
    """Kelas positif adalah fenotipe B (kode 1)."""
    tp = sum(a == 1 and p == 1 for a, p in zip(y_asli, y_prediksi))
    tn = sum(a == 0 and p == 0 for a, p in zip(y_asli, y_prediksi))
    fp = sum(a == 0 and p == 1 for a, p in zip(y_asli, y_prediksi))
    fn = sum(a == 1 and p == 0 for a, p in zip(y_asli, y_prediksi))

    def bagi(pembilang, penyebut):
        return pembilang / penyebut if penyebut else None

    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "Akurasi": bagi(tp + tn, len(y_asli)),
        "Precision": bagi(tp, tp + fp),
        "Recall": bagi(tp, tp + fn),
        "F1": bagi(2 * tp, 2 * tp + fp + fn),
    }


def main():
    print("=== Pengenalan Machine Learning untuk Bioinformatika ===")
    print("Kategori: MachineLearning | Model: klasifikasi k-NN\n")
    print("Supervised: klasifikasi memprediksi kategori; regresi memprediksi angka.")
    print("Unsupervised: mencari struktur tanpa label, misalnya clustering.")
    print("Cluster belum tentu kelompok biologis: pengaruh batch perlu diperiksa.\n")

    data = buat_data()
    # Pembagian ditetapkan sebelum pelatihan, bukan dipilih berdasarkan skor uji.
    keluarga_uji = {"G", "H"}
    latih = [s for s in data if s.keluarga not in keluarga_uji]
    uji = [s for s in data if s.keluarga in keluarga_uji]
    assert not ({s.keluarga for s in latih} & {s.keluarga for s in uji})

    print("DATA SINTETIS: label fenotipe A/B ditetapkan untuk demonstrasi.")
    print("Fenotipe B sengaja dibuat berkorelasi dengan kandungan GC tinggi.")
    print("Ini bukan bukti bahwa GC menyebabkan fenotipe tertentu.")
    print(f"Latih: {len(latih)} sekuens; uji: {len(uji)} sekuens.")
    print("Keluarga uji: G dan H; tidak ada keluarga yang melintasi partisi.")
    print("Pembagian per keluarga mengurangi kebocoran akibat kerabat dekat.")
    print("Pada data nyata, kelompok homologi perlu ditentukan secara layak.\n")

    fitur_latih = [ekstrak_fitur(s.dna) for s in latih]
    fitur_uji = [ekstrak_fitur(s.dna) for s in uji]
    rata_rata, simpangan = pelajari_skala(fitur_latih)
    x_latih = [
        standardisasi(f, rata_rata, simpangan) for f in fitur_latih
    ]
    x_uji = [standardisasi(f, rata_rata, simpangan) for f in fitur_uji]
    y_latih = [s.label for s in latih]

    print("FITUR DAN PELATIHAN")
    print(f"Matriks X latih: {len(x_latih)} sampel x {len(NAMA_FITUR)} fitur.")
    for nama, mean, std in zip(NAMA_FITUR, rata_rata, simpangan):
        print(f"  {nama:<15}: rata-rata latih={mean:.3f}, pembagi={std:.3f}")
    print("Skala data uji memakai statistik latih, bukan dihitung ulang.")
    k = 3
    print(f"k={k} adalah hyperparameter yang ditetapkan sebelum melihat hasil uji.")
    print("k-NN tidak mengoptimalkan bobot; model menyimpan contoh latih.\n")

    prediksi = [prediksi_knn(f, x_latih, y_latih, k) for f in x_uji]
    print("PREDIKSI DATA UJI")
    for sampel, fitur, pred in zip(uji, fitur_uji, prediksi):
        print(
            f"  {sampel.nama}: GC={fitur[0]:.2f}, CG={fitur[1]:.2f}, "
            f"panjang={int(fitur[2])}; asli={NAMA_KELAS[sampel.label]}, "
            f"prediksi={NAMA_KELAS[pred]}"
        )

    hasil = evaluasi([s.label for s in uji], prediksi)
    print("\nEVALUASI: positif = fenotipe B")
    print(
        f"  TP={hasil['TP']}, TN={hasil['TN']}, "
        f"FP={hasil['FP']}, FN={hasil['FN']}"
    )
    for nama in ("Akurasi", "Precision", "Recall", "F1"):
        nilai = hasil[nama]
        teks = f"{nilai:.3f}" if nilai is not None else "tidak terdefinisi"
        print(f"  {nama:<9}: {teks}")

    hitungan = Counter(y_latih)
    mayoritas = min(hitungan, key=lambda kelas: (-hitungan[kelas], kelas))
    akurasi_baseline = sum(s.label == mayoritas for s in uji) / len(uji)
    print(f"  Baseline kelas mayoritas latih: akurasi={akurasi_baseline:.3f}")

    print("\nINTERPRETASI KRITIS")
    print("- Precision: dari prediksi B, berapa yang benar-benar B?")
    print("- Recall: dari seluruh B, berapa yang berhasil ditemukan?")
    print("- Jika melewatkan kasus penting berisiko, perhatikan recall dan FN.")
    print("- Akurasi saja dapat menyesatkan ketika kelas tidak seimbang.")
    print("- Skor tinggi di data kecil buatan bukan bukti generalisasi biologis.")
    print("- Overfitting: cocok pada latih, tetapi gagal pada sampel baru.")
    print("- Pilih fitur/k lewat validasi berkelompok di dalam data latih.")
    print("- Jangan gunakan data uji untuk memilih model atau normalisasi.")
    print("- Komposisi mengabaikan urutan rinci; motif berbeda bisa tampak sama.")
    print("- Konfirmasi dengan data independen dan eksperimen biologis.")


if __name__ == "__main__":
    main()
