"""Analisis filogenetik sederhana dengan UPGMA dan bootstrap.

Hanya menggunakan standard library Python 3.12.
Data sintetis sudah sejajar; program ini tidak melakukan alignment.
"""

from collections import Counter
from dataclasses import dataclass
from random import Random


@dataclass(frozen=True)
class Simpul:
    """Simpul pohon; tinggi diukur dalam satuan jarak p / 2."""

    anggota: frozenset[str]
    tinggi: float
    anak: tuple["Simpul", ...] = ()

    @property
    def daun(self) -> bool:
        return not self.anak


def validasi_alignment(sekuens: dict[str, str]) -> None:
    """Pastikan alignment lengkap, sama panjang, dan hanya memuat ACGT."""
    if len(sekuens) < 3:
        raise ValueError("Analisis memerlukan minimal tiga sekuens.")

    panjang = {len(dna) for dna in sekuens.values()}
    if len(panjang) != 1 or 0 in panjang:
        raise ValueError("Semua sekuens harus sama panjang dan tidak kosong.")

    for nama, dna in sekuens.items():
        if not dna.isascii() or set(dna) - set("ACGT"):
            raise ValueError(f"Sekuens {nama} mengandung karakter selain ACGT.")


def jarak_p(a: str, b: str) -> float:
    """Proporsi situs berbeda, tanpa koreksi substitusi berulang."""
    return sum(x != y for x, y in zip(a, b, strict=True)) / len(a)


def matriks_jarak(
    sekuens: dict[str, str],
) -> dict[tuple[str, str], float]:
    """Simpan kedua arah pasangan agar akses matriks lebih sederhana."""
    return {
        (a, b): jarak_p(sekuens[a], sekuens[b])
        for a in sekuens
        for b in sekuens
    }


def kunci_simpul(simpul: Simpul) -> tuple[str, ...]:
    """Urutan label untuk keluaran dan pemecahan seri yang konsisten."""
    return tuple(sorted(simpul.anggota))


def upgma(sekuens: dict[str, str]) -> Simpul:
    """Bangun pohon UPGMA dengan rata-rata jarak semua pasangan daun.

    Rata-rata ini ekuivalen dengan pembaruan jarak berbobot ukuran klaster.
    UPGMA menghasilkan pohon berakar ultrametrik dan mengasumsikan laju
    evolusi relatif konstan di semua garis keturunan.
    """
    jarak = matriks_jarak(sekuens)
    klaster = [
        Simpul(frozenset({nama}), 0.0)
        for nama in sorted(sekuens)
    ]

    while len(klaster) > 1:
        kandidat = []
        for i, a in enumerate(klaster):
            for j in range(i + 1, len(klaster)):
                b = klaster[j]
                rata_rata = sum(
                    jarak[(x, y)]
                    for x in a.anggota
                    for y in b.anggota
                ) / (len(a.anggota) * len(b.anggota))
                kandidat.append(
                    (rata_rata, kunci_simpul(a), kunci_simpul(b), i, j)
                )

        # Jika jarak seri, urutan alfabet label menjadi pemecah seri.
        nilai, _, _, i, j = min(kandidat)
        a, b = klaster[i], klaster[j]
        induk = Simpul(
            anggota=a.anggota | b.anggota,
            tinggi=nilai / 2,
            anak=(a, b),
        )
        klaster = [
            simpul
            for indeks, simpul in enumerate(klaster)
            if indeks not in (i, j)
        ]
        klaster.append(induk)
        klaster.sort(key=kunci_simpul)

    return klaster[0]


def klad_internal(akar: Simpul) -> set[frozenset[str]]:
    """Ambil klad nontrivial: bukan daun tunggal dan bukan seluruh pohon."""
    hasil: set[frozenset[str]] = set()

    def kunjungi(simpul: Simpul) -> None:
        if simpul.anak and simpul.anggota != akar.anggota:
            hasil.add(simpul.anggota)
        for anak in simpul.anak:
            kunjungi(anak)

    kunjungi(akar)
    return hasil


def bootstrap(
    sekuens: dict[str, str],
    ulangan: int,
    seed: int,
) -> Counter[frozenset[str]]:
    """Resampling kolom MSA dengan pengembalian, lalu inferensi ulang.

    Setiap ulangan memakai indeks kolom yang SAMA untuk semua sekuens,
    sehingga hubungan antarkarakter pada satu kolom tetap dipertahankan.
    """
    rng = Random(seed)
    panjang = len(next(iter(sekuens.values())))
    hitungan: Counter[frozenset[str]] = Counter()

    for _ in range(ulangan):
        indeks = [rng.randrange(panjang) for _ in range(panjang)]
        sampel = {
            nama: "".join(dna[i] for i in indeks)
            for nama, dna in sekuens.items()
        }
        hitungan.update(klad_internal(upgma(sampel)))

    return hitungan


def nama_klad(anggota: frozenset[str]) -> str:
    return "{" + ", ".join(sorted(anggota)) + "}"


def cetak_pohon(
    akar: Simpul,
    dukungan: Counter[frozenset[str]],
    ulangan: int,
) -> None:
    """Cetak pohon teks; angka panjang melekat pada cabang menuju simpul."""
    print("Akar (ditentukan oleh asumsi UPGMA, bukan oleh outgroup)")

    def tampilkan(simpul: Simpul, induk: Simpul, awalan: str, akhir: bool) -> None:
        penghubung = "`-- " if akhir else "|-- "
        panjang = induk.tinggi - simpul.tinggi
        if simpul.daun:
            label = next(iter(simpul.anggota))
        else:
            persen = 100 * dukungan[simpul.anggota] / ulangan
            label = f"Klad {nama_klad(simpul.anggota)}; bootstrap={persen:.1f}%"
        print(f"{awalan}{penghubung}{label}; panjang cabang={panjang:.4f}")

        awalan_baru = awalan + ("    " if akhir else "|   ")
        for i, anak in enumerate(simpul.anak):
            tampilkan(anak, simpul, awalan_baru, i == len(simpul.anak) - 1)

    for i, anak in enumerate(akar.anak):
        tampilkan(anak, akar, "", i == len(akar.anak) - 1)


def newick(akar: Simpul) -> str:
    """Ekspor sebagai teks Newick di layar, tanpa menulis berkas."""
    def susun(simpul: Simpul, induk: Simpul | None = None) -> str:
        if simpul.daun:
            teks = next(iter(simpul.anggota))
        else:
            teks = "(" + ",".join(susun(a, simpul) for a in simpul.anak) + ")"
        if induk is not None:
            teks += f":{induk.tinggi - simpul.tinggi:.6f}"
        return teks

    return susun(akar) + ";"


def main() -> None:
    # Empat salinan gen sintetis, masing-masing 48 nukleotida.
    # Homologi/ortologi diasumsikan untuk latihan, bukan dibuktikan oleh kode.
    sekuens = {
        "Gen_A1": (
            "ACGTACGTACGT"
            "GCTAGCTAGCTA"
            "AACCGGTTAACC"
            "TTAACCGGTTAA"
        ),
        "Gen_A2": (
            "ACGTACGTACGA"
            "GCTAGCTAGCTA"
            "AACCGGTTAACC"
            "TTAACCGGTTAG"
        ),
        "Gen_B1": (
            "ATGTATGTACGT"
            "GTTAGTTAGCTA"
            "AGCCGGTTAGCC"
            "TTAATCGGTTAA"
        ),
        "Gen_B2": (
            "ATGTATGTACGA"
            "GTTAGTTAGCTA"
            "AGCCGGTTAGCC"
            "TTAATCGGTTAC"
        ),
    }
    validasi_alignment(sekuens)
    nama = sorted(sekuens)
    panjang = len(sekuens[nama[0]])
    variabel = sum(
        len({sekuens[n][i] for n in nama}) > 1
        for i in range(panjang)
    )

    print("ANALISIS FILOGENETIK: JARAK p, UPGMA, DAN BOOTSTRAP")
    print("=" * 65)
    print(f"Data sintetis: {len(nama)} sekuens gen, {panjang} situs sejajar.")
    print(f"Situs variabel: {variabel}; situs konstan: {panjang - variabel}.")
    print("MSA berikut diasumsikan homolog, ortolog, dan tanpa gap:\n")
    for n in nama:
        print(f"{n:8} {sekuens[n]}")

    print("\n1. MATRIKS JARAK p")
    print("Jarak p = jumlah posisi berbeda / jumlah posisi alignment.")
    jarak = matriks_jarak(sekuens)
    print(f"{'':10}" + "".join(f"{n:>10}" for n in nama))
    for a in nama:
        print(f"{a:10}" + "".join(f"{jarak[(a, b)]:10.4f}" for b in nama))

    akar = upgma(sekuens)
    ulangan = 300
    seed = 2026
    dukungan = bootstrap(sekuens, ulangan, seed)

    print("\n2. POHON UPGMA DAN DUKUNGAN KLAD")
    print(f"Bootstrap: {ulangan} ulangan; seed={seed} agar dapat direproduksi.")
    cetak_pohon(akar, dukungan, ulangan)
    print("\nNewick (panjang cabang saja, tanpa label bootstrap):")
    print(newick(akar))

    print("\n3. CARA MEMBACA HASIL")
    for klad in sorted(klad_internal(akar), key=lambda x: tuple(sorted(x))):
        jumlah = dukungan[klad]
        print(
            f"- Klad {nama_klad(klad)} muncul pada {jumlah}/{ulangan} "
            f"ulangan ({100 * jumlah / ulangan:.1f}%)."
        )
    print("- Daun = sekuens gen; simpul internal = leluhur bersama terinferensi.")
    print("- Klad mencakup satu leluhur bersama beserta seluruh keturunannya.")
    print("- Dua anak dari simpul yang sama adalah kelompok saudara.")
    print("- Memutar urutan anak pada simpul tidak mengubah hubungan evolusioner.")
    print("- Panjang cabang adalah estimasi perubahan per situs, bukan waktu.")
    print("- Bootstrap mengukur kestabilan terhadap resampling situs; bukan")
    print("  probabilitas bahwa suatu klad benar. Dukungan akar tidak diuji.")
    print("- Jarak seri dipecahkan menurut label; ini dapat memengaruhi bootstrap.")

    print("\n4. PERBANDINGAN PRINSIP METODE")
    print("- Berbasis jarak: merangkum perbedaan sekuens menjadi matriks;")
    print("  UPGMA menggabungkan klaster terdekat dan mengasumsikan jam molekuler.")
    print("- Maximum parsimony: memilih pohon dengan perubahan karakter tersedikit.")
    print("- Maximum likelihood: mencari pohon/parameter yang memaksimalkan")
    print("  peluang data di bawah model evolusi yang dipilih.")
    print("- Bayesian: menggabungkan likelihood dan prior untuk menyimpulkan")
    print("  distribusi posterior pohon/parameter, bukan hanya satu pohon.")

    print("\n5. KETERBATASAN DAN PRAKTIK BAIK")
    print("- Ini hipotesis pohon gen, bukan otomatis pohon spesies.")
    print("- Duplikasi gen, transfer horizontal, rekombinasi, dan incomplete")
    print("  lineage sorting dapat membuat sejarah gen berbeda dari spesies.")
    print("- Kesamaan panjang tidak membuktikan alignment benar atau ortologi;")
    print("  periksa asal gen, domain, alignment, dan situs ambigu secara biologis.")
    print("- Jarak p mengabaikan substitusi berulang; UPGMA dapat menyesatkan")
    print("  jika laju evolusi berbeda antargaris keturunan.")
    print("- Akar di sini berasal dari asumsi UPGMA. Pada analisis lain, outgroup")
    print("  dipilih berdasarkan bukti independen dan harus tetap dapat disejajarkan.")
    print("- Data pendek, sampling takson, model, dan ketergantungan antarsitus")
    print("  menambah ketidakpastian; bootstrap tinggi bukan jaminan bebas bias.")
    print("- Penanggalan evolusi memerlukan model jam dan kalibrasi tambahan.")


if __name__ == "__main__":
    main()
