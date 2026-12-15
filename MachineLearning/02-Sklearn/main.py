"""main.py: alur ala scikit-learn untuk klasifikasi morfologi sel.

Hanya memakai standard library Python 3.12.
StandardScaler, regresi logistik, dan Pipeline di bawah merupakan implementasi
edukatif sederhana, BUKAN komponen asli pustaka scikit-learn.
"""

from math import exp, sqrt
from statistics import mean


FITUR = ("luas sel (um²)", "kebulatan (0–1)", "intensitas (a.u.)")

# Data sintetis: donor, kelas donor, dan dua pengukuran sel.
# Kelas 0 = kontrol; kelas 1 = perlakuan.
# Sel dari donor yang sama tidak dianggap sampel biologis independen.
DATA = (
    ("D01", 0, ((92, 0.88, 42), (98, 0.85, 45))),
    ("D02", 1, ((132, 0.65, 68), (139, 0.61, 73))),
    ("D03", 0, ((105, 0.81, 49), (111, 0.78, 52))),
    ("D04", 1, ((145, 0.58, 78), (151, 0.55, 82))),
    ("D05", 0, ((99, 0.86, 44), (103, 0.83, 48))),
    ("D06", 1, ((124, 0.71, 61), (130, 0.68, 65))),
    ("D07", 0, ((114, 0.77, 55), (119, 0.74, 58))),
    ("D08", 1, ((138, 0.63, 72), (143, 0.60, 76))),
    ("D09", 0, ((101, 0.84, 47), (108, 0.80, 51))),
    ("D10", 1, ((136, 0.64, 70), (142, 0.60, 75))),
    ("D11", 0, ((120, 0.73, 59), (126, 0.70, 63))),
    ("D12", 1, ((118, 0.76, 56), (123, 0.72, 60))),
)


def buat_matriks():
    """Bentuk X, y, dan penanda donor tanpa menjadikan ID sebagai fitur."""
    X, y, kelompok = [], [], []
    for donor, kelas, sel_sel in DATA:
        for pengukuran in sel_sel:
            X.append(list(pengukuran))
            y.append(kelas)
            kelompok.append(donor)
    return X, y, kelompok


def ambil(data, indeks):
    return [data[i] for i in indeks]


class StandardScaler:
    """Standardisasi memakai parameter yang dipelajari saat fit saja."""

    def fit(self, X):
        self.rerata_ = [mean(kolom) for kolom in zip(*X)]
        self.skala_ = [
            sqrt(mean((baris[j] - pusat) ** 2 for baris in X)) or 1.0
            for j, pusat in enumerate(self.rerata_)
        ]
        return self

    def transform(self, X):
        return [
            [
                (nilai - pusat) / skala
                for nilai, pusat, skala in zip(
                    baris, self.rerata_, self.skala_
                )
            ]
            for baris in X
        ]


def sigmoid(nilai):
    """Bentuk stabil secara numerik untuk probabilitas kelas 1."""
    if nilai >= 0:
        return 1.0 / (1.0 + exp(-nilai))
    eksponen = exp(nilai)
    return eksponen / (1.0 + eksponen)


class RegresiLogistik:
    """Optimasi loss logistik rata-rata + (alpha / 2) * ||bobot||²."""

    def __init__(self, alpha=0.1, laju=0.15, iterasi=500):
        self.alpha = alpha
        self.laju = laju
        self.iterasi = iterasi

    def fit(self, X, y):
        self.bobot_ = [0.0] * len(X[0])
        self.bias_ = 0.0

        for _ in range(self.iterasi):
            galat = [
                self.probabilitas_satu(baris) - target
                for baris, target in zip(X, y)
            ]
            gradien = [
                mean(e * baris[j] for e, baris in zip(galat, X))
                + self.alpha * bobot
                for j, bobot in enumerate(self.bobot_)
            ]
            self.bobot_ = [
                bobot - self.laju * grad
                for bobot, grad in zip(self.bobot_, gradien)
            ]
            # Intersep tidak diberi penalti.
            self.bias_ -= self.laju * mean(galat)
        return self

    def probabilitas_satu(self, baris):
        skor = self.bias_ + sum(
            bobot * nilai for bobot, nilai in zip(self.bobot_, baris)
        )
        return sigmoid(skor)

    def predict_proba(self, X):
        hasil = []
        for baris in X:
            p = self.probabilitas_satu(baris)
            hasil.append([1.0 - p, p])
        return hasil

    def predict(self, X):
        return [int(p[1] >= 0.5) for p in self.predict_proba(X)]


class Pipeline:
    """Satukan prapemrosesan dan model agar batas data latih jelas."""

    def __init__(self, alpha):
        self.scaler = StandardScaler()
        self.model = RegresiLogistik(alpha=alpha)

    def fit(self, X, y):
        self.scaler.fit(X)
        self.model.fit(self.scaler.transform(X), y)
        return self

    def predict_proba(self, X):
        return self.model.predict_proba(self.scaler.transform(X))

    def predict(self, X):
        return self.model.predict(self.scaler.transform(X))


def ringkas_per_donor(probabilitas, y, kelompok):
    """Rata-ratakan probabilitas sel agar evaluasi memakai unit donor."""
    kumpulan = {}
    for peluang, target, donor in zip(probabilitas, y, kelompok):
        if donor not in kumpulan:
            kumpulan[donor] = {"target": target, "peluang": []}
        assert kumpulan[donor]["target"] == target
        kumpulan[donor]["peluang"].append(peluang[1])

    return [
        (donor, isi["target"], mean(isi["peluang"]))
        for donor, isi in sorted(kumpulan.items())
    ]


def metrik(y, prediksi):
    """Balanced accuracy = rata-rata recall kelas 0 dan kelas 1."""
    tn = sum(a == 0 and b == 0 for a, b in zip(y, prediksi))
    fp = sum(a == 0 and b == 1 for a, b in zip(y, prediksi))
    fn = sum(a == 1 and b == 0 for a, b in zip(y, prediksi))
    tp = sum(a == 1 and b == 1 for a, b in zip(y, prediksi))
    if not (tn + fp and tp + fn):
        raise ValueError("Evaluasi ini membutuhkan kedua kelas.")
    akurasi = (tn + tp) / len(y)
    seimbang = ((tn / (tn + fp)) + (tp / (tp + fn))) / 2
    return akurasi, seimbang, ((tn, fp), (fn, tp))


def evaluasi_donor(pipeline, X, y, kelompok):
    ringkasan = ringkas_per_donor(pipeline.predict_proba(X), y, kelompok)
    target = [baris[1] for baris in ringkasan]
    prediksi = [int(baris[2] >= 0.5) for baris in ringkasan]
    return ringkasan, metrik(target, prediksi)


def main():
    X, y, kelompok = buat_matriks()
    print("SCIKIT-LEARN UNTUK ANALISIS BIOLOGIS — simulasi standard library")
    print("Tidak mengimpor sklearn; ini implementasi edukatif antarmukanya.")
    print("Pertanyaan: dapatkah morfologi sel memprediksi kelas donor baru?")
    print(f"X: {len(X)} sel × {len(FITUR)} fitur; y: kelas 0/1.")
    print("Fitur:", ", ".join(FITUR))
    print("Data sintetis; dua sel per donor, total 12 donor independen.\n")

    # Pemisahan ditetapkan sebelum standardisasi dan pemilihan alpha.
    donor_uji = {"D09", "D10", "D11", "D12"}
    latih = [i for i, donor in enumerate(kelompok) if donor not in donor_uji]
    uji = [i for i, donor in enumerate(kelompok) if donor in donor_uji]
    assert not (set(ambil(kelompok, latih)) & set(ambil(kelompok, uji)))

    print("Latih: D01–D08; uji akhir: D09–D12.")
    print("Validasi silang berkelompok: 4 lipatan, 2 donor per validasi.")
    print("Setiap lipatan berisi satu donor kontrol dan satu perlakuan.")
    print("Scaler di-fit ulang hanya pada data latih setiap lipatan.\n")

    lipatan = ({"D01", "D02"}, {"D03", "D04"},
               {"D05", "D06"}, {"D07", "D08"})
    kandidat = []
    for alpha in (0.01, 0.1, 1.0):
        skor = []
        for donor_validasi in lipatan:
            indeks_fit = [i for i in latih if kelompok[i] not in donor_validasi]
            indeks_validasi = [i for i in latih if kelompok[i] in donor_validasi]
            pipeline = Pipeline(alpha).fit(
                ambil(X, indeks_fit), ambil(y, indeks_fit)
            )
            _, hasil = evaluasi_donor(
                pipeline,
                ambil(X, indeks_validasi),
                ambil(y, indeks_validasi),
                ambil(kelompok, indeks_validasi),
            )
            skor.append(hasil[1])
        kandidat.append((mean(skor), alpha))
        print(f"alpha={alpha:4.2f}: balanced accuracy CV = {mean(skor):.3f}")

    # Bila skor sama, pilih regularisasi lebih kuat secara deterministik.
    _, alpha_terbaik = max(kandidat)
    print(f"\nAlpha terpilih: {alpha_terbaik} (skor seri → alpha terbesar).")
    akhir = Pipeline(alpha_terbaik).fit(ambil(X, latih), ambil(y, latih))
    ringkasan, (akurasi, seimbang, matriks) = evaluasi_donor(
        akhir, ambil(X, uji), ambil(y, uji), ambil(kelompok, uji)
    )

    print("\nUJI AKHIR — tidak digunakan untuk memilih alpha")
    for donor, target, peluang in ringkasan:
        print(
            f"{donor}: aktual={target}, prediksi={int(peluang >= 0.5)}, "
            f"rata-rata P(kelas 1)={peluang:.3f}"
        )
    print(f"Akurasi donor: {akurasi:.3f}")
    print(f"Balanced accuracy donor: {seimbang:.3f}")
    print("Confusion matrix: baris=aktual, kolom=prediksi; urutan kelas 0, 1")
    for baris in matriks:
        print(" ", list(baris))
    print("Baseline selalu kelas 0: balanced accuracy = 0.500.")

    print("\nKOEFISIEN PADA FITUR TERSTANDARDISASI")
    for nama, bobot in zip(FITUR, akhir.model.bobot_):
        print(f"{nama}: {bobot:+.3f}")
    print("Tanda positif menaikkan log-odds kelas 1, fitur lain dianggap tetap.")
    print("Koefisien adalah asosiasi prediktif, bukan bukti mekanisme biologis.")
    print("\nBATASAN")
    print("- Peluang belum dikalibrasi; rata-rata per donor adalah aturan sederhana.")
    print("- Data kecil dan sintetis: metrik bukan estimasi kinerja klinis.")
    print("- Validasi ini menguji donor baru, bukan laboratorium baru.")
    print("- Studi nyata memerlukan lebih banyak donor dan validasi eksternal.")


if __name__ == "__main__":
    main()
