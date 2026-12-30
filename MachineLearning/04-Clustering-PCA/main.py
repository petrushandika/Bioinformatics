"""Clustering dan PCA ekspresi gen, hanya dengan standard library Python 3.12."""

from math import atan2, cos, log2, sin, sqrt


def transpose(matrix):
    """Balik orientasi matriks: gen × sampel menjadi sampel × gen."""
    return [list(column) for column in zip(*matrix)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def squared_distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def euclidean_distance(a, b):
    return sqrt(squared_distance(a, b))


def correlation_distance(a, b):
    """Jarak 1 - Pearson; fokus pada pola, bukan besar ekspresi absolut."""
    mean_a, mean_b = sum(a) / len(a), sum(b) / len(b)
    centered_a = [x - mean_a for x in a]
    centered_b = [x - mean_b for x in b]
    denominator = sqrt(dot(centered_a, centered_a) * dot(centered_b, centered_b))
    if denominator <= 1e-15:
        raise ValueError("Korelasi tidak terdefinisi untuk profil konstan.")
    correlation = max(-1.0, min(1.0, dot(centered_a, centered_b) / denominator))
    return 1.0 - correlation


def preprocess(counts, minimum_count=10, minimum_samples=3, scale=False):
    """Saring gen, normalisasi CPM sederhana, log-transform, lalu centering."""
    sample_count = len(counts[0])
    library_sizes = [
        sum(row[i] for row in counts) for i in range(sample_count)
    ]
    if any(size <= 0 for size in library_sizes):
        raise ValueError("Setiap sampel harus memiliki total count positif.")

    retained = [
        j for j, row in enumerate(counts)
        if sum(value >= minimum_count for value in row) >= minimum_samples
    ]
    if not retained:
        raise ValueError("Tidak ada gen yang lolos penyaringan.")

    # Ukuran pustaka dihitung dari semua gen sebelum penyaringan.
    log_expression = [
        [
            log2(1.0 + counts[j][i] * 1_000_000 / library_sizes[i])
            for j in retained
        ]
        for i in range(sample_count)
    ]

    means = [
        sum(row[j] for row in log_expression) / sample_count
        for j in range(len(retained))
    ]
    centered = [
        [value - means[j] for j, value in enumerate(row)]
        for row in log_expression
    ]

    if scale:
        standard_deviations = [
            sqrt(sum(row[j] ** 2 for row in centered) / (sample_count - 1))
            for j in range(len(retained))
        ]
        centered = [
            [
                value / standard_deviations[j]
                if standard_deviations[j] > 1e-12 else 0.0
                for j, value in enumerate(row)
            ]
            for row in centered
        ]

    return retained, library_sizes, log_expression, centered


def symmetric_eigen(matrix, tolerance=1e-12):
    """Dekomposisi eigen matriks simetris kecil dengan rotasi Jacobi."""
    size = len(matrix)
    a = [row[:] for row in matrix]
    vectors = [
        [float(i == j) for j in range(size)] for i in range(size)
    ]

    for _ in range(100 * size * size):
        if size < 2:
            break

        p, q = max(
            ((i, j) for i in range(size) for j in range(i + 1, size)),
            key=lambda pair: abs(a[pair[0]][pair[1]]),
        )
        if abs(a[p][q]) < tolerance:
            break

        angle = 0.5 * atan2(2.0 * a[p][q], a[q][q] - a[p][p])
        c, s = cos(angle), sin(angle)
        app, aqq, apq = a[p][p], a[q][q], a[p][q]

        for i in range(size):
            if i not in (p, q):
                aip, aiq = a[i][p], a[i][q]
                a[i][p] = a[p][i] = c * aip - s * aiq
                a[i][q] = a[q][i] = s * aip + c * aiq

        a[p][p] = c * c * app - 2 * s * c * apq + s * s * aqq
        a[q][q] = s * s * app + 2 * s * c * apq + c * c * aqq
        a[p][q] = a[q][p] = 0.0

        for i in range(size):
            vip, viq = vectors[i][p], vectors[i][q]
            vectors[i][p] = c * vip - s * viq
            vectors[i][q] = s * vip + c * viq
    else:
        raise RuntimeError("Rotasi Jacobi belum konvergen.")

    order = sorted(range(size), key=lambda j: a[j][j], reverse=True)
    values = [max(0.0, a[j][j]) for j in order]
    loadings = [[vectors[i][j] for i in range(size)] for j in order]

    # Tanda eigenvector bebas; konvensi ini membuat tampilan konsisten.
    for loading in loadings:
        largest = max(range(size), key=lambda j: abs(loading[j]))
        if loading[largest] < 0:
            loading[:] = [-value for value in loading]

    return values, loadings


def pca(centered):
    """PCA atas matriks sampel × gen yang sudah dipusatkan."""
    n, p = len(centered), len(centered[0])
    covariance = [
        [
            sum(row[i] * row[j] for row in centered) / (n - 1)
            for j in range(p)
        ]
        for i in range(p)
    ]
    eigenvalues, loadings = symmetric_eigen(covariance)
    total_variance = sum(eigenvalues)
    if total_variance <= 1e-12:
        raise ValueError("PCA memerlukan data dengan variasi positif.")

    ratios = [value / total_variance for value in eigenvalues]
    scores = [[dot(row, loading) for loading in loadings] for row in centered]
    return scores, loadings, ratios


def kmeans(data, k=2, maximum_iterations=100):
    """K-means deterministik: inisialisasi titik terjauh, tanpa label kondisi."""
    if not 1 <= k <= len(data):
        raise ValueError("k harus berada antara 1 dan jumlah sampel.")

    centers = [data[0][:]]
    while len(centers) < k:
        candidate = max(
            range(len(data)),
            key=lambda i: min(squared_distance(data[i], c) for c in centers),
        )
        if min(squared_distance(data[candidate], c) for c in centers) <= 1e-15:
            raise ValueError("Jumlah profil berbeda lebih kecil daripada k.")
        centers.append(data[candidate][:])

    previous_labels = None
    for _ in range(maximum_iterations):
        labels = [
            min(range(k), key=lambda j: squared_distance(row, centers[j]))
            for row in data
        ]
        new_centers = []
        for cluster in range(k):
            members = [row for row, label in zip(data, labels) if label == cluster]
            if not members:
                raise ValueError("Cluster kosong; coba inisialisasi atau k lain.")
            new_centers.append([
                sum(row[j] for row in members) / len(members)
                for j in range(len(data[0]))
            ])

        centers = new_centers
        if labels == previous_labels:
            break
        previous_labels = labels
    else:
        raise RuntimeError("K-means belum konvergen.")

    inertia = sum(
        squared_distance(row, centers[label]) for row, label in zip(data, labels)
    )
    return labels, inertia


def hierarchical(data, names, distance):
    """Agglomerative clustering dengan average linkage antaranggota asli."""
    clusters = [(i,) for i in range(len(data))]
    distances = [
        [distance(a, b) for b in data] for a in data
    ]
    history = []

    def describe(cluster):
        return "{" + ", ".join(names[i] for i in cluster) + "}"

    while len(clusters) > 1:
        candidates = []
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                mean_distance = sum(
                    distances[a][b] for a in clusters[i] for b in clusters[j]
                ) / (len(clusters[i]) * len(clusters[j]))
                candidates.append((mean_distance, i, j))

        height, i, j = min(candidates)
        left, right = clusters[i], clusters[j]
        history.append((describe(left), describe(right), height))
        clusters = [
            cluster for index, cluster in enumerate(clusters)
            if index not in (i, j)
        ]
        clusters.append(tuple(sorted(left + right)))

    return history


def main():
    # Data sintetis: baris = gen, kolom = sampel; bukan data pasien.
    samples = ["S1", "S2", "S3", "S4", "S5", "S6"]
    genes = [
        "Marker_A1", "Marker_A2", "Marker_B1", "Marker_B2",
        "Housekeeping", "Sensitif_batch", "Ekspresi_rendah",
    ]
    counts = [
        [180, 205, 190, 22, 25, 20],
        [140, 155, 150, 18, 22, 19],
        [20, 24, 21, 175, 200, 185],
        [16, 19, 18, 135, 150, 145],
        [100, 108, 102, 101, 110, 104],
        [38, 68, 40, 66, 39, 70],
        [0, 1, 0, 2, 0, 1],
    ]
    conditions = ["A", "A", "A", "B", "B", "B"]
    batches = ["X", "Y", "X", "Y", "X", "Y"]

    print("CLUSTERING & PCA UNTUK DATA EKSPRESI GEN")
    print("Data sintetis: 7 gen × 6 sampel. Metadata hanya untuk interpretasi.")
    print("\n1. Prapemrosesan")
    retained, sizes, log_expression, centered = preprocess(counts, scale=False)
    selected_genes = [genes[j] for j in retained]
    removed = [name for j, name in enumerate(genes) if j not in retained]
    print("Filter: count >= 10 pada minimal 3 sampel.")
    print("Gen dibuang:", ", ".join(removed))
    print("Gen dipakai:", ", ".join(selected_genes))
    print("Total count:", ", ".join(
        f"{sample}={size}" for sample, size in zip(samples, sizes)
    ))
    print("Transformasi: log2(1 + CPM), kemudian centering per gen.")
    print("Scaling tidak digunakan; gen tidak dipaksa memiliki varians sama.")
    print(f"Orientasi analisis: {len(centered)} sampel × {len(retained)} fitur.")

    print("\n2. PCA")
    scores, loadings, ratios = pca(centered)
    print(f"Varians dijelaskan: PC1={ratios[0]:.2%}; PC2={ratios[1]:.2%}")
    print(f"Total dua PC pertama: {sum(ratios[:2]):.2%}")
    print("Skor = koordinat sampel pada sumbu PC; bukan probabilitas.")
    print(f"{'Sampel':<8} {'Kondisi':<9} {'Batch':<7} {'PC1':>9} {'PC2':>9}")
    for i, sample in enumerate(samples):
        print(
            f"{sample:<8} {conditions[i]:<9} {batches[i]:<7} "
            f"{scores[i][0]:>9.3f} {scores[i][1]:>9.3f}"
        )

    for component in range(2):
        strongest = sorted(
            range(len(selected_genes)),
            key=lambda j: abs(loadings[component][j]),
            reverse=True,
        )[:3]
        print(f"Loading terbesar |nilai| pada PC{component + 1}:")
        for j in strongest:
            print(f"  {selected_genes[j]:<17} {loadings[component][j]:+.4f}")
    print("Loading adalah bobot gen; tanda seluruh sumbu PC dapat dibalik.")

    print("\n3. K-means pada semua fitur hasil prapemrosesan, bukan hanya PC1–PC2")
    labels, inertia = kmeans(centered, k=2)
    for cluster in range(2):
        members = [
            f"{samples[i]}(kondisi={conditions[i]}, batch={batches[i]})"
            for i, label in enumerate(labels) if label == cluster
        ]
        print(f"Cluster {cluster + 1}: " + ", ".join(members))
    print(f"Inertia / jumlah kuadrat jarak ke centroid: {inertia:.4f}")
    print("k=2 ditentukan sebelumnya; nomor cluster tidak bermakna biologis.")

    print("\n4. Hierarchical clustering sampel: average linkage")
    for title, matrix, distance in [
        ("Euclidean pada data centered", centered, euclidean_distance),
        ("1 - Pearson pada profil log-CPM sebelum centering", log_expression,
         correlation_distance),
    ]:
        print(f"\n{title}:")
        for left, right, height in hierarchical(matrix, samples, distance):
            print(f"  {left} + {right}; jarak penggabungan={height:.4f}")
    print("Hierarki tidak memerlukan k di awal; jumlah kelompok dipilih saat dipotong.")
    print("Dua ukuran jarak di atas berbeda makna dan tidak harus memberi pohon sama.")

    print("\n5. Contoh clustering gen: kemiripan profil lintas sampel")
    gene_profiles = transpose(log_expression)
    gene_history = hierarchical(gene_profiles, selected_genes, correlation_distance)
    for left, right, height in gene_history[:3]:
        print(f"  {left} + {right}; jarak 1 - Pearson={height:.4f}")

    print("\n6. Interpretasi dan keterbatasan")
    print("- Bandingkan kelompok dan skor PC dengan kondisi serta batch pada tabel.")
    print("- Kedekatan sampel menunjukkan kemiripan, bukan bukti sebab-akibat.")
    print("- Sampel menyendiri perlu diperiksa QC-nya; jangan otomatis dibuang.")
    print("- Gen dominan dapat membantu hipotesis, bukan membuktikan mekanisme.")
    print("- CPM sederhana tidak mengatasi seluruh bias komposisi RNA-seq.")
    print("- Data nyata memerlukan QC, normalisasi/transformasi yang sesuai desain,")
    print("  pemeriksaan batch, replikasi biologis, dan evaluasi kestabilan cluster.")
    print("- Scaling dapat menguatkan noise gen bervariasi rendah; gunakan beralasan.")
    print("- K-means sensitif terhadap k, inisialisasi, outlier, dan bentuk kelompok.")
    print("- Contoh kecil ini bukan uji diferensial ekspresi atau validasi klinis.")


if __name__ == "__main__":
    main()
