"""Loop (For & While) dalam Python: contoh sederhana untuk bioinformatika."""


def judul(teks: str) -> None:
    """Mencetak pembatas agar hasil setiap contoh mudah dibaca."""
    print(f"\n=== {teks} ===")


def contoh_for() -> None:
    """Menelusuri string, list, dan dictionary menggunakan for."""
    judul("1. Loop for: menelusuri elemen")
    print("Gunakan for untuk mengambil elemen dari suatu iterable.")
    print("Indentasi empat spasi menentukan instruksi yang diulang.")

    dna = "ATGC"
    print(f"\nBasa pada DNA {dna}:")
    for basa in dna:
        print(f"  Basa: {basa}")
    print("Loop string selesai; baris ini berada di luar blok for.")

    spesies = ["Homo sapiens", "Mus musculus", "Danio rerio"]
    print("\nMenelusuri list spesies:")
    for nama in spesies:
        print(f"  {nama}")

    panjang_gen = {"gen_A": 1200, "gen_B": 850, "gen_C": 1500}
    print("\nDictionary: iterasi langsung menghasilkan key.")
    for nama in panjang_gen:
        print(f"  Key: {nama}")

    print("Gunakan .items() untuk mendapatkan key dan value:")
    for nama, panjang in panjang_gen.items():
        print(f"  {nama}: {panjang} pasangan basa")


def contoh_range_enumerate() -> None:
    """Menunjukkan batas range serta perbedaan indeks dan posisi."""
    judul("2. range() dan enumerate()")
    print("Batas stop pada range tidak disertakan; step tidak boleh nol.")

    print("range(4):")
    for angka in range(4):
        print(f"  {angka}")

    print("range(2, 8, 2):")
    for angka in range(2, 8, 2):
        print(f"  {angka}")

    print("Hitung mundur dengan range(3, 0, -1):")
    for angka in range(3, 0, -1):
        print(f"  {angka}")

    dna = "ATGC"
    print(f"\nIndeks Python dan posisi biologis untuk {dna}:")
    for indeks, basa in enumerate(dna):
        print(f"  Indeks {indeks}, posisi {indeks + 1}: {basa}")

    print("Penomoran biologis langsung dengan enumerate(start=1):")
    for posisi, basa in enumerate(dna, start=1):
        print(f"  Posisi {posisi}: {basa}")


def hitung_komposisi(dna: str) -> dict[str, int]:
    """Menghitung basa A/T/G/C; karakter lain dilewati dengan continue."""
    komposisi = {"A": 0, "T": 0, "G": 0, "C": 0}

    for posisi, basa in enumerate(dna.upper(), start=1):
        if basa not in komposisi:
            print(f"  continue: lewati {basa!r} pada posisi {posisi}.")
            continue
        komposisi[basa] += 1

    return komposisi


def contoh_komposisi() -> None:
    """Mengolah DNA dan menampilkan persentase GC secara aman."""
    judul("3. continue dan komposisi basa")
    dna = "atgcNATG-C"
    print(f"DNA mentah: {dna}")
    print("Huruf dinormalisasi menjadi kapital; hanya A/T/G/C dihitung.")

    komposisi = hitung_komposisi(dna)
    total_valid = 0
    for basa, jumlah in komposisi.items():
        print(f"  {basa}: {jumlah}")
        total_valid += jumlah

    print(f"Jumlah basa valid: {total_valid}")
    if total_valid > 0:
        gc = (komposisi["G"] + komposisi["C"]) / total_valid * 100
        print(f"Kandungan GC dari basa valid: {gc:.2f}%")
    else:
        print("Kandungan GC tidak dihitung karena tidak ada basa valid.")


def cari_motif(dna: str, motif: str) -> list[int]:
    """Mencari semua motif, termasuk yang tumpang tindih; posisi berbasis 1."""
    if not motif:
        raise ValueError("Motif tidak boleh kosong.")

    dna = dna.upper()
    motif = motif.upper()
    posisi_ditemukan = []
    indeks = 0
    batas_terakhir = len(dna) - len(motif)

    # <= memastikan jendela terakhir ikut diperiksa.
    # Jika motif lebih panjang daripada DNA, loop tidak dijalankan.
    while indeks <= batas_terakhir:
        if dna[indeks:indeks + len(motif)] == motif:
            posisi_ditemukan.append(indeks + 1)

        # Selalu maju satu basa: loop berakhir dan motif bertumpuk terdeteksi.
        indeks += 1

    return posisi_ditemukan


def contoh_while_dan_break() -> None:
    """Membandingkan pencarian semua motif dengan penghentian dini."""
    judul("4. while: mengulang selama kondisi benar")
    print("while memeriksa kondisi sebelum setiap iterasi.")
    print("Variabel pengendali harus diperbarui agar loop dapat berhenti.")

    dna = "ATATAT"
    motif = "ATA"
    print(f"\nDNA: {dna}; motif: {motif}")
    print(f"Semua posisi awal motif (berbasis 1): {cari_motif(dna, motif)}")
    print("Posisi 1 dan 3 menunjukkan bahwa kemunculan dapat bertumpuk.")
    print(f"Motif lebih panjang daripada DNA: {cari_motif('AT', 'ATG')}")

    judul("5. break dan else pada loop")
    print("break menghentikan loop terdekat segera setelah kecocokan pertama.")

    for target in ("ATA", "GGG"):
        print(f"\nMencari kemunculan pertama {target!r} dalam {dna}:")
        for indeks in range(len(dna) - len(target) + 1):
            if dna[indeks:indeks + len(target)] == target:
                print(f"  Ditemukan pada posisi {indeks + 1}; jalankan break.")
                break
        else:
            # else milik for, bukan milik if.
            print("  Tidak ditemukan: loop selesai tanpa break.")


def contoh_baris_teks() -> None:
    """Mengolah baris teks tertanam tanpa membaca atau membuat berkas."""
    judul("6. Iterasi baris teks tanpa akses berkas")
    print("Contoh ini memakai string tertanam, bukan berkas.")
    print("Pola iterasi baris juga berguna untuk data teks dari berkas.")

    teks = ">sekuens_contoh\nATGC\n\nATGA"
    potongan = []

    for nomor_baris, baris in enumerate(teks.splitlines(), start=1):
        baris = baris.strip()
        if not baris or baris.startswith(">"):
            print(f"  Baris {nomor_baris}: lewati header/baris kosong.")
            continue
        print(f"  Baris {nomor_baris}: tambahkan {baris}.")
        potongan.append(baris)

    print(f"DNA gabungan: {''.join(potongan)}")


def main() -> None:
    """Menjalankan seluruh demonstrasi dengan data kecil yang tetap."""
    print("LOOP (FOR & WHILE) DALAM PYTHON")
    contoh_for()
    contoh_range_enumerate()
    contoh_komposisi()
    contoh_while_dan_break()
    contoh_baris_teks()

    judul("7. Ringkasan dan kesalahan umum")
    print("- for: menelusuri iterable, bukan hanya mengulang sejumlah angka.")
    print("- while: mengulang selama kondisi bernilai True.")
    print("- continue: lewati sisa iterasi; break: hentikan loop terdekat.")
    print("- Indeks terakhir adalah len(data) - 1, bukan len(data).")
    print("- Untuk akses elemen, enumerate() sering lebih aman daripada indeks.")
    print("- Perbarui pengendali while di setiap jalur, termasuk sebelum continue.")
    print("- Dictionary mempertahankan urutan penyisipan; set tidak menjaminnya.")
    print("Selesai: seluruh contoh memakai data tertanam dan loop terbatas.")


if __name__ == "__main__":
    main()
