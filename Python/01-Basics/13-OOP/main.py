"""main.py — Contoh OOP untuk mengelola sekuens biologis."""


def hitung_gc(sekuens: str) -> float:
    """Hitung persen GC pada DNA valid; sekuens kosong ditolak."""
    if not isinstance(sekuens, str):
        raise TypeError("Sek uens DNA harus berupa string.".replace("Sek uens", "Sekuens"))
    sekuens = sekuens.strip().upper()
    if not sekuens or set(sekuens) - set("ACGT"):
        raise ValueError("DNA harus tidak kosong dan hanya mengandung A, C, G, T.")
    return 100 * (sekuens.count("G") + sekuens.count("C")) / len(sekuens)


class Sekuens:
    """Class dasar yang menggabungkan identitas, data, dan validasi."""

    # Atribut class: aturan bersama, bukan daftar data milik setiap objek.
    ALFABET = frozenset("ACGT")
    JENIS = "Sekuens"

    def __init__(self, identitas: str, sekuens: str) -> None:
        # self merujuk pada objek yang sedang diinisialisasi.
        if not isinstance(identitas, str):
            raise TypeError("Identitas harus berupa string.")
        if not identitas.strip():
            raise ValueError("Identitas tidak boleh kosong.")
        self._identitas = identitas.strip()
        self.sekuens = sekuens  # Memanggil setter agar validasi selalu diterapkan.

    @property
    def identitas(self) -> str:
        """Identitas tersedia melalui antarmuka baca saja."""
        return self._identitas

    @property
    def sekuens(self) -> str:
        return self._sekuens

    @sekuens.setter
    def sekuens(self, nilai: str) -> None:
        if not isinstance(nilai, str):
            raise TypeError("Sekuens harus berupa string.")
        nilai = nilai.strip().upper()
        if not nilai:
            raise ValueError("Sekuens tidak boleh kosong.")
        karakter_salah = set(nilai) - self.ALFABET
        if karakter_salah:
            raise ValueError(
                f"Karakter tidak valid untuk {self.JENIS}: "
                f"{', '.join(sorted(karakter_salah))}."
            )
        # Simpan hanya setelah seluruh pemeriksaan berhasil.
        self._sekuens = nilai

    def __len__(self) -> int:
        """Mendukung pemanggilan len(objek)."""
        return len(self.sekuens)

    def ringkasan(self) -> str:
        return (
            f"{self.JENIS} {self.identitas}: "
            f"{self.sekuens}, panjang={len(self)}"
        )


class DNA(Sekuens):
    """Pewarisan: DNA menggunakan validasi dan atribut dari Sekuens."""

    JENIS = "DNA"

    def kandungan_gc(self) -> float:
        return hitung_gc(self.sekuens)

    def komplemen_balik(self) -> str:
        pasangan = str.maketrans("ACGT", "TGCA")
        return self.sekuens.translate(pasangan)[::-1]

    def ringkasan(self) -> str:
        # Override: perluas perilaku induk, bukan menyalin implementasinya.
        return f"{super().ringkasan()}, GC={self.kandungan_gc():.1f}%"


class Protein(Sekuens):
    """Protein memiliki alfabet dan perilaku ringkasan yang berbeda."""

    ALFABET = frozenset("ACDEFGHIKLMNPQRSTVWY")
    JENIS = "Protein"

    def ringkasan(self) -> str:
        return f"{super().ringkasan()}, jumlah sistein={self.sekuens.count('C')}"


class Sampel:
    """Komposisi: sebuah Sampel memiliki koleksi objek Sekuens."""

    def __init__(self, kode: str, rekaman: list[Sekuens] | None = None) -> None:
        self.kode = kode
        # Hindari argumen default [] yang akan dipakai bersama antarinstans.
        self._rekaman: list[Sekuens] = []
        for item in rekaman if rekaman is not None else ():
            self.tambah(item)

    def tambah(self, rekaman: Sekuens) -> None:
        if not isinstance(rekaman, Sekuens):
            raise TypeError("Sampel hanya menerima objek Sekuens.")
        self._rekaman.append(rekaman)

    @property
    def rekaman(self) -> tuple[Sekuens, ...]:
        # Tuple mencegah pemanggil mengubah struktur koleksi internal.
        # Objek di dalamnya tetap objek asli, bukan salinan mendalam.
        return tuple(self._rekaman)

    def laporan(self) -> None:
        print(f"Sampel {self.kode}: {len(self._rekaman)} rekaman")
        for item in self._rekaman:
            # Polimorfisme: method sama, implementasi mengikuti tipe objek.
            print(f"  - {item.ringkasan()}")


def main() -> None:
    print("=== 1. Class, objek, atribut, dan method ===")
    dna_a = DNA("dna01", " atgcgc ")
    dna_b = DNA("dna02", "AATT")
    protein = Protein("prot01", "MACKC")
    print("DNA adalah class; dna_a dan dna_b adalah dua instans berbeda.")
    print(dna_a.ringkasan())
    print(dna_b.ringkasan())
    print(f"Komplemen balik {dna_a.identitas}: {dna_a.komplemen_balik()}")

    print("\n=== 2. Enkapsulasi dan validasi ===")
    print("Property memvalidasi perubahan; awalan '_' adalah konvensi internal.")
    try:
        dna_a.sekuens = "ATXG"
    except ValueError as kesalahan:
        print(f"Perubahan ditolak: {kesalahan}")
    print(f"Data lama tetap utuh: {dna_a.sekuens}")

    try:
        DNA("kosong", "")
    except ValueError as kesalahan:
        print(f"Pembuatan objek ditolak: {kesalahan}")

    print("\n=== 3. Pewarisan, polimorfisme, dan komposisi ===")
    sampel_a = Sampel("S01", [dna_a, protein])
    sampel_a.laporan()
    print("DNA dan Protein mewarisi Sekuens, tetapi ringkasannya berbeda.")
    print("Sampel memiliki sekuens; Sampel bukan turunan Sekuens.")

    print("\n=== 4. Referensi dan data yang dapat berubah ===")
    alias = dna_a
    alias.sekuens = "GGCC"
    print(f"alias is dna_a: {alias is dna_a} (bukan salinan objek)")
    print(f"Setelah alias diubah, dna_a.sekuens = {dna_a.sekuens}")
    print(f"Objek lain tidak berubah: dna_b.sekuens = {dna_b.sekuens}")
    print("Sampel juga menyimpan referensi objek yang sama:")
    sampel_a.laporan()

    sampel_b = Sampel("S02")
    sampel_c = Sampel("S03")
    sampel_b.tambah(dna_b)
    print(
        "Koleksi tiap instans terpisah: "
        f"S02={len(sampel_b.rekaman)}, S03={len(sampel_c.rekaman)} rekaman."
    )

    print("\n=== 5. Kapan memakai OOP? ===")
    print(f"Untuk satu perhitungan, fungsi biasa cukup: GC('ATGC')={hitung_gc('ATGC'):.1f}%")
    print("OOP membantu ketika banyak rekaman membutuhkan aturan dan perilaku bersama.")
    print("Fungsi dan class dapat dipakai bersama; tidak semua operasi perlu class.")


if __name__ == "__main__":
    main()
