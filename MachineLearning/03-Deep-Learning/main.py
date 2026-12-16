"""Deep Learning untuk Genomik — CNN kecil dengan standard library Python."""

import copy
import math
import random


BASA = "ACGT"
INDEKS = {basa: i for i, basa in enumerate(BASA)}
MOTIF_POSITIF = "ACG"
MOTIF_NEGATIF = "AGC"  # Komposisi basa sama, tetapi urutannya berbeda.

# Data sintetis ditulis langsung di kode. Nama kelompok hanya simulasi kromosom.
# Semua turunan dari satu kelompok selalu berada pada partisi yang sama.
LATAR = {
    "kromosom_latih": (
        "TTGCAATTCGATGCTTAACC",
        "CCAATTGGCATATTCGGAAT",
        "GGAATTCCTTAGGCCAATTC",
        "TATGGCCTTAATCCGGAATT",
        "CCTTAAGGTTCCAATTCGGA",
        "AATTCCGGTTAAGGCCTTAA",
    ),
    "kromosom_validasi": (
        "GGCCAATTATTCGGTTAACC",
        "TTCGAATTGGCCTTAATAGG",
        "CAATTGGCCATTAAGGTTCC",
    ),
    "kromosom_uji": (
        "ATTCGGAACCTTAATTGGCC",
        "GCTTAATTCCGGAATTCCTA",
        "TTAAGGCCTTCGAATTAACC",
    ),
}


def one_hot(sekuens):
    """Kembalikan matriks panjang x 4; N dipetakan ke vektor nol."""
    hasil = []
    for basa in sekuens.upper():
        if basa not in BASA + "N":
            raise ValueError(f"Basa tidak didukung: {basa!r}")
        hasil.append([float(basa == kanal) for kanal in BASA])
    return hasil


def buat_data(latar):
    """Buat pasangan positif/negatif dengan latar dan posisi identik."""
    data = []
    for sekuens in latar:
        if MOTIF_POSITIF in sekuens:
            raise ValueError("Latar tidak boleh sudah mengandung motif positif.")
        for posisi in (2, 8, 14):
            for label, motif in ((1, MOTIF_POSITIF), (0, MOTIF_NEGATIF)):
                baru = sekuens[:posisi] + motif + sekuens[posisi + 3:]
                assert int(MOTIF_POSITIF in baru) == label
                data.append((baru, label))
    return data


def inisialisasi_model(rng, jumlah_filter=6, lebar=3):
    """Konvolusi -> ReLU -> global max pooling -> keluaran sigmoid."""
    return {
        "kernel": [
            [[rng.uniform(-0.3, 0.3) for _ in BASA] for _ in range(lebar)]
            for _ in range(jumlah_filter)
        ],
        "bias_filter": [0.1] * jumlah_filter,
        "bobot_output": [rng.uniform(-0.3, 0.3) for _ in range(jumlah_filter)],
        "bias_output": 0.0,
    }


def sigmoid(x):
    """Versi stabil, termasuk untuk logit dengan magnitudo besar."""
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    exp_x = math.exp(x)
    return exp_x / (1.0 + exp_x)


def maju(model, sekuens):
    """Hitung prediksi serta cache untuk backpropagation manual."""
    kode = [INDEKS[basa] for basa in sekuens]
    fitur = []
    posisi_maksimum = []

    for f, kernel in enumerate(model["kernel"]):
        terbaik = 0.0
        posisi_terbaik = -1
        for posisi in range(len(kode) - len(kernel) + 1):
            nilai = model["bias_filter"][f]
            for offset, bobot in enumerate(kernel):
                # Setara dot product dengan one-hot: hanya satu kanal bernilai 1.
                nilai += bobot[kode[posisi + offset]]
            if nilai > terbaik:
                terbaik = nilai
                posisi_terbaik = posisi
        fitur.append(terbaik)
        posisi_maksimum.append(posisi_terbaik)

    logit = model["bias_output"] + sum(
        bobot * nilai
        for bobot, nilai in zip(model["bobot_output"], fitur)
    )
    return sigmoid(logit), logit, (kode, fitur, posisi_maksimum)


def langkah_pelatihan(model, sekuens, label, laju):
    """SGD dengan gradien binary cross-entropy melalui max pooling dan ReLU."""
    probabilitas, _, cache = maju(model, sekuens)
    kode, fitur, posisi_maksimum = cache
    gradien_logit = probabilitas - label

    for f, nilai_fitur in enumerate(fitur):
        bobot_lama = model["bobot_output"][f]
        model["bobot_output"][f] -= laju * gradien_logit * nilai_fitur

        posisi = posisi_maksimum[f]
        if posisi >= 0:
            gradien_filter = gradien_logit * bobot_lama
            model["bias_filter"][f] -= laju * gradien_filter
            for offset, bobot in enumerate(model["kernel"][f]):
                bobot[kode[posisi + offset]] -= laju * gradien_filter

    model["bias_output"] -= laju * gradien_logit


def evaluasi(model, data):
    """Ambang klasifikasi tetap 0,5; loss dihitung secara numerik stabil."""
    loss = 0.0
    tp = tn = fp = fn = 0
    for sekuens, label in data:
        probabilitas, logit, _ = maju(model, sekuens)
        loss += max(logit, 0.0) - label * logit + math.log1p(
            math.exp(-abs(logit))
        )
        prediksi = int(probabilitas >= 0.5)
        tp += int(prediksi == 1 and label == 1)
        tn += int(prediksi == 0 and label == 0)
        fp += int(prediksi == 1 and label == 0)
        fn += int(prediksi == 0 and label == 1)

    return {
        "loss": loss / len(data),
        "akurasi": (tp + tn) / len(data),
        "presisi": tp / (tp + fp) if tp + fp else 0.0,
        "recall": tp / (tp + fn) if tp + fn else 0.0,
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
    }


def latih(model, data_latih, data_validasi, rng):
    """Pilih checkpoint hanya dari validasi; data uji tidak digunakan."""
    terbaik = copy.deepcopy(model)
    loss_terbaik = math.inf
    epoch_terbaik = 0
    tanpa_perbaikan = 0
    urutan = list(data_latih)

    for epoch in range(1, 161):
        rng.shuffle(urutan)
        for sekuens, label in urutan:
            langkah_pelatihan(model, sekuens, label, laju=0.035)

        loss_validasi = evaluasi(model, data_validasi)["loss"]
        if loss_validasi < loss_terbaik - 1e-6:
            terbaik = copy.deepcopy(model)
            loss_terbaik = loss_validasi
            epoch_terbaik = epoch
            tanpa_perbaikan = 0
        else:
            tanpa_perbaikan += 1

        if tanpa_perbaikan >= 25:
            break

    return terbaik, epoch_terbaik, epoch


def cetak_metrik(nama, metrik):
    print(
        f"{nama:10s}: loss={metrik['loss']:.4f}; "
        f"akurasi={metrik['akurasi']:.1%}; "
        f"presisi={metrik['presisi']:.1%}; recall={metrik['recall']:.1%}"
    )
    print(
        f"             TP={metrik['tp']}, TN={metrik['tn']}, "
        f"FP={metrik['fp']}, FN={metrik['fn']}"
    )


def interpretasi_mutasi(model, sekuens):
    """Ukur perubahan prediksi untuk setiap substitusi basa tunggal."""
    awal = maju(model, sekuens)[0]
    perubahan = []
    for posisi, basa_lama in enumerate(sekuens):
        for basa_baru in BASA:
            if basa_baru == basa_lama:
                continue
            mutan = sekuens[:posisi] + basa_baru + sekuens[posisi + 1:]
            probabilitas = maju(model, mutan)[0]
            perubahan.append(
                (probabilitas - awal, posisi, basa_lama, basa_baru, probabilitas)
            )

    print("\nInterpretasi: tiga substitusi dengan penurunan skor terbesar")
    print(f"Sekuens: {sekuens}; P(positif)={awal:.3f}")
    for delta, posisi, lama, baru, probabilitas in sorted(perubahan)[:3]:
        print(
            f"  Posisi {posisi + 1:2d}, {lama}>{baru}: "
            f"P={probabilitas:.3f}; perubahan={delta:+.3f}"
        )
    print("Ini sensitivitas model, bukan bukti efek biologis atau patogenisitas.")


def main():
    rng = random.Random(42)

    print("=== Deep Learning untuk Genomik | MachineLearning ===")
    print("Demo sintetis: mengenali motif ACG, bukan aktivitas gen nyata.")
    print("Negatif memakai AGC: pasangan memiliki kandungan GC yang sama.")

    contoh = "ACGTN"
    matriks = one_hot(contoh)
    print(f"\nOne-hot {contoh}, bentuk {len(matriks)} x 4; kanal={BASA}:")
    for basa, baris in zip(contoh, matriks):
        print(f"  {basa}: {baris}")
    print("N = vektor nol; demo tidak memakai padding dan model dilatih pada A/C/G/T.")

    latih_data = buat_data(LATAR["kromosom_latih"])
    validasi_data = buat_data(LATAR["kromosom_validasi"])
    uji_data = buat_data(LATAR["kromosom_uji"])

    # Cegah duplikasi identik lintas partisi; ini belum menguji homologi.
    himpunan = [
        {sekuens for sekuens, _ in data}
        for data in (latih_data, validasi_data, uji_data)
    ]
    assert not (himpunan[0] & himpunan[1])
    assert not (himpunan[0] & himpunan[2])
    assert not (himpunan[1] & himpunan[2])

    print("\nEvaluasi berbasis kelompok latar, bukan acak per sekuens turunan.")
    print(
        f"Jumlah contoh: latih={len(latih_data)}, "
        f"validasi={len(validasi_data)}, uji={len(uji_data)}."
    )
    print("Semua partisi seimbang; baseline kelas konstan = akurasi 50%.")
    print("Arsitektur: 6 filter lebar 3 -> ReLU -> max pooling -> sigmoid.")

    model = inisialisasi_model(rng)
    cetak_metrik("Awal latih", evaluasi(model, latih_data))
    model, epoch_terbaik, epoch_akhir = latih(
        model, latih_data, validasi_data, rng
    )
    print(
        f"\nPelatihan berhenti pada epoch {epoch_akhir}; "
        f"checkpoint validasi terbaik: epoch {epoch_terbaik}."
    )
    cetak_metrik("Latih", evaluasi(model, latih_data))
    cetak_metrik("Validasi", evaluasi(model, validasi_data))
    cetak_metrik("Uji", evaluasi(model, uji_data))

    # Interpretasi sesudah evaluasi; tidak dipakai untuk memilih model.
    interpretasi_mutasi(model, uji_data[0][0])

    print("\nPerbandingan arsitektur:")
    print("- CNN: efisien untuk motif lokal; pooling mengurangi informasi posisi.")
    print("- RNN: membaca urutan bertahap; konteks panjang bisa sulit dipelajari.")
    print("- Transformer: attention menangkap relasi jauh, tetapi lebih mahal.")
    print("\nBatasan dan praktik genomik nyata:")
    print("- Label demo berasal dari aturan motif, bukan ATAC-seq atau ChIP-seq.")
    print("- Pisahkan lokus, donor, kromosom, dan kelompok homolog sesuai tujuan.")
    print("- Pembagian kelompok ini tidak menjamin bebas kemiripan biologis.")
    print("- Fit prapemrosesan hanya pada latih; pilih model memakai validasi.")
    print("- Evaluasi nyata perlu ketidakpastian, kalibrasi, dan data eksternal.")
    print("- Pola yang dipelajari bisa berupa artefak; validasi eksperimen tetap perlu.")


if __name__ == "__main__":
    main()
