"""Demo HMM dua keadaan untuk memberi label komposisi sekuens DNA."""

from math import exp, isclose, isfinite, log


KEADAAN = ("kaya_AT", "kaya_GC")
ALFABET = "ACGT"

AWAL = {"kaya_AT": 0.5, "kaya_GC": 0.5}

TRANSISI = {
    "kaya_AT": {"kaya_AT": 0.95, "kaya_GC": 0.05},
    "kaya_GC": {"kaya_AT": 0.05, "kaya_GC": 0.95},
}

EMISI = {
    "kaya_AT": {"A": 0.4, "C": 0.1, "G": 0.1, "T": 0.4},
    "kaya_GC": {"A": 0.1, "C": 0.4, "G": 0.4, "T": 0.1},
}


def validasi_model(sekuens):
    """Periksa distribusi dan observasi sebelum menjalankan algoritma."""
    if not sekuens or any(basa not in ALFABET for basa in sekuens):
        raise ValueError("Sekuens harus tidak kosong dan hanya berisi A, C, G, T.")

    distribusi = [AWAL]
    distribusi.extend(TRANSISI[s] for s in KEADAAN)
    distribusi.extend(EMISI[s] for s in KEADAAN)

    for peluang in distribusi:
        if any(not isfinite(p) or not 0.0 < p <= 1.0 for p in peluang.values()):
            raise ValueError("Demo ini memerlukan probabilitas positif hingga 1.")
        if not isclose(sum(peluang.values()), 1.0, abs_tol=1e-12):
            raise ValueError("Setiap distribusi probabilitas harus berjumlah 1.")


def log_jumlah_eksponensial(nilai):
    """Hitung log(sum(exp(nilai))) dengan stabil secara numerik."""
    terbesar = max(nilai)
    return terbesar + log(sum(exp(x - terbesar) for x in nilai))


def forward(sekuens):
    """Jumlahkan peluang seluruh jalur; kembalikan tabel log dan log P(X)."""
    tabel = [{
        s: log(AWAL[s]) + log(EMISI[s][sekuens[0]])
        for s in KEADAAN
    }]

    for basa in sekuens[1:]:
        sebelumnya = tabel[-1]
        baris = {}
        for tujuan in KEADAAN:
            kandidat = [
                sebelumnya[asal] + log(TRANSISI[asal][tujuan])
                for asal in KEADAAN
            ]
            baris[tujuan] = (
                log_jumlah_eksponensial(kandidat) + log(EMISI[tujuan][basa])
            )
        tabel.append(baris)

    return tabel, log_jumlah_eksponensial(list(tabel[-1].values()))


def viterbi(sekuens):
    """Cari satu jalur keadaan dengan probabilitas gabungan terbesar."""
    skor = {
        s: log(AWAL[s]) + log(EMISI[s][sekuens[0]])
        for s in KEADAAN
    }
    penunjuk = [{}]

    for basa in sekuens[1:]:
        skor_baru = {}
        asal_terbaik = {}
        for tujuan in KEADAAN:
            # Urutan KEADAAN menjadi pemutus seri yang deterministik.
            asal = max(
                KEADAAN,
                key=lambda s: skor[s] + log(TRANSISI[s][tujuan]),
            )
            asal_terbaik[tujuan] = asal
            skor_baru[tujuan] = (
                skor[asal]
                + log(TRANSISI[asal][tujuan])
                + log(EMISI[tujuan][basa])
            )
        penunjuk.append(asal_terbaik)
        skor = skor_baru

    akhir = max(KEADAAN, key=lambda s: skor[s])
    log_gabungan = skor[akhir]
    jalur = [akhir]

    # Telusuri balik keputusan terbaik hingga posisi pertama.
    for posisi in range(len(sekuens) - 1, 0, -1):
        jalur.append(penunjuk[posisi][jalur[-1]])
    jalur.reverse()
    return jalur, log_gabungan


def posterior_gc(sekuens, tabel_forward, log_peluang):
    """Hitung P(z_t = kaya_GC | seluruh sekuens) dengan forward-backward."""
    panjang = len(sekuens)
    mundur = [{} for _ in sekuens]

    # Tidak ada keadaan akhir eksplisit: peluang sisa kosong adalah 1.
    mundur[-1] = {s: 0.0 for s in KEADAAN}
    for posisi in range(panjang - 2, -1, -1):
        basa_berikut = sekuens[posisi + 1]
        for asal in KEADAAN:
            mundur[posisi][asal] = log_jumlah_eksponensial([
                log(TRANSISI[asal][tujuan])
                + log(EMISI[tujuan][basa_berikut])
                + mundur[posisi + 1][tujuan]
                for tujuan in KEADAAN
            ])

    hasil = []
    for posisi in range(panjang):
        posterior = {
            s: exp(tabel_forward[posisi][s] + mundur[posisi][s] - log_peluang)
            for s in KEADAAN
        }
        assert isclose(sum(posterior.values()), 1.0, abs_tol=1e-10)
        hasil.append(posterior["kaya_GC"])
    return hasil


def cetak_segmen(sekuens, jalur):
    """Gabungkan label berurutan; koordinat ditampilkan mulai dari 1."""
    awal = 0
    for batas in range(1, len(jalur) + 1):
        if batas == len(jalur) or jalur[batas] != jalur[awal]:
            potongan = sekuens[awal:batas]
            fraksi_gc = sum(b in "GC" for b in potongan) / len(potongan)
            print(
                f"  {awal + 1:2d}–{batas:2d}: {jalur[awal]:7s} | "
                f"{potongan} | GC teramati {fraksi_gc:.1%}"
            )
            awal = batas


def main():
    # Data sintetis: batas komposisi bukan anotasi biologis terverifikasi.
    sekuens = "ATATTAATATTA" + "GCGGCCGCGGCC" + "TTAATATTAATA"
    validasi_model(sekuens)

    tabel, log_peluang = forward(sekuens)
    jalur, log_gabungan = viterbi(sekuens)
    peluang_gc = posterior_gc(sekuens, tabel, log_peluang)

    # Satu jalur tidak boleh lebih mungkin daripada jumlah seluruh jalur.
    assert log_gabungan <= log_peluang + 1e-10

    print("HIDDEN MARKOV MODEL UNTUK ANALISIS SEKUENS")
    print("=" * 56)
    print(f"Observasi DNA ({len(sekuens)} basa): {sekuens}")
    print("Keadaan tersembunyi: kaya_AT dan kaya_GC.")
    print("Parameter tetap; tidak ada pelatihan pada contoh ini.")
    print("\nKomponen model:")
    print(f"  Probabilitas awal: {AWAL}")
    for s in KEADAAN:
        print(f"  Transisi dari {s}: {TRANSISI[s]}")
        print(f"  Emisi pada {s}:    {EMISI[s]}")
    print("  Semua distribusi telah diperiksa berjumlah 1.")
    print("  Peluang bertahan 0.95 mendorong segmen yang berkesinambungan.")

    print("\nTiga masalah utama HMM:")
    print("  Evaluasi: Forward menjumlahkan peluang semua jalur keadaan.")
    print("  Decoding: Viterbi memilih satu jalur paling mungkin.")
    print("  Pembelajaran: Baum–Welch dapat mengestimasi parameter dari data;")
    print("               tidak dijalankan dalam demo ini.")

    print("\nHasil evaluasi (ln adalah logaritma natural):")
    print(f"  ln P(X)                         = {log_peluang:.6f}")
    print(f"  P(X)                            = {exp(log_peluang):.6e}")
    print(f"  ln P(X, jalur Viterbi)           = {log_gabungan:.6f}")
    print(
        "  P(jalur Viterbi | X)            = "
        f"{exp(log_gabungan - log_peluang):.2%}"
    )
    print("  P(X) bukan nilai kepercayaan: nilainya bergantung pada panjang DNA.")

    print("\nLabel Viterbi: a = kaya_AT, g = kaya_GC")
    print(f"  DNA   : {sekuens}")
    print("  Label : " + "".join("a" if s == "kaya_AT" else "g" for s in jalur))
    print("\nSegmen hasil Viterbi, koordinat 1-based inklusif:")
    cetak_segmen(sekuens, jalur)

    print("\nKetidakpastian per posisi, memakai seluruh sekuens:")
    print("  Pos  Basa  Viterbi  P(kaya_GC | X)")
    for posisi, (basa, keadaan, peluang) in enumerate(
        zip(sekuens, jalur, peluang_gc), start=1
    ):
        print(f"  {posisi:3d}    {basa}   {keadaan:7s}     {peluang:6.1%}")

    print("\nInterpretasi dan batasan:")
    print("  Posterior mendekati 50% menunjukkan label lokal yang ambigu.")
    print("  Posterior per posisi berbeda dari peluang satu jalur lengkap.")
    print("  HMM orde pertama: keadaan hanya bergantung pada keadaan sebelumnya;")
    print("  emisi hanya bergantung pada keadaan saat ini, dan transisi homogen.")
    print("  Model ini mengabaikan kodon, ketergantungan basa, dan variasi durasi.")
    print("  Kaya GC tidak otomatis berarti gen, ekson, atau fungsi tertentu.")
    print("  Prediksi perlu dibandingkan dengan anotasi dan bukti biologis lain.")

    print("\nAplikasi lanjutan:")
    print("  HMM genom dapat memakai keadaan ekson, intron, dan antargen.")
    print("  Profile HMM protein memakai keadaan match, insert, dan delete")
    print("  untuk mewakili posisi keluarga protein serta variasi penyelarasan.")
    print("  Demo komposisi dua keadaan ini bukan implementasi profile HMM.")


if __name__ == "__main__":
    main()
