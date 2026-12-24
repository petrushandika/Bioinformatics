"""Demonstrasi edukatif pembacaan kepercayaan struktur protein.

Hanya menggunakan standard library Python 3.12.
Tidak menjalankan AlphaFold atau memprediksi koordinat atom.
Semua skor merupakan data sintetis, bukan hasil eksperimen.
"""

from statistics import mean


# Sekuens pendek ini hanya ilustrasi, bukan domain yang telah divalidasi.
BAGIAN_CONTOH = (
    ("Bagian A", "MALWKEALKE", 94.0),
    ("Penghubung", "GSGSGS", 48.0),
    ("Bagian B", "VAVIKELAKE", 92.0),
)
ASAM_AMINO_VALID = frozenset("ACDEFGHIKLMNPQRSTVWY")


def buat_data_contoh():
    """Bangun sekuens dan skor bersamaan agar panjangnya selalu cocok."""
    sekuens = ""
    plddt = []
    label_bagian = []
    rentang = []

    for nama, fragmen, skor_dasar in BAGIAN_CONTOH:
        awal = len(sekuens)
        sekuens += fragmen

        # Variasi deterministik; tidak memakai bilangan acak.
        for indeks in range(len(fragmen)):
            variasi = ((indeks % 5) - 2) * 1.5
            plddt.append(skor_dasar + variasi)
            label_bagian.append(nama)

        # Indeks internal mengikuti Python: awal inklusif, akhir eksklusif.
        rentang.append((nama, awal, len(sekuens)))

    return sekuens, plddt, label_bagian, rentang


def buat_pae_sintetis(label_bagian):
    """Buat matriks PAE ilustratif dengan satuan angstrom (Å).

    Nilai kecil di dalam bagian A/B, besar antara A dan B.
    Matriks contoh dibuat simetris untuk kesederhanaan.
    PAE nyata dapat asimetris karena memiliki arah penyelarasan.
    """
    matriks = []
    for i, bagian_i in enumerate(label_bagian):
        baris = []
        for j, bagian_j in enumerate(label_bagian):
            if i == j:
                nilai = 0.0
            elif "Penghubung" in (bagian_i, bagian_j):
                nilai = 18.0
            elif bagian_i == bagian_j:
                nilai = 2.0 + 0.15 * abs(i - j)
            else:
                nilai = 16.0 + 0.1 * abs(i - j)
            baris.append(nilai)
        matriks.append(baris)
    return matriks


def validasi_data(sekuens, plddt, pae):
    """Periksa konsistensi sebelum menghitung ringkasan."""
    if not sekuens or set(sekuens) - ASAM_AMINO_VALID:
        raise ValueError("Sekuens harus berisi kode asam amino standar.")

    jumlah = len(sekuens)
    if len(plddt) != jumlah:
        raise ValueError("Jumlah skor harus sama dengan jumlah residu.")
    if any(not 0.0 <= skor <= 100.0 for skor in plddt):
        raise ValueError("Skor pLDDT harus berada pada rentang 0–100.")
    if len(pae) != jumlah or any(len(baris) != jumlah for baris in pae):
        raise ValueError("Matriks PAE harus berukuran N x N.")
    if any(not 0.0 <= nilai < float("inf") for baris in pae for nilai in baris):
        raise ValueError("Nilai PAE harus berhingga dan tidak negatif.")


def kategori_plddt(skor):
    """Kategori umum untuk membantu pembacaan, bukan ambang universal."""
    if skor >= 90.0:
        return "sangat tinggi"
    if skor >= 70.0:
        return "cukup tinggi"
    if skor >= 50.0:
        return "rendah"
    return "sangat rendah"


def rerata_pae(pae, indeks_a, indeks_b):
    """Rata-ratakan pasangan terarah, tanpa diagonal i == j."""
    nilai = [
        pae[i][j]
        for i in indeks_a
        for j in indeks_b
        if i != j
    ]
    if not nilai:
        raise ValueError("Tidak tersedia pasangan residu non-diagonal.")
    return mean(nilai)


def cetak_ringkasan(sekuens, plddt, pae, rentang):
    print("=== PREDIKSI STRUKTUR PROTEIN & ALPHAFOLD ===")
    print("DEMO SINTETIS: bukan keluaran AlphaFold atau bukti eksperimen.")
    print("Tidak ada pelatihan model, akses jaringan, atau prediksi atom.\n")

    print(f"Sekuens ({len(sekuens)} residu): {sekuens}")
    print(f"Jumlah skor pLDDT: {len(plddt)}")
    print(f"Ukuran matriks PAE: {len(pae)} x {len(pae)}")
    print("Validasi konsistensi data: LULUS\n")

    print("--- Kepercayaan lokal: pLDDT, skala 0–100 ---")
    print(f"Rerata seluruh rantai: {mean(plddt):.1f}")
    print("Rerata global dapat menyembunyikan wilayah berkepercayaan rendah.")
    for nama, awal, akhir in rentang:
        skor = mean(plddt[awal:akhir])
        print(
            f"{nama:12s} | residu {awal + 1:2d}–{akhir:2d}"
            f" | rerata {skor:5.1f} | {kategori_plddt(skor)}"
        )

    print("\nResidu penghubung secara individual:")
    for nama, awal, akhir in rentang:
        if nama == "Penghubung":
            for i in range(awal, akhir):
                print(
                    f"  {i + 1:2d} {sekuens[i]}: "
                    f"pLDDT={plddt[i]:4.1f} ({kategori_plddt(plddt[i])})"
                )

    indeks_a = range(rentang[0][1], rentang[0][2])
    indeks_b = range(rentang[2][1], rentang[2][2])

    print("\n--- Kepercayaan posisi relatif: PAE, satuan Å ---")
    print(f"Rerata PAE di dalam A: {rerata_pae(pae, indeks_a, indeks_a):.2f} Å")
    print(f"Rerata PAE di dalam B: {rerata_pae(pae, indeks_b, indeks_b):.2f} Å")
    print(f"Rerata PAE antara A dan B: {rerata_pae(pae, indeks_a, indeks_b):.2f} Å")
    print(
        "Interpretasi contoh: A dan B memiliki kepercayaan lokal tinggi,\n"
        "tetapi posisi/orientasi relatif keduanya lebih tidak pasti.\n"
        "PAE bukan jarak antarresidu atau ukuran kekuatan interaksi.\n"
        "PAE(i, j) memperkirakan kesalahan posisi residu i ketika struktur\n"
        "diselaraskan pada residu j; PAE nyata tidak harus simetris."
    )


def cetak_konteks_biologis():
    print("\n--- Dari sekuens ke struktur dan fungsi ---")
    print(
        "Primer: urutan residu; sekunder: heliks/lembar; tersier: bentuk\n"
        "satu rantai; kuartener: organisasi beberapa subunit.\n"
        "Bentuk membantu menjelaskan pengikatan dan katalisis, tetapi protein\n"
        "bersifat dinamis serta dipengaruhi pH, ligan, membran, dan pasangan."
    )

    print("\n--- Pendekatan prediksi ---")
    print("Homologi    : memakai templat homolog dan penyelarasan sekuens.")
    print("Threading   : menilai kecocokan sekuens dengan lipatan yang dikenal.")
    print("Berbasis fisika: mencari konformasi memakai fungsi energi.")
    print("Deep learning : belajar hubungan sekuens, evolusi, dan geometri.")
    print("Tanpa templat dekat tidak berarti tanpa pengetahuan hasil pelatihan.")

    print("\n--- AlphaFold 2 dibanding AlphaFold 3 ---")
    print(
        "AF2: terutama struktur protein; mengolah sekuens, informasi evolusi\n"
        "dari MSA, dan templat bila tersedia. Representasi residu/pasangan\n"
        "diperbarui dan prediksi disempurnakan melalui recycling.\n"
        "AF3: cakupan meluas ke kompleks protein, asam nukleat, ligan,\n"
        "ion, dan modifikasi tertentu; menggunakan pendekatan difusi\n"
        "untuk menghasilkan koordinat. Bukan simulasi dinamika sel."
    )

    print("\n--- Batas interpretasi ---")
    print(
        "* pLDDT bukan persentase peluang bahwa model benar.\n"
        "* pLDDT rendah dapat mencerminkan fleksibilitas, ketakteraturan,\n"
        "  kurangnya konteks biologis, atau keterbatasan pemodelan.\n"
        "* pLDDT tinggi tidak membuktikan fungsi, interaksi, atau keadaan aktif.\n"
        "* Struktur prediksi berbeda asalnya dari struktur eksperimental.\n"
        "  Struktur eksperimental pun memiliki ketidakpastian.\n"
        "* PDB terutama mengarsipkan struktur berbasis eksperimen;\n"
        "  AlphaFold DB menyediakan model prediksi."
    )

    print("\n--- Alur analisis yang dapat direproduksi ---")
    print(
        "1. Catat sekuens, identitas protein, dan konteks biologis.\n"
        "2. Catat sumber model, versi, parameter, tanggal, dan seed bila ada.\n"
        "3. Periksa kelengkapan residu, pLDDT per wilayah, serta peta PAE.\n"
        "4. Tinjau geometri, antarmuka, ligan, dan alternatif konformasi.\n"
        "5. Bandingkan dengan data eksperimen dan rancang validasi lanjutan.\n"
        "Pelaporan tepat: 'model memprediksi', bukan 'terbukti berinteraksi'."
    )


def main():
    sekuens, plddt, label_bagian, rentang = buat_data_contoh()
    pae = buat_pae_sintetis(label_bagian)
    validasi_data(sekuens, plddt, pae)
    cetak_ringkasan(sekuens, plddt, pae, rentang)
    cetak_konteks_biologis()


if __name__ == "__main__":
    main()
