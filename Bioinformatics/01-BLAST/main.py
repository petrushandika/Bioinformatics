"""BLAST & Sequence Alignment: demonstrasi edukatif, bukan implementasi BLAST."""

from dataclasses import dataclass
from math import exp, log


MATCH = 2
MISMATCH = -1
GAP = -2


@dataclass(frozen=True)
class Alignment:
    """Koordinat internal memakai indeks 0 dan interval setengah terbuka."""

    query: str
    target: str
    score: int
    query_start: int
    query_end: int
    target_start: int
    target_end: int


def validate_dna(sequence: str) -> None:
    """Contoh ini hanya menerima DNA sederhana tanpa simbol ambigu."""
    if not sequence or set(sequence) - set("ACGT"):
        raise ValueError("Sekuens harus tidak kosong dan hanya mengandung A/C/G/T.")


def align(query: str, target: str, *, local: bool) -> Alignment:
    """Needleman–Wunsch (global) atau Smith–Waterman (lokal), gap linear.

    Kompleksitas waktu dan memori O(len(query) * len(target)).
    Bila skor seri, prioritas traceback: diagonal, atas, lalu kiri.
    """
    validate_dna(query)
    validate_dna(target)

    n, m = len(query), len(target)
    scores = [[0] * (m + 1) for _ in range(n + 1)]
    trace = [[""] * (m + 1) for _ in range(n + 1)]

    if not local:
        for i in range(1, n + 1):
            scores[i][0] = i * GAP
            trace[i][0] = "atas"
        for j in range(1, m + 1):
            scores[0][j] = j * GAP
            trace[0][j] = "kiri"

    best_score, best_i, best_j = 0, 0, 0

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            substitution = MATCH if query[i - 1] == target[j - 1] else MISMATCH
            options = [
                (scores[i - 1][j - 1] + substitution, "diagonal"),
                (scores[i - 1][j] + GAP, "atas"),
                (scores[i][j - 1] + GAP, "kiri"),
            ]
            value, direction = max(options, key=lambda item: item[0])
            if local and value <= 0:
                value, direction = 0, ""
            scores[i][j] = value
            trace[i][j] = direction

            if local and value > best_score:
                best_score, best_i, best_j = value, i, j

    i, j = (best_i, best_j) if local else (n, m)
    end_i, end_j = i, j
    final_score = best_score if local else scores[n][m]
    aligned_query, aligned_target = [], []

    while i > 0 or j > 0:
        if local and scores[i][j] == 0:
            break
        direction = trace[i][j]
        if direction == "diagonal":
            aligned_query.append(query[i - 1])
            aligned_target.append(target[j - 1])
            i -= 1
            j -= 1
        elif direction == "atas":
            aligned_query.append(query[i - 1])
            aligned_target.append("-")
            i -= 1
        elif direction == "kiri":
            aligned_query.append("-")
            aligned_target.append(target[j - 1])
            j -= 1
        else:
            break

    return Alignment(
        query="".join(reversed(aligned_query)),
        target="".join(reversed(aligned_target)),
        score=final_score,
        query_start=i,
        query_end=end_i,
        target_start=j,
        target_end=end_j,
    )


def alignment_counts(result: Alignment) -> tuple[int, int, int]:
    """Hitung match, mismatch, dan jumlah kolom gap."""
    matches = mismatches = gaps = 0
    for a, b in zip(result.query, result.target):
        if "-" in (a, b):
            gaps += 1
        elif a == b:
            matches += 1
        else:
            mismatches += 1
    return matches, mismatches, gaps


def show_alignment(title: str, result: Alignment, query_length: int) -> None:
    """Cetak alignment beserta metrik dengan penyebut yang eksplisit."""
    print(f"\n{title}")
    if not result.query:
        print("Tidak ada alignment lokal dengan skor positif.")
        return

    matches, mismatches, gaps = alignment_counts(result)
    reconstructed_score = MATCH * matches + MISMATCH * mismatches + GAP * gaps
    assert reconstructed_score == result.score

    markers = "".join(
        " " if "-" in (a, b) else "|" if a == b else "."
        for a, b in zip(result.query, result.target)
    )
    print(f"Query  {result.query}")
    print(f"       {markers}")
    print(f"Target {result.target}")
    print(
        "Koordinat 1-based inklusif: "
        f"query {result.query_start + 1}–{result.query_end}; "
        f"target {result.target_start + 1}–{result.target_end}"
    )
    print(
        f"Match={matches}, mismatch={mismatches}, kolom gap={gaps}; "
        f"skor=2×{matches}-{mismatches}-2×{gaps}={result.score}"
    )
    identity = 100 * matches / len(result.query)
    coverage = 100 * (result.query_end - result.query_start) / query_length
    print(f"Identity = match / semua kolom alignment = {identity:.1f}%")
    print(f"Query coverage = rentang query teralign / panjang query = {coverage:.1f}%")


def exact_seeds(query: str, target: str, word_size: int) -> list[tuple[int, int]]:
    """Cari semua pasangan posisi word identik; hanya untai maju."""
    if word_size < 1:
        raise ValueError("Ukuran word harus positif.")
    positions: dict[str, list[int]] = {}
    for j in range(len(target) - word_size + 1):
        word = target[j:j + word_size]
        positions.setdefault(word, []).append(j)

    seeds = []
    for i in range(len(query) - word_size + 1):
        word = query[i:i + word_size]
        seeds.extend((i, j) for j in positions.get(word, []))
    return seeds


def search_demo(query: str, database: dict[str, str], word_size: int) -> None:
    """Filter exact seed, lalu alignment lokal eksak pada setiap kandidat.

    Ini sengaja BUKAN algoritme ekstensi BLAST. Smith–Waterman dijalankan
    pada seluruh target yang lolos, bukan hanya di sekitar seed.
    """
    print(f"\n=== 3. Pencarian mini: filter word identik sepanjang {word_size} ===")
    print("Hanya untai maju; bukan BLAST asli dan tidak mencari reverse complement.")
    hits = []
    for name, target in database.items():
        seeds = exact_seeds(query, target, word_size)
        if not seeds:
            print(f"{name}: dilewati karena tidak memiliki exact seed.")
            continue
        result = align(query, target, local=True)
        hits.append((name, len(seeds), result))

    hits.sort(key=lambda item: (-item[2].score, item[0]))
    for rank, (name, seed_count, result) in enumerate(hits, start=1):
        print(f"Peringkat {rank}: {name}; pasangan seed={seed_count}; skor={result.score}")

    if hits:
        name, _, result = hits[0]
        show_alignment(f"Alignment kandidat terbaik: {name}", result, len(query))

    print("Word lebih panjang dapat mempercepat filter, tetapi melewatkan kemiripan.")
    print("BLAST memakai seed-and-extend serta statistik yang jauh lebih lengkap.")


def show_statistical_example() -> None:
    """Ilustrasikan rumus statistik, tanpa mengklaim parameter terkalibrasi."""
    print("\n=== 4. Bit score dan E-value: ilustrasi rumus saja ===")
    raw_score = 24
    lambda_value, k_value = 0.5, 0.1
    query_length, database_length = 20, 10_000

    bit_score = (lambda_value * raw_score - log(k_value)) / log(2)
    e_value = (
        k_value * query_length * database_length * exp(-lambda_value * raw_score)
    )
    print(
        f"Contoh HIPOTETIS: S={raw_score}, lambda={lambda_value}, K={k_value}, "
        f"m={query_length}, n={database_length}."
    )
    print(f"Bit score = (lambda×S - ln K) / ln 2 = {bit_score:.2f} bit")
    print(f"E ≈ Kmn exp(-lambda×S) = mn×2^(-bit score) = {e_value:.4g}")
    print(f"Jika basis data 10× lebih besar, E menjadi sekitar {10 * e_value:.4g}.")
    print("Lambda dan K di sini dipilih untuk ilustrasi, BUKAN hasil kalibrasi.")
    print("Jangan gunakan angka ini untuk menilai signifikansi hit demonstrasi.")
    print("BLAST nyata memakai parameter statistik dan panjang efektif yang sesuai.")
    print("E-value: perkiraan jumlah hit kebetulan dengan skor setara atau lebih baik;")
    print("bukan probabilitas bahwa dua sekuens tidak berkerabat.")


def main() -> None:
    print("BLAST & SEQUENCE ALIGNMENT — DNA pendek, standard library Python")
    print("Skema latihan: match +2, mismatch -1, gap -2 per posisi.")
    print("'|' = match, '.' = mismatch, spasi = gap.")

    query = "ACGTCGAT"
    target = "TTACGTACGATGG"
    print(f"\nQuery asli : {query}")
    print(f"Target asli: {target}")
    show_alignment(
        "=== 1. Global: menyelaraskan seluruh kedua sekuens ===",
        align(query, target, local=False),
        len(query),
    )
    show_alignment(
        "=== 2. Lokal: mencari pasangan subsekuens berskor terbaik ===",
        align(query, target, local=True),
        len(query),
    )
    print("Global cocok untuk sekuens yang berkorespondensi sepanjang panjangnya;")
    print("lokal cocok untuk domain atau fragmen di dalam sekuens lebih panjang.")

    database = {
        "fragmen_dengan_insersi": target,
        "query_utuh_dengan_flank": "GGGACGTCGATCCC",
        "mirip_satu_substitusi": "TTACGTTGATGG",
        "kompleksitas_rendah": "AAAAAAAAAAAA",
    }
    search_demo(query, database, word_size=3)
    show_statistical_example()

    print("\n=== 5. Gap affine dan substitusi protein ===")
    print("Kode memakai gap linear: gap panjang 3 memberi penalti 3×2 = 6.")
    print("Contoh affine: go=4, ge=1; P(3)=4+(3-1)×1=6; P(1)=4.")
    print("Tiga gap terpisah panjang 1 berpenalti 12 pada contoh affine tersebut.")
    print("Affine membedakan membuka dan memperpanjang gap; konvensi alat bervariasi.")
    print("Protein lazim memakai matriks seperti BLOSUM62, bukan mismatch seragam.")
    print("Contoh entri BLOSUM62: L→I = +2, sedangkan L→D = -4.")
    print("Substitusi konservatif dapat bernilai positif walaupun bukan identity.")

    print("\n=== 6. Memilih keluarga BLAST ===")
    for program, description in (
        ("blastn", "query nukleotida → basis data nukleotida"),
        ("blastp", "query protein → basis data protein"),
        ("blastx", "query nukleotida diterjemahkan → basis data protein"),
        ("tblastn", "query protein → basis data nukleotida diterjemahkan"),
        ("tblastx", "query dan basis data nukleotida sama-sama diterjemahkan"),
    ):
        print(f"{program:8s}: {description}")
    print("Pencarian terjemahan umumnya mempertimbangkan enam reading frame.")

    print("\n=== 7. Batas interpretasi biologis ===")
    print("- Identity tinggi pada fragmen pendek belum berarti coverage tinggi.")
    print("- Nilai identity, coverage, bit score, dan E-value harus dibaca bersama.")
    print("- Sekuens berulang/kompleksitas rendah dapat menghasilkan hit menyesatkan.")
    print("- Kemiripan mendukung hipotesis homologi, bukan bukti fungsi identik.")
    print("- Homologi adalah hubungan kekerabatan, bukan persentase identity.")
    print("- Alignment adalah model korespondensi, bukan rekaman pasti evolusi.")
    print("- Daftar hit BLAST bukan multiple sequence alignment (MSA).")
    print("- Kesimpulan fungsi perlu konteks domain, anotasi, dan bukti tambahan.")


if __name__ == "__main__":
    main()
