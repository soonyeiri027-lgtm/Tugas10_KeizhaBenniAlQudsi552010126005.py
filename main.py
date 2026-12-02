"""
main.py
Program utama: Sistem Nilai Modular.
Menyimpan data mahasiswa (nama + 3 nilai), menghitung rata-rata,
menentukan status lulus, serta menampilkan nilai tertinggi dan terendah.
Fungsi-fungsi pendukung diimpor dari utils.py.
"""

from utils import rata2, status_lulus, nilai_tertinggi, nilai_terendah, input_angka


def input_data_mahasiswa(jumlah):
    """Meminta input nama dan 3 nilai untuk sejumlah mahasiswa.

    Parameter:
        jumlah (int): banyaknya mahasiswa yang akan diinput.
    Return:
        list: list dictionary, setiap dictionary berisi nama, tugas, uts,
              uas, rata (rata-rata), dan status kelulusan.
    """
    daftar = []
    for i in range(jumlah):
        print(f"\nMahasiswa ke-{i + 1}")
        nama = input("Nama  : ")
        tugas = input_angka("Tugas : ")
        uts = input_angka("UTS   : ")
        uas = input_angka("UAS   : ")

        # Hitung rata-rata dan status memakai fungsi dari utils.py
        rata = rata2([tugas, uts, uas])
        status = status_lulus(rata)

        daftar.append({
            "nama": nama,
            "tugas": tugas,
            "uts": uts,
            "uas": uas,
            "rata": rata,
            "status": status,
        })
    return daftar


def tampilkan_rekap(daftar):
    """Menampilkan tabel rekap nilai seluruh mahasiswa.

    Parameter:
        daftar (list): hasil dari input_data_mahasiswa().
    Return:
        None (hanya mencetak ke layar).
    """
    print("\n=== REKAP NILAI MAHASISWA ===")
    print(f"{'Nama':<12}{'Tugas':>6}{'UTS':>6}{'UAS':>6}{'Rata2':>9}  Status")
    for m in daftar:
        print(f"{m['nama']:<12}{m['tugas']:>6}{m['uts']:>6}{m['uas']:>6}"
              f"{m['rata']:>9.2f}  {m['status']}")


def tampilkan_tertinggi_terendah(daftar):
    """Menampilkan mahasiswa dengan rata-rata tertinggi dan terendah.

    Parameter:
        daftar (list): hasil dari input_data_mahasiswa().
    Return:
        None (hanya mencetak ke layar).
    """
    # Ubah data menjadi list tuple (nama, rata) sesuai format fungsi di utils.py
    pasangan = [(m["nama"], m["rata"]) for m in daftar]
    nama_max, nilai_max = nilai_tertinggi(pasangan)
    nama_min, nilai_min = nilai_terendah(pasangan)

    print(f"\nNilai tertinggi : {nama_max} ({nilai_max:.2f})")
    print(f"Nilai terendah  : {nama_min} ({nilai_min:.2f})")


def main():
    """Fungsi utama yang mengatur alur program."""
    jumlah = input_angka("Masukkan jumlah mahasiswa: ", minimal=1, maksimal=100)
    daftar = input_data_mahasiswa(jumlah)
    tampilkan_rekap(daftar)
    tampilkan_tertinggi_terendah(daftar)


# Program hanya berjalan jika file ini dieksekusi langsung (bukan di-import)
if __name__ == "__main__":
    main()
