"""Contoh List Comprehension & Lambda untuk bioinformatika sederhana."""


def tampilkan_judul(judul: str) -> None:
    """Pisahkan setiap bagian agar keluaran mudah dibaca."""
    print(f"\n=== {judul} ===")


def persen_gc(sekuens: str) -> float:
    """Hitung persentase GC untuk DNA tidak kosong yang hanya berisi A/C/G/T."""
    # Gunakan def karena perhitungan ini memerlukan validasi dan beberapa langkah.
    dna = sekuens.upper()
    if not dna:
        raise ValueError("Sekuens DNA tidak boleh kosong.")
    if any(basa not in "ACGT" for basa in dna):
        raise ValueError("Sekuens DNA hanya boleh mengandung A, C, G, dan T.")

    jumlah_gc = dna.count("G") + dna.count("C")
    return 100 * jumlah_gc / len(dna)


def contoh_transformasi() -> list[str]:
    """Bentuk list baru, bersihkan data, lalu saring berdasarkan panjang."""
    tampilkan_judul("1. Membentuk, mentransformasi, dan menyaring list")
    data = [" atgc ", "", " aaa ", " GCGCTA ", "   ", "ttaa"]
    print(f"Data mentah: {data!r}")

    # if di belakang menyaring; ekspresi di depan mentransformasi.
    bersih = [
        sekuens.strip().upper()
        for sekuens in data
        if sekuens.strip()
    ]
    print(f"DNA kapital tanpa entri kosong: {bersih}")

    # Bandingkan loop biasa dengan list comprehension yang setara.
    panjang_loop = []
    for sekuens in bersih:
        panjang_loop.append(len(sekuens))

    panjang_ringkas = [len(sekuens) for sekuens in bersih]
    print(f"Panjang DNA memakai loop:         {panjang_loop}")
    print(f"Panjang DNA memakai comprehension: {panjang_ringkas}")
    print(f"Hasil keduanya sama: {panjang_loop == panjang_ringkas}")

    minimal_empat = [sekuens for sekuens in bersih if len(sekuens) >= 4]
    print(f"DNA dengan panjang >= 4 basa: {minimal_empat}")
    print(f"List asal tetap tidak berubah: {data!r}")
    return bersih


def contoh_kondisional() -> None:
    """Bedakan seleksi elemen dari pemilihan nilai untuk setiap elemen."""
    tampilkan_judul("2. Penyaringan vs ekspresi kondisional")
    ekspresi = [2, 5, 8]

    disaring = [nilai for nilai in ekspresi if nilai >= 5]
    label = ["tinggi" if nilai >= 5 else "rendah" for nilai in ekspresi]

    print(f"Nilai ekspresi gen (unit contoh): {ekspresi}")
    print(f"Filter >= 5: {disaring} -> hanya elemen yang lolos")
    print(f"Label tiap nilai: {label} -> semua elemen mendapat label")
    print(f"Jumlah elemen: asal={len(ekspresi)}, "
          f"filter={len(disaring)}, label={len(label)}")


def contoh_lambda() -> None:
    """Gunakan lambda satu ekspresi sebagai argumen fungsi lain."""
    tampilkan_judul("3. Lambda sebagai argumen sorted, map, dan filter")
    gen = [
        ("BRCA1", 8.0),
        ("TP53", 2.0),
        ("ACTB", 8.0),
        ("GAPDH", 5.0),
    ]
    print(f"Data (nama gen, ekspresi): {gen}")

    # Kunci berupa tuple: ekspresi menurun, lalu nama menaik saat seri.
    terurut = sorted(gen, key=lambda item: (-item[1], item[0]))
    print(f"Urutan ekspresi tertinggi; nilai seri menurut nama: {terurut}")
    print(f"Data asal tidak berubah oleh sorted: {gen}")

    # map dan filter menghasilkan iterator; list() mewujudkan hasilnya.
    dua_kali = list(map(lambda item: (item[0], item[1] * 2), gen))
    gen_tinggi = list(filter(lambda item: item[1] >= 5, gen))
    print(f"map + lambda, ekspresi dikali 2 (simulasi): {dua_kali}")
    print(f"filter + lambda, ekspresi >= 5: {gen_tinggi}")

    # Untuk transformasi/filter sederhana, comprehension sering lebih jelas.
    versi_comprehension = [item for item in gen if item[1] >= 5]
    print(f"Filter setara dengan comprehension: {versi_comprehension}")
    print("Lambda tidak memiliki nama fungsi dan hanya berisi satu ekspresi.")


def contoh_gc(sekuens: list[str]) -> None:
    """Gabungkan comprehension, fungsi def, lambda, dan loop keluaran."""
    tampilkan_judul("4. Penerapan: ringkasan kandungan GC")

    ringkasan = [
        (dna, len(dna), persen_gc(dna))
        for dna in sekuens
    ]
    terurut = sorted(ringkasan, key=lambda baris: baris[2], reverse=True)

    print("DNA diurutkan menurut persentase GC tertinggi:")
    # Loop biasa cocok untuk efek samping seperti mencetak setiap baris.
    for dna, panjang, gc in terurut:
        kategori = "GC tinggi" if gc >= 50 else "GC rendah"
        print(f"  {dna:<6} | panjang={panjang} basa | "
              f"GC={gc:6.2f}% | {kategori}")

    kaya_gc = [dna for dna in sekuens if persen_gc(dna) >= 50]
    print(f"DNA dengan GC >= 50%: {kaya_gc}")


def main() -> None:
    """Jalankan seluruh contoh menggunakan data yang tertulis di kode."""
    print("LIST COMPREHENSION & LAMBDA — Python")
    sekuens = contoh_transformasi()
    contoh_kondisional()
    contoh_lambda()
    contoh_gc(sekuens)

    tampilkan_judul("5. Panduan memilih bentuk kode")
    print("- Comprehension: membentuk list melalui transformasi/filter sederhana.")
    print("- Lambda: fungsi satu ekspresi singkat, misalnya kunci pengurutan.")
    print("- def: logika bernama yang digunakan ulang atau memerlukan validasi.")
    print("- Loop biasa: banyak langkah, percabangan rumit, atau pencetakan.")
    print("- Utamakan keterbacaan; jangan membuat comprehension terlalu kompleks.")


if __name__ == "__main__":
    main()
