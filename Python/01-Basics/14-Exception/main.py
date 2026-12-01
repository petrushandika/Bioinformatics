"""Contoh Error Handling & Exception tanpa akses berkas atau jaringan."""


class DataBiologiError(ValueError):
    """Menandai data biologis yang tidak memenuhi aturan analisis."""


def validasi_dna(sekuens: str) -> str:
    """Normalisasi DNA dan tolak data kosong atau karakter selain A, T, G, C."""
    if not isinstance(sekuens, str):
        raise TypeError("Sekuens DNA harus berupa string.")

    dna = sekuens.strip().upper()
    if not dna:
        raise DataBiologiError("Sekuens DNA kosong setelah normalisasi.")

    karakter_invalid = sorted(set(dna) - set("ATGC"))
    if karakter_invalid:
        raise DataBiologiError(
            f"Karakter DNA tidak valid: {', '.join(karakter_invalid)}. "
            "Contoh ini hanya menerima A, T, G, C; basa ambigu N ditolak."
        )
    return dna


def hitung_gc(sekuens: str) -> float:
    """Hitung persentase GC setelah validasi, sehingga penyebut tidak nol."""
    dna = validasi_dna(sekuens)
    return 100 * (dna.count("G") + dna.count("C")) / len(dna)


def baca_cakupan(teks: str) -> int:
    """Ubah teks menjadi cakupan positif dan pertahankan penyebab kegagalan."""
    try:
        cakupan = int(teks)
    except ValueError as err:
        # Chaining mempertahankan exception asli untuk keperluan diagnosis.
        raise DataBiologiError(
            f"Cakupan {teks!r} bukan bilangan bulat."
        ) from err

    if cakupan <= 0:
        raise DataBiologiError(
            f"Cakupan harus positif, tetapi diperoleh {cakupan}."
        )
    return cakupan


def demo_jenis_kesalahan() -> None:
    print("=== 1. Tiga jenis kesalahan ===")

    # Kode salah hanya ditampilkan sebagai teks, bukan dieksekusi/dikompilasi.
    kode_salah = "if True print('DNA')"
    print(f"Kesalahan sintaks (contoh teks saja): {kode_salah}")
    print("Penyebab: tanda ':' hilang setelah kondisi if.")
    print("SyntaxError pada kode utama mencegah program mulai berjalan.")

    try:
        int("ATGC")
    except ValueError as err:
        print(f"Exception saat eksekusi: {type(err).__name__}: {err}")

    dna = "GGAT"
    hasil_salah = 100 * dna.count("G") / dna.count("A")
    hasil_benar = hitung_gc(dna)
    print(f"Kesalahan logika untuk DNA {dna}:")
    print(f"  Rumus salah, G/A × 100: {hasil_salah:.1f}%")
    print(f"  Rumus benar, (G+C)/panjang × 100: {hasil_benar:.1f}%")
    print("Tidak ada exception pada rumus salah; hasil tetap perlu diperiksa.")


def demo_analisis_batch() -> None:
    print("\n=== 2. Validasi, raise, try/except/else/finally ===")
    sampel = [
        ("DNA-01", "atgcgc"),
        ("DNA-02", "ATNG"),
        ("DNA-03", "   "),
        ("DNA-04", None),
        ("DNA-05", "AATT"),
    ]
    hasil = []
    kegagalan = []

    for identitas, sekuens in sampel:
        print(f"\nMemproses {identitas}; data asli={sekuens!r}")
        try:
            # Batasi try pada operasi yang memang ingin ditangani.
            gc = hitung_gc(sekuens)
        except DataBiologiError as err:
            kegagalan.append((identitas, type(err).__name__, str(err)))
            print(f"  Ditolak oleh validasi: {err}")
        except TypeError as err:
            kegagalan.append((identitas, type(err).__name__, str(err)))
            print(f"  Tipe data salah: {err}")
        else:
            # else hanya berjalan jika try selesai tanpa exception.
            hasil.append((identitas, gc))
            print(f"  Berhasil: GC = {gc:.2f}%")
        finally:
            # finally berjalan pada percobaan berhasil maupun gagal.
            print(f"  Akhir percobaan {identitas}; tidak ada sumber daya terbuka.")

    print("\nRingkasan analisis:")
    print(f"  Total={len(sampel)}, berhasil={len(hasil)}, gagal={len(kegagalan)}")
    print("  Data gagal tidak diganti dengan GC=0, karena itu menyesatkan.")
    for identitas, jenis, pesan in kegagalan:
        print(f"  Jejak kegagalan: sampel={identitas}; jenis={jenis}; pesan={pesan}")


def demo_penyebab_exception() -> None:
    print("\n=== 3. Exception khusus dan penyebab asli ===")
    for teks in ("12", "banyak", "0"):
        try:
            cakupan = baca_cakupan(teks)
        except DataBiologiError as err:
            print(f"Cakupan {teks!r} gagal: {type(err).__name__}: {err}")
            if err.__cause__ is not None:
                penyebab = err.__cause__
                print(f"  Penyebab asli: {type(penyebab).__name__}: {penyebab}")
        else:
            print(f"Cakupan {teks!r} valid: {cakupan}×")


def demo_kegagalan_akses_simulasi() -> None:
    print("\n=== 4. Simulasi kegagalan pembacaan berkas ===")
    print("Tidak ada berkas yang dibuka; exception dibangkitkan secara manual.")

    for jenis_error in (FileNotFoundError, PermissionError):
        try:
            # Simulasi saja: tidak memakai open(), path, atau akses sistem.
            raise jenis_error("Sumber data contoh tidak dapat diakses (simulasi).")
        except FileNotFoundError as err:
            print(f"  {type(err).__name__}: {err}")
            print("  Tindakan: periksa lokasi sumber; jangan anggap data kosong.")
        except PermissionError as err:
            print(f"  {type(err).__name__}: {err}")
            print("  Tindakan: periksa izin akses; jangan sembunyikan kegagalan.")

    print("FileNotFoundError dan PermissionError adalah turunan OSError.")


def main() -> None:
    print("BELAJAR ERROR HANDLING & EXCEPTION — PYTHON")
    demo_jenis_kesalahan()
    demo_analisis_batch()
    demo_penyebab_exception()
    demo_kegagalan_akses_simulasi()

    print("\n=== 5. Prinsip diagnosis ===")
    print("Tangani jenis exception yang dipahami; hindari except: pass.")
    print("Exception turunan harus ditangani sebelum kelas induknya.")
    print("Exception bukan induk KeyboardInterrupt maupun SystemExit.")
    print("Exception yang tidak ditangani menampilkan traceback.")
    print("Baca jenis/pesan di bawah, lalu telusuri rantai pemanggilan di atas.")
    print("Catat identitas sampel, data asli, jenis error, dan penyebabnya.")
    print("Analisis selesai; semua kegagalan contoh telah dilaporkan.")


if __name__ == "__main__":
    main()
