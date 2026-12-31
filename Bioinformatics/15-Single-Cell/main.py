"""Demo analisis single-cell RNA-seq; hanya standard library Python 3.12."""

from collections import defaultdict
from math import log1p, sqrt


GEN = ("CD3D", "TRAC", "MS4A1", "CD79A", "IL7R", "ACTB", "MT-CO1")
MARKER_T = ("CD3D", "TRAC")
MARKER_B = ("MS4A1", "CD79A")

# Hitungan UMI sintetis: sel sebagai baris, gen mengikuti urutan GEN.
# Kondisi tersebar di kedua batch agar tidak sepenuhnya terbaur dengan batch.
DATA = (
    ("C01", "D1", "kontrol", "A", (22, 18, 0, 1, 5, 20, 2)),
    ("C02", "D1", "kontrol", "A", (0, 1, 24, 19, 0, 22, 2)),
    ("C03", "D2", "kontrol", "B", (19, 21, 1, 0, 6, 24, 3)),
    ("C04", "D2", "kontrol", "B", (1, 0, 21, 23, 0, 25, 3)),
    ("C05", "D3", "perlakuan", "A", (23, 20, 0, 1, 18, 23, 2)),
    ("C06", "D3", "perlakuan", "A", (0, 1, 25, 20, 1, 24, 2)),
    ("C07", "D4", "perlakuan", "B", (20, 22, 1, 0, 21, 26, 3)),
    ("C08", "D4", "perlakuan", "B", (1, 0, 23, 24, 0, 26, 3)),
    ("C09", "D1", "kontrol", "A", (1, 0, 0, 0, 0, 2, 18)),
    ("C10", "D3", "perlakuan", "A", (35, 32, 34, 30, 12, 35, 4)),
)


def buat_sel():
    """Simpan hanya hitungan bukan nol untuk mencontohkan matriks sparse."""
    return [
        {
            "barcode": barcode,
            "donor": donor,
            "kondisi": kondisi,
            "batch": batch,
            "counts": {gen: n for gen, n in zip(GEN, nilai) if n > 0},
        }
        for barcode, donor, kondisi, batch, nilai in DATA
    ]


def demo_deduplikasi():
    """Deduplikasi menggunakan gabungan barcode sel, gen, dan UMI."""
    # Tiap tuple adalah satu read yang telah dipetakan ke gen.
    reads = [
        ("C01", "CD3D", "AAAA"),
        ("C01", "CD3D", "AAAA"),  # Duplikat PCR.
        ("C01", "CD3D", "AAAC"),
        ("C01", "TRAC", "AAAA"),  # Gen berbeda: dihitung terpisah.
        ("C02", "CD3D", "AAAA"),  # Sel berbeda: dihitung terpisah.
    ]
    molekul = set(reads)
    hitungan = defaultdict(int)
    for barcode, gen, _umi in sorted(molekul):
        hitungan[(barcode, gen)] += 1

    print("1. BARCODE, UMI, DAN DEDUPLIKASI")
    print(f"{len(reads)} read -> {len(molekul)} molekul teramati.")
    for (barcode, gen), jumlah in sorted(hitungan.items()):
        print(f"   {barcode}, {gen}: {jumlah} UMI")
    print("Ini demo terpisah; matriks berikut sudah berupa hitungan UMI.")
    print("UMI bukan jumlah seluruh RNA sel; penangkapan RNA tidak lengkap.")
    print("Deduplikasi nyata juga perlu menangani galat UMI dan collision.\n")


def periksa_kualitas(sel):
    """Terapkan ambang ilustratif, bukan rekomendasi untuk data nyata."""
    lolos = []
    print("2. PEMERIKSAAN KUALITAS")
    print("Ambang demo: total >= 30 UMI, >= 4 gen, RNA mitokondria <= 20%.")
    print("Koekspresi kuat marker T dan B ditandai sebagai dugaan doublet.")
    print(f"{'Sel':<5} {'UMI':>5} {'Gen':>5} {'MT%':>7}  Keputusan")

    for item in sel:
        counts = item["counts"]
        total = sum(counts.values())
        jumlah_gen = len(counts)
        persen_mt = 100 * counts.get("MT-CO1", 0) / total if total else 0
        alasan = []
        if total < 30:
            alasan.append("UMI rendah")
        if jumlah_gen < 4:
            alasan.append("sedikit gen")
        if persen_mt > 20:
            alasan.append("MT tinggi")

        # Aturan sangat sederhana: bukan detektor doublet tervalidasi.
        sinyal_t = sum(counts.get(g, 0) for g in MARKER_T)
        sinyal_b = sum(counts.get(g, 0) for g in MARKER_B)
        if sinyal_t >= 30 and sinyal_b >= 30:
            alasan.append("dugaan doublet")

        keputusan = "; ".join(alasan) if alasan else "lolos"
        print(
            f"{item['barcode']:<5} {total:>5} {jumlah_gen:>5} "
            f"{persen_mt:>7.1f}  {keputusan}"
        )
        if not alasan:
            lolos.append(item)

    print("Doublet potensial dikeluarkan hanya untuk ilustrasi alur ini.\n")
    return lolos


def normalisasi(sel, skala=10_000):
    """Transformasi log1p setelah penyetaraan total UMI per sel."""
    hasil = {}
    for item in sel:
        counts = item["counts"]
        total = sum(counts.values())
        hasil[item["barcode"]] = {
            gen: log1p(skala * counts.get(gen, 0) / total) if total else 0.0
            for gen in GEN
        }
    return hasil


def jarak_kuadrat(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def kmeans_dua(titik):
    """K-means deterministik pada fitur marker; tanpa dependensi eksternal."""
    if len(titik) < 2:
        raise ValueError("Diperlukan minimal dua sel.")

    pusat = [titik[0]]
    pusat.append(max(titik, key=lambda p: jarak_kuadrat(p, pusat[0])))
    label_lama = None

    for _ in range(30):
        label = [
            min(range(2), key=lambda k: jarak_kuadrat(p, pusat[k]))
            for p in titik
        ]
        if label == label_lama:
            break
        label_lama = label
        pusat_baru = []
        for k in range(2):
            anggota = [p for p, grup in zip(titik, label) if grup == k]
            pusat_baru.append(
                tuple(sum(p[j] for p in anggota) / len(anggota) for j in range(2))
                if anggota else pusat[k]
            )
        pusat = pusat_baru
    return label, pusat


def kelompokkan(sel, ekspresi):
    print("3. NORMALISASI, PENGELOMPOKAN, DAN ANOTASI")
    print("Ekspresi = log1p(10.000 × UMI gen / total UMI sel).")
    print("Dua fitur: rerata ekspresi marker T dan rerata marker B.")
    print("K=2 ditetapkan untuk demo; bukan penemuan jumlah tipe sel optimal.")

    titik = []
    for item in sel:
        nilai = ekspresi[item["barcode"]]
        titik.append((
            sum(nilai[g] for g in MARKER_T) / len(MARKER_T),
            sum(nilai[g] for g in MARKER_B) / len(MARKER_B),
        ))

    label, pusat = kmeans_dua(titik)
    anotasi = {
        k: ("T-like" if p[0] > p[1] else "B-like")
        for k, p in enumerate(pusat)
    }
    print(f"{'Sel':<5} {'Skor T':>8} {'Skor B':>8} {'Klaster':>8}  Anotasi")
    for item, fitur, grup in zip(sel, titik, label):
        item["tipe"] = anotasi[grup]
        print(
            f"{item['barcode']:<5} {fitur[0]:>8.2f} {fitur[1]:>8.2f} "
            f"{grup:>8}  {item['tipe']}"
        )
    print("Anotasi memakai marker yang juga dipakai untuk clustering:")
    print("hasil ini ilustratif, bukan validasi biologis independen.\n")


def ringkas_pseudobulk(sel):
    """Jumlahkan hitungan mentah per donor dan tipe sel, bukan nilai log."""
    kelompok = {}
    for item in sel:
        kunci = (item["donor"], item["kondisi"], item["tipe"])
        if kunci not in kelompok:
            kelompok[kunci] = {"counts": defaultdict(int), "n_sel": 0}
        kelompok[kunci]["n_sel"] += 1
        for gen, n in item["counts"].items():
            kelompok[kunci]["counts"][gen] += n

    print("4. PSEUDOBULK: UNIT REPLIKASI ADALAH DONOR")
    print("Hitungan mentah dijumlahkan per donor × tipe sel.")
    print("IL7R per 10.000 UMI di bawah hanya ringkasan deskriptif.")
    print(f"{'Donor':<6} {'Kondisi':<11} {'Tipe':<7} {'Sel':>4} {'IL7R/10k':>10}")
    ringkasan_t = defaultdict(list)

    for (donor, kondisi, tipe), grup in sorted(kelompok.items()):
        counts = grup["counts"]
        nilai = 10_000 * counts.get("IL7R", 0) / sum(counts.values())
        print(
            f"{donor:<6} {kondisi:<11} {tipe:<7} "
            f"{grup['n_sel']:>4} {nilai:>10.1f}"
        )
        if tipe == "T-like":
            ringkasan_t[kondisi].append(nilai)

    print("\nRerata donor untuk IL7R pada T-like:")
    for kondisi, nilai in sorted(ringkasan_t.items()):
        rerata = sum(nilai) / len(nilai)
        sd = (
            sqrt(sum((x - rerata) ** 2 for x in nilai) / (len(nilai) - 1))
            if len(nilai) > 1 else 0.0
        )
        print(f"   {kondisi}: {rerata:.1f}; SD={sd:.1f}; n={len(nilai)} donor")
    print("Tidak dihitung p-value: data sangat kecil dan sepenuhnya sintetis.")
    print("Analisis nyata: model hitungan pseudobulk dengan ukuran pustaka,")
    print("replikasi donor, kovariat yang sesuai, dan koreksi FDR lintas gen.\n")


def main():
    print("ANALISIS SINGLE-CELL RNA-SEQ — DATA SINTETIS\n")
    demo_deduplikasi()
    sel = buat_sel()
    bukan_nol = sum(len(item["counts"]) for item in sel)
    ukuran = len(sel) * len(GEN)
    print(f"Matriks: {len(sel)} sel × {len(GEN)} gen.")
    print(f"Elemen nol: {ukuran - bukan_nol}/{ukuran}.")
    print("Nol dapat berarti tidak diekspresikan ATAU tidak terdeteksi.\n")

    lolos = periksa_kualitas(sel)
    ekspresi = normalisasi(lolos)
    kelompokkan(lolos, ekspresi)
    ringkas_pseudobulk(lolos)

    print("5. BATAS INTERPRETASI")
    print("- RNA lingkungan dapat memberi sinyal marker lemah pada tipe lain.")
    print("- Kedalaman rendah meningkatkan gen yang tidak terdeteksi.")
    print("- Normalisasi total tidak menghilangkan semua efek teknis/batch.")
    print("- Kontrol dan perlakuan di sini muncul pada batch A maupun B.")
    print("- Jika kondisi sepenuhnya terbaur dengan batch, efeknya sulit dipisahkan.")
    print("- Banyak sel dari satu donor bukan banyak replikasi biologis.")
    print("- Klaster bukan bukti otomatis adanya tipe sel baru.")
    print("- Visualisasi bukan uji statistik; pseudotime bukan waktu atau kausalitas.")
    print("- Demo ini tidak melakukan alignment, PCA, UMAP, atau inferensi lintasan.")


if __name__ == "__main__":
    main()
