"""Demo Gene Ontology & Pathway Enrichment dengan standard library Python."""

from math import comb, fsum


def hypergeometric_tail(N, K, n, k):
    """Hitung P(X >= k): peluang overlap sebesar k atau lebih secara kebetulan."""
    if not (0 <= K <= N and 0 <= n <= N):
        raise ValueError("Ukuran populasi, gene set, atau daftar tidak valid.")

    minimum = max(0, n - (N - K))
    maximum = min(K, n)
    if k <= minimum:
        return 1.0
    if k > maximum:
        return 0.0

    denominator = comb(N, n)
    probability = fsum(
        comb(K, x) * comb(N - K, n - x) / denominator
        for x in range(k, maximum + 1)
    )
    return min(1.0, probability)


def benjamini_hochberg(p_values):
    """Kembalikan p terkoreksi BH dalam urutan pengujian semula."""
    count = len(p_values)
    order = sorted(range(count), key=p_values.__getitem__)
    adjusted = [1.0] * count
    running_minimum = 1.0

    # Minimum kumulatif dari belakang menjaga monotonisitas koreksi BH.
    for position in range(count - 1, -1, -1):
        index = order[position]
        rank = position + 1
        running_minimum = min(
            running_minimum, p_values[index] * count / rank
        )
        adjusted[index] = running_minimum

    return adjusted


def over_representation(background, selected, gene_sets):
    """Uji setiap gene set terhadap background eksperimen yang sama."""
    if not selected or not selected <= background:
        raise ValueError("Daftar terpilih harus tidak kosong dan masuk background.")

    N, n = len(background), len(selected)
    results = []

    for label, category, members in gene_sets:
        # Hanya gen yang dapat terpilih dalam eksperimen yang dihitung.
        eligible = members & background
        K = len(eligible)
        if K == 0:
            raise ValueError("Gene set kosong setelah dibatasi ke background.")

        overlap = selected & eligible
        k = len(overlap)
        expected = n * K / N
        results.append(
            {
                "label": label,
                "category": category,
                "K": K,
                "k": k,
                "expected": expected,
                "fold": k / expected,
                "p": hypergeometric_tail(N, K, n, k),
                "overlap": overlap,
            }
        )

    # Semua hipotesis yang diuji masuk koreksi, bukan hanya yang signifikan.
    adjusted = benjamini_hochberg([row["p"] for row in results])
    for row, value in zip(results, adjusted):
        row["bh"] = value

    return sorted(results, key=lambda row: (row["bh"], row["p"]))


def unweighted_enrichment_score(ranked_genes, members):
    """Ilustrasi running-sum tak berbobot; bukan implementasi lengkap GSEA."""
    if len(set(ranked_genes)) != len(ranked_genes):
        raise ValueError("Daftar peringkat tidak boleh memiliki gen duplikat.")

    hits = set(ranked_genes) & members
    total = len(ranked_genes)
    hit_count = len(hits)
    if not 0 < hit_count < total:
        raise ValueError("Diperlukan setidaknya satu hit dan satu non-hit.")

    running = 0.0
    best = 0.0
    best_rank = 0
    for rank, gene in enumerate(ranked_genes, start=1):
        if gene in hits:
            running += 1 / hit_count
        else:
            running -= 1 / (total - hit_count)
        if abs(running) > abs(best):
            best = running
            best_rank = rank

    return best, best_rank


def make_genes(*numbers):
    """Bentuk ID gen sintetis yang konsisten, bukan simbol gen organisme nyata."""
    return {f"G{number:02d}" for number in numbers}


def main():
    # Semua data dibuat langsung di memori, tanpa akses berkas atau jaringan.
    background = make_genes(*range(1, 61))
    selected = make_genes(1, 2, 3, 4, 5, 6, 7, 15, 24, 40)

    # Keanggotaan ilustratif, bukan anotasi GO/Reactome/KEGG yang sesungguhnya.
    # Tidak ada propagasi anotasi melalui hubungan DAG pada demo ini.
    gene_sets = [
        ("Respons stres", "GO-BP", make_genes(*range(1, 11))),
        ("Respons seluler", "GO-BP", make_genes(*range(1, 19))),
        ("Aktivitas kinase", "GO-MF", make_genes(1, 2, 3, 11, 12, 13, 14, 15)),
        ("Membran", "GO-CC", make_genes(2, 4, 6, 20, 21, 22, 23, 24)),
        ("Sinyal A", "Pathway", make_genes(1, 2, 3, 4, 5, 6, 15, 31)),
        ("Metabolisme B", "Pathway", make_genes(*range(25, 36))),
        ("Perbaikan DNA", "GO-BP", make_genes(7, 16, 26, 36, 40, 45)),
    ]

    print("GENE ONTOLOGY & PATHWAY ENRICHMENT — DATA SINTETIS")
    print("=" * 76)
    print("Anotasi: hubungan gen dengan istilah fungsi atau lokasi.")
    print("Gene set: kumpulan gen yang berbagi suatu anotasi/kriteria.")
    print("Enrichment: pengujian keterkaitan gene set dengan hasil eksperimen.")
    print("GO: BP = proses, MF = aktivitas molekuler, CC = lokasi/kompleks.")
    print("Pathway memodelkan komponen dan hubungan dalam suatu jalur.")
    print("Nama dan keanggotaan di sini hanya ilustrasi, bukan anotasi resmi.")

    annotated = set().union(*(members for _, _, members in gene_sets))
    unannotated = background - annotated
    print(f"\nBackground: {len(background)} gen yang dapat diuji eksperimen.")
    print(f"Daftar terpilih: {len(selected)} gen; ID unik dan konsisten.")
    print("Gen terpilih:", ", ".join(sorted(selected)))
    print(f"Gen background tanpa anotasi contoh: {len(unannotated)}.")
    print("Gen tanpa anotasi tetap dipertahankan dalam background.")
    print("Pada data nyata, background bukan otomatis semua gen genom.")

    results = over_representation(background, selected, gene_sets)

    print("\n1. OVER-REPRESENTATION ANALYSIS (ORA)")
    print("H0: daftar berukuran n dipilih acak dari N gen background.")
    print("Uji hipergeometrik satu sisi: p = P(X >= overlap teramati).")
    print("K = ukuran gene set; k = overlap; E[k] = n*K/N.")
    print("Fold = k/E[k]; BH = p terkoreksi Benjamini-Hochberg.")
    print()
    print(
        f"{'Istilah':<20} {'Jenis':<8} {'K':>3} {'k':>3} "
        f"{'E[k]':>6} {'Fold':>6} {'p':>10} {'BH':>10}"
    )
    print("-" * 82)
    for row in results:
        print(
            f"{row['label']:<20} {row['category']:<8} "
            f"{row['K']:>3} {row['k']:>3} {row['expected']:>6.2f} "
            f"{row['fold']:>6.2f} {row['p']:>10.3g} {row['bh']:>10.3g}"
        )

    significant = [row for row in results if row["bh"] <= 0.05]
    print(f"\nAmbang BH <= 0.05: {len(significant)} dari {len(results)} gene set.")
    for row in significant:
        print(f"- {row['label']}: overlap {', '.join(sorted(row['overlap']))}")
    print("BH bukan probabilitas bahwa satu hasil tertentu adalah salah.")
    print("Kontrol FDR BH memiliki asumsi ketergantungan antarpengujian.")

    print("\n2. ILUSTRASI ANALISIS BERBASIS PERINGKAT")
    print("Gunakan seluruh gen berperingkat, bukan hanya daftar lolos ambang.")
    print("Peringkat sintetis ini sengaja menempatkan gen terpilih di atas.")
    ranked = sorted(selected) + sorted(background - selected)
    score, peak_rank = unweighted_enrichment_score(ranked, gene_sets[0][2])
    print("Set contoh:", gene_sets[0][0])
    print("Running-sum naik 1/K pada anggota dan turun 1/(N-K) pada nonanggota.")
    print(f"ES tak berbobot = {score:+.3f}; ekstrem pada peringkat {peak_rank}.")
    print("ES positif: anggota cenderung berada di bagian atas peringkat.")
    print("Ini statistik deskriptif, bukan NES atau nilai p GSEA.")
    print("Inferensi memerlukan skema permutasi yang sesuai desain eksperimen.")

    print("\n3. INTERPRETASI DAN KETERBATASAN")
    print("- Fold adalah ukuran efek; p juga dipengaruhi ukuran sampel/gene set.")
    print("- Pengayaan tidak membuktikan aktivasi, inhibisi, atau kausalitas.")
    print("- Daftar naik dan turun sebaiknya ditafsirkan secara terpisah.")
    print("- GO berupa DAG; istilah berkerabat dapat berbagi banyak gen.")
    print("- Relasi is_a, part_of, dan regulates tidak boleh disamakan.")
    print("- Pewarisan anotasi harus mengikuti aturan relasi yang sesuai.")
    print("- Istilah tumpang tindih bukan bukti biologis yang independen.")
    print("- Kode bukti anotasi menjelaskan sumber, bukan skor mutu universal.")
    print("- Bias riset, panjang gen, dan peluang deteksi dapat memengaruhi hasil.")
    print("- Gen tanpa anotasi bukan berarti tidak memiliki fungsi.")
    print("- Catat spesies, versi basis data, pemetaan ID, dan background.")
    print("- Hasil ini membangun hipotesis; validasi biologis tetap diperlukan.")


if __name__ == "__main__":
    main()
