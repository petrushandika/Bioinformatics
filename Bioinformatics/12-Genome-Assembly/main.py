"""Demo genome assembly de novo; hanya memakai standard library Python 3.12."""

from collections import Counter, defaultdict


def buat_reads(genom: str, panjang: int) -> list[str]:
    """Simulasikan reads tanpa galat dari setiap posisi yang memungkinkan."""
    if not 1 <= panjang <= len(genom):
        raise ValueError("Panjang read harus berada di antara 1 dan panjang genom.")
    return [
        genom[posisi:posisi + panjang]
        for posisi in range(len(genom) - panjang + 1)
    ]


def hitung_kmer(reads: list[str], k: int) -> Counter[str]:
    """Hitung semua kemunculan substring sepanjang k, termasuk duplikat."""
    if k < 2:
        raise ValueError("Nilai k harus minimal 2.")
    return Counter(
        read[posisi:posisi + k]
        for read in reads
        for posisi in range(len(read) - k + 1)
    )


def panjang_overlap(kiri: str, kanan: str, minimum: int) -> int:
    """Cari kecocokan eksak suffix kiri dengan prefix kanan."""
    for panjang in range(min(len(kiri), len(kanan)), minimum - 1, -1):
        if kiri[-panjang:] == kanan[:panjang]:
            return panjang
    return 0


def assembly_overlap(reads: list[str], minimum: int) -> list[str]:
    """Gabungkan pasangan dengan overlap terpanjang secara greedy."""
    # Read identik dan read yang sudah terkandung tidak menambah sekuens baru.
    unik = sorted(set(reads))
    contigs = [
        read for read in unik
        if not any(read != lain and read in lain for lain in unik)
    ]

    while len(contigs) > 1:
        terbaik = None
        skor_terbaik = minimum - 1

        # Urutan leksikografis membuat pemilihan saat seri deterministik.
        for i, kiri in enumerate(contigs):
            for j, kanan in enumerate(contigs):
                if i == j:
                    continue
                skor = panjang_overlap(kiri, kanan, minimum)
                if skor > skor_terbaik:
                    skor_terbaik = skor
                    terbaik = (i, j)

        if terbaik is None:
            break

        i, j = terbaik
        gabungan = contigs[i] + contigs[j][skor_terbaik:]
        contigs = sorted(
            [seq for indeks, seq in enumerate(contigs) if indeks not in (i, j)]
            + [gabungan]
        )

    return contigs


def assembly_de_bruijn(kmers: set[str]) -> list[str]:
    """Ekstrak unitig: lintasan maksimal tanpa percabangan pada graf."""
    if not kmers:
        return []

    # Setiap k-mer unik menjadi sisi dari prefix ke suffix sepanjang k-1.
    # Multiplicity dipakai untuk penyaringan, bukan sebagai sisi paralel.
    keluar = defaultdict(set)
    masuk = defaultdict(set)
    for kmer in sorted(kmers):
        asal, tujuan = kmer[:-1], kmer[1:]
        keluar[asal].add(tujuan)
        masuk[tujuan].add(asal)

    simpul = sorted(set(keluar) | set(masuk))
    terpakai = set()
    contigs = []

    def satu_masuk_satu_keluar(simpul_ini: str) -> bool:
        return len(masuk[simpul_ini]) == len(keluar[simpul_ini]) == 1

    def telusuri(asal: str, tujuan: str) -> str:
        sekuens = asal + tujuan[-1]
        terpakai.add((asal, tujuan))
        sekarang = tujuan

        while satu_masuk_satu_keluar(sekarang):
            berikutnya = next(iter(keluar[sekarang]))
            sisi = (sekarang, berikutnya)
            if sisi in terpakai:
                break
            terpakai.add(sisi)
            sekuens += berikutnya[-1]
            sekarang = berikutnya

        return sekuens

    # Mulai dari ujung atau simpul percabangan.
    for asal in simpul:
        if not satu_masuk_satu_keluar(asal):
            for tujuan in sorted(keluar[asal]):
                if (asal, tujuan) not in terpakai:
                    contigs.append(telusuri(asal, tujuan))

    # Komponen berbentuk siklus murni tidak mempunyai simpul awal di atas.
    for asal in simpul:
        for tujuan in sorted(keluar[asal]):
            if (asal, tujuan) not in terpakai:
                contigs.append(telusuri(asal, tujuan))

    return sorted(contigs, key=lambda seq: (-len(seq), seq))


def hitung_n50(contigs: list[str]) -> int:
    """Panjang saat akumulasi contig terpanjang mencapai 50% total assembly."""
    panjang = sorted((len(seq) for seq in contigs), reverse=True)
    total = sum(panjang)
    akumulasi = 0
    for ukuran in panjang:
        akumulasi += ukuran
        if 2 * akumulasi >= total:
            return ukuran
    return 0


def laporkan(judul: str, contigs: list[str], referensi: str, k: int) -> None:
    """Gunakan referensi hanya untuk evaluasi, bukan untuk merakit."""
    print(f"\n=== {judul} ===")
    for nomor, sekuens in enumerate(contigs, start=1):
        print(f"Contig {nomor:02d} | {len(sekuens):2d} bp | {sekuens}")

    print(f"Jumlah contig       : {len(contigs)}")
    print(f"Total panjang       : {sum(map(len, contigs))} bp")
    print(f"N50                 : {hitung_n50(contigs)} bp")

    kmer_ref = set(hitung_kmer([referensi], k))
    kmer_hasil = set(hitung_kmer(contigs, k))
    kelengkapan = len(kmer_ref & kmer_hasil) / len(kmer_ref)
    tepat = sum(seq in referensi for seq in contigs)

    print(f"K-mer referensi ada : {kelengkapan:.1%} (kelengkapan lokal)")
    print(f"Contig cocok eksak  : {tepat}/{len(contigs)}")
    print("Kecocokan eksak di atas hanya memeriksa orientasi forward.")
    print("Kelengkapan k-mer tidak membuktikan urutan global sudah benar.")


def main() -> None:
    print("GENOME ASSEMBLY — simulasi kecil dan deterministik")
    print("Read = fragmen hasil sekuensing; contig = sekuens tanpa celah.")
    print("Scaffold = contig yang diurutkan/diorientasikan, bisa dipisahkan N.")
    print("Tingkat kromosom tidak otomatis berarti semua celah tertutup.")

    # Referensi diketahui karena ini simulasi; assembler tidak menerima referensi.
    # Motif berulang TGAC menimbulkan percabangan pada graf dengan k kecil.
    genom = "ATGCGATACCTGACTGACGTTAGC"
    panjang_read = 10
    k = 5
    reads_bersih = buat_reads(genom, panjang_read)

    # Duplikasi memastikan setiap k-mer benar memiliki dukungan minimal dua.
    # Ini penyederhanaan edukatif, bukan model sampling sekuensing realistis.
    reads = reads_bersih * 2
    contoh = reads_bersih[3]
    posisi_galat = 4
    pengganti = "A" if contoh[posisi_galat] != "A" else "C"
    read_galat = (
        contoh[:posisi_galat] + pengganti + contoh[posisi_galat + 1:]
    )
    reads.append(read_galat)

    print(f"\nGenom simulasi      : {genom} ({len(genom)} bp)")
    print(f"Jumlah reads        : {len(reads)}, masing-masing {panjang_read} bp")
    print(f"Coverage rata-rata  : {sum(map(len, reads)) / len(genom):.2f}x")
    print("Coverage = jumlah seluruh basa read / ukuran genom.")
    print(f"Contoh read bersih  : {contoh}")
    print(f"Read dengan galat   : {read_galat}")

    frekuensi = hitung_kmer(reads, k)
    ambang = 2
    kmers_lolos = {seq for seq, jumlah in frekuensi.items() if jumlah >= ambang}
    reads_lolos = [
        read for read in reads
        if all(seq in kmers_lolos for seq in hitung_kmer([read], k))
    ]

    print(f"\nPenyaringan k-mer   : k={k}, dukungan minimal={ambang}")
    print(f"K-mer unik          : {len(frekuensi)}")
    print(f"K-mer dipertahankan : {len(kmers_lolos)}")
    print(f"Reads lolos         : {len(reads_lolos)}/{len(reads)}")
    print("Dukungan rendah bisa berarti galat, tetapi juga variasi biologis asli.")

    hasil_overlap = assembly_overlap(reads_lolos, minimum=k - 1)
    hasil_graf = assembly_de_bruijn(kmers_lolos)

    laporkan("Overlap greedy pada reads lolos", hasil_overlap, genom, k)
    laporkan("Unitig graf de Bruijn setelah penyaringan", hasil_graf, genom, k)

    print("\n=== Interpretasi dan batasan ===")
    print("- Overlap greedy memilih kecocokan lokal terbaik; tidak selalu optimal.")
    print("- Graf memakai simpul (k-1)-mer dan sisi k-mer; cabang memutus unitig.")
    print("- Reads panjang dapat menjembatani repetisi; graf k kecil pada demo")
    print("  ini membuang sebagian informasi keterhubungan dalam satu read.")
    print("- Total panjang unitig bisa menghitung ulang basa pada batas lintasan;")
    print("  jangan menganggapnya sebagai estimasi langsung ukuran genom.")
    print("- N50 mengukur kontinuitas, bukan kelengkapan atau ketepatan.")
    print("- Coverage rendah memutus assembly; galat menciptakan cabang semu.")
    print("- Repetisi dan heterozigositas dapat membuat lintasan alternatif.")
    print("- Penyaringan agresif dapat menghilangkan alel atau sekuens langka.")
    print("- Scaffold tidak dibuat: tidak ada bukti pasangan atau jarak antarkontig.")
    print("- Demo mengasumsikan satu orientasi dan overlap eksak; data nyata")
    print("  memerlukan penanganan reverse complement, galat, dan haplotipe.")

    print("\nAlur kerja: pilih data sesuai tujuan -> QC -> koreksi/penyaringan")
    print("-> assembly -> evaluasi kontinuitas, kelengkapan, dan ketepatan")
    print("-> scaffolding/polishing bila tersedia bukti pendukung.")
    print("Untuk data nyata, validasi memakai reads, penanda gen, dan bukti")
    print("struktural independen; referensi sempurna biasanya tidak tersedia.")


if __name__ == "__main__":
    main()
