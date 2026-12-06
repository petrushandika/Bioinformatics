"""Aljabar Linear & Matriks: demonstrasi bioinformatika tanpa pustaka eksternal."""

from math import atan2, cos, sin, sqrt

Vector = list[float]
Matrix = list[list[float]]
TOL = 1e-10


def shape(a: Matrix) -> tuple[int, int]:
    """Periksa bahwa matriks tidak kosong dan semua baris sama panjang."""
    if not a or not a[0]:
        raise ValueError("Matriks harus memiliki setidaknya satu elemen.")
    if any(len(row) != len(a[0]) for row in a):
        raise ValueError("Semua baris matriks harus sama panjang.")
    return len(a), len(a[0])


def dot(x: Vector, y: Vector) -> float:
    """Hasil kali titik; panjang vektor harus sama."""
    if len(x) != len(y):
        raise ValueError("Panjang kedua vektor harus sama.")
    return sum(a * b for a, b in zip(x, y))


def norm(x: Vector) -> float:
    """Norma Euclidean sebuah vektor."""
    return sqrt(dot(x, x))


def transpose(a: Matrix) -> Matrix:
    shape(a)
    return [list(column) for column in zip(*a)]


def add(a: Matrix, b: Matrix) -> Matrix:
    if shape(a) != shape(b):
        raise ValueError("Penjumlahan memerlukan bentuk matriks yang sama.")
    return [
        [x + y for x, y in zip(row_a, row_b)]
        for row_a, row_b in zip(a, b)
    ]


def scale(a: Matrix, factor: float) -> Matrix:
    shape(a)
    return [[factor * value for value in row] for row in a]


def matmul(a: Matrix, b: Matrix) -> Matrix:
    """Perkalian matriks, bukan perkalian elemen demi elemen."""
    _, columns_a = shape(a)
    rows_b, _ = shape(b)
    if columns_a != rows_b:
        raise ValueError("Jumlah kolom A harus sama dengan jumlah baris B.")
    columns_b = transpose(b)
    return [[dot(row, column) for column in columns_b] for row in a]


def rank(a: Matrix, tol: float = TOL) -> int:
    """Rank numerik melalui eliminasi Gauss dengan pivot parsial."""
    rows, columns = shape(a)
    work = [row[:] for row in a]
    pivot_row = 0

    for column in range(columns):
        if pivot_row == rows:
            break
        best = max(range(pivot_row, rows), key=lambda i: abs(work[i][column]))
        if abs(work[best][column]) <= tol:
            continue

        work[pivot_row], work[best] = work[best], work[pivot_row]
        for i in range(pivot_row + 1, rows):
            factor = work[i][column] / work[pivot_row][column]
            for j in range(column, columns):
                work[i][j] -= factor * work[pivot_row][j]
        pivot_row += 1

    return pivot_row


def solve(a: Matrix, b: Vector) -> Vector:
    """Selesaikan Ax = b untuk A persegi nonsingular, tanpa menghitung invers."""
    rows, columns = shape(a)
    if rows != columns or len(b) != rows:
        raise ValueError("A harus persegi dan panjang b harus sesuai.")

    work = [row[:] + [value] for row, value in zip(a, b)]

    for column in range(columns):
        best = max(range(column, rows), key=lambda i: abs(work[i][column]))
        if abs(work[best][column]) <= TOL:
            raise ValueError("Matriks singular atau terlalu dekat dengan singular.")

        work[column], work[best] = work[best], work[column]
        for i in range(column + 1, rows):
            factor = work[i][column] / work[column][column]
            for j in range(column, columns + 1):
                work[i][j] -= factor * work[column][j]

    result = [0.0] * columns
    for i in range(rows - 1, -1, -1):
        remainder = sum(work[i][j] * result[j] for j in range(i + 1, columns))
        result[i] = (work[i][-1] - remainder) / work[i][i]
    return result


def least_squares(a: Matrix, y: Vector) -> Vector:
    """Minimalkan ||A beta - y||² memakai persamaan normal untuk contoh kecil."""
    rows, _ = shape(a)
    if len(y) != rows:
        raise ValueError("Jumlah respons harus sama dengan jumlah baris A.")

    # AᵀA beta = Aᵀy. Tidak perlu membentuk invers matriks.
    # Untuk data besar atau hampir dependen, QR/SVD lebih stabil:
    # persamaan normal memperburuk bilangan kondisi matriks.
    at = transpose(a)
    return solve(matmul(at, a), [dot(column, y) for column in at])


def center(a: Matrix) -> tuple[Matrix, Vector]:
    """Kurangi setiap fitur dengan rerata kolomnya."""
    rows, columns = shape(a)
    means = [sum(row[j] for row in a) / rows for j in range(columns)]
    centered = [[value - means[j] for j, value in enumerate(row)] for row in a]
    return centered, means


def eigen_symmetric_2x2(a: Matrix) -> tuple[Vector, Matrix]:
    """Nilai eigen menurun dan vektor eigen satuan sebagai kolom V."""
    if shape(a) != (2, 2) or abs(a[0][1] - a[1][0]) > TOL:
        raise ValueError("Fungsi ini khusus matriks simetris 2 × 2.")

    diagonal_1, off_diagonal = a[0]
    diagonal_2 = a[1][1]
    midpoint = (diagonal_1 + diagonal_2) / 2
    radius = sqrt(((diagonal_1 - diagonal_2) / 2) ** 2 + off_diagonal**2)
    values = [midpoint + radius, midpoint - radius]

    angle = atan2(2 * off_diagonal, diagonal_1 - diagonal_2) / 2
    vectors = [[cos(angle), -sin(angle)], [sin(angle), cos(angle)]]
    return values, vectors


def print_matrix(label: str, a: Matrix) -> None:
    rows, columns = shape(a)
    print(f"{label} — bentuk {rows} × {columns}:")
    for row in a:
        print("  [" + ", ".join(f"{value:9.4f}" for value in row) + "]")


def max_error(a: Matrix, b: Matrix) -> float:
    if shape(a) != shape(b):
        raise ValueError("Bentuk matriks harus sama.")
    return max(
        abs(x - y)
        for row_a, row_b in zip(a, b)
        for x, y in zip(row_a, row_b)
    )


def main() -> None:
    print("ALJABAR LINEAR & MATRIKS — Mathematics")
    print("Seluruh perhitungan memakai standard library, tanpa NumPy.\n")

    # Ekspresi ilustratif: baris = sampel, kolom = gen.
    expression = [[1.0, 2.0], [2.0, 1.0], [3.0, 3.0]]

    print("1. REPRESENTASI DATA DAN OPERASI DASAR")
    print("X: tiga sampel (S1–S3), dua fitur (Gen A, Gen B).")
    print("x_ij adalah ekspresi gen j pada sampel i.")
    print_matrix("X", expression)
    print_matrix("X transpose: baris kini gen, kolom kini sampel", transpose(expression))
    print_matrix("X + X", add(expression, expression))
    print_matrix("2X", scale(expression, 2.0))
    print_matrix("XᵀX: (2 × 3)(3 × 2)", matmul(transpose(expression), expression))
    print_matrix("XXᵀ: (3 × 2)(2 × 3)", matmul(expression, transpose(expression)))
    print("Urutan perkalian penting: XᵀX dan XXᵀ bahkan berbeda ukuran.")
    print("Dalam NumPy, @ berarti perkalian matriks; * berarti elemen demi elemen.\n")

    print("2. VEKTOR, NORMA, JARAK, DAN KEMIRIPAN")
    x, y = expression[:2]
    distance = norm([a - b for a, b in zip(x, y)])
    cosine = dot(x, y) / (norm(x) * norm(y))
    print(f"S1 = {x}; S2 = {y}")
    print(f"Hasil kali titik S1·S2 = {dot(x, y):.4f}")
    print(f"Norma S1 = {norm(x):.4f}")
    print(f"Jarak Euclidean S1–S2 = {distance:.4f}")
    print(f"Kemiripan kosinus = {cosine:.4f} (mengukur keselarasan arah).")
    print("Kosinus tidak terdefinisi jika salah satu vektornya nol.\n")

    print("3. SISTEM LINEAR, INDEPENDENSI, DAN RANK")
    coefficients = [[2.0, 1.0], [1.0, -1.0]]
    response = [5.0, 1.0]
    solution = solve(coefficients, response)
    print("Sistem: 2u + v = 5 dan u - v = 1.")
    print(f"Solusi: u = {solution[0]:.4f}, v = {solution[1]:.4f}")
    dependent = [[1.0, 2.0], [2.0, 4.0], [3.0, 6.0]]
    print(f"Rank X = {rank(expression)}: kedua kolomnya independen linear.")
    print_matrix("D, dengan kolom kedua = 2 × kolom pertama", dependent)
    print(f"Rank D = {rank(dependent)}: hanya satu kolom independen.")
    print("Rank numerik di sini menggunakan toleransi absolut untuk data kecil.\n")

    print("4. KUADRAT TERKECIL: MODEL RESPONS BIOLOGIS")
    # Prediktor adalah ekspresi Gen A; kolom satu mengakomodasi intersep.
    design = [[1.0, row[0]] for row in expression]
    observed = [1.0, 2.0, 2.0]
    beta = least_squares(design, observed)
    predicted = [dot(row, beta) for row in design]
    residual = [actual - estimate for actual, estimate in zip(observed, predicted)]
    print(f"Model: respons ≈ {beta[0]:.4f} + {beta[1]:.4f} × ekspresi Gen A")
    for i, (actual, estimate) in enumerate(zip(observed, predicted), start=1):
        print(f"  S{i}: respons teramati = {actual:.4f}; prediksi = {estimate:.4f}")
    print(f"Jumlah kuadrat residual = {dot(residual, residual):.4f}")
    print("Persamaan normal hanya dipakai untuk demonstrasi kecil yang terkondisi baik.\n")

    print("5. EIGEN, PCA, DAN SVD")
    centered, means = center(expression)
    n, _ = shape(centered)
    covariance = scale(matmul(transpose(centered), centered), 1.0 / (n - 1))
    print(f"Rerata fitur = {means}; PCA berikut memusatkan, tanpa standardisasi.")
    print_matrix("X terpusat", centered)
    print_matrix("Kovarians sampel C = XcᵀXc / (n - 1)", covariance)

    eigenvalues, vectors = eigen_symmetric_2x2(covariance)
    print(f"Nilai eigen C = {[round(value, 4) for value in eigenvalues]}")
    print_matrix("V: arah komponen utama sebagai kolom", vectors)
    print("Setiap pasangan memenuhi C v = λ v; λ adalah varians sepanjang v.")

    scores = matmul(centered, vectors)
    print_matrix("Skor PCA = Xc V", scores)
    total_variance = sum(eigenvalues)
    for i, value in enumerate(eigenvalues, start=1):
        print(f"PC{i} menjelaskan {100 * value / total_variance:.2f}% varians.")
    print("PC1 merangkum variasi bersama kedua gen menjadi satu angka per sampel.")

    # SVD tipis untuk contoh n × 2 ini: Xc = U Sigma Vᵀ.
    # Karena XcᵀXc = (n - 1)C, singular value = sqrt((n - 1)λ).
    singular_values = [sqrt(max(0.0, (n - 1) * value)) for value in eigenvalues]
    if any(value <= TOL for value in singular_values):
        raise ValueError("Demonstrasi konstruksi U ini memerlukan rank kolom penuh.")
    u = [
        [row[j] / singular_values[j] for j in range(2)]
        for row in scores
    ]
    sigma = [[singular_values[0], 0.0], [0.0, singular_values[1]]]
    reconstructed = matmul(matmul(u, sigma), transpose(vectors))
    print(f"Nilai singular Xc = {[round(value, 4) for value in singular_values]}")
    print_matrix("U pada SVD tipis", u)
    print(f"Galat maksimum rekonstruksi U Sigma Vᵀ = {max_error(centered, reconstructed):.2e}")

    # Rekonstruksi rank satu hanya memakai skor dan arah PC1.
    reduced = [[row[0]] for row in scores]
    direction = [[vectors[0][0], vectors[1][0]]]
    approximate_centered = matmul(reduced, direction)
    approximate = [
        [value + means[j] for j, value in enumerate(row)]
        for row in approximate_centered
    ]
    print_matrix("Rekonstruksi ekspresi dari PC1 saja, setelah rerata dikembalikan", approximate)
    print("Reduksi dimensi menghemat representasi, tetapi membuang variasi PC2.")
    print("Tanda vektor eigen boleh terbalik tanpa mengubah makna PCA.")

    # Pemeriksaan otomatis agar contoh sekaligus berfungsi sebagai uji kecil.
    assert max_error(reconstructed, centered) < TOL
    assert rank(expression) == 2
    assert rank(dependent) == 1
    assert all(abs(dot(column, residual)) < TOL for column in transpose(design))
    print("\nPemeriksaan rank, ortogonalitas residual, dan rekonstruksi SVD: LULUS.")


if __name__ == "__main__":
    main()
