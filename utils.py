"""
utils.py
Modul fungsi pendukung untuk program Sistem Nilai Modular.
Semua fungsi di sini dipanggil oleh main.py melalui import.
"""


def rata2(nilai):
    """Menghitung rata-rata dari sebuah list nilai.

    Parameter:
        nilai (list): daftar angka, misalnya [80, 75, 90].
    Return:
        float/int: rata-rata nilai, atau 0 jika list kosong.
    """
    # Jika list kosong, kembalikan 0 agar tidak terjadi pembagian dengan nol
    if not nilai:
        return 0
    return sum(nilai) / len(nilai)


def status_lulus(rata, batas=60):
    """Menentukan status kelulusan berdasarkan nilai rata-rata.

    Parameter:
        rata (float): nilai rata-rata mahasiswa.
        batas (int): batas minimal lulus (default 60).
    Return:
        str: "Lulus" jika rata >= batas, selain itu "Tidak Lulus".
    """
    # Ekspresi kondisional: pilih "Lulus" atau "Tidak Lulus" sesuai batas
    return "Lulus" if rata >= batas else "Tidak Lulus"


def nilai_tertinggi(data):
    """Mencari mahasiswa dengan nilai rata-rata tertinggi.

    Parameter:
        data (list): list tuple (nama, rata_rata), contoh [("Andi", 81.67)].
    Return:
        tuple: pasangan (nama, rata_rata) dengan rata-rata paling besar.
    """
    # key=lambda x: x[1] membuat max() membandingkan elemen ke-2 (rata-rata)
    return max(data, key=lambda x: x[1])


def nilai_terendah(data):
    """Mencari mahasiswa dengan nilai rata-rata terendah.

    Parameter:
        data (list): list tuple (nama, rata_rata), contoh [("Andi", 81.67)].
    Return:
        tuple: pasangan (nama, rata_rata) dengan rata-rata paling kecil.
    """
    # key=lambda x: x[1] membuat min() membandingkan elemen ke-2 (rata-rata)
    return min(data, key=lambda x: x[1])


def input_angka(pesan, minimal=0, maksimal=100):
    """Membaca input angka dari pengguna dan memvalidasinya.

    Parameter:
        pesan (str): teks yang ditampilkan saat meminta input.
        minimal (int): batas bawah nilai yang diterima (default 0).
        maksimal (int): batas atas nilai yang diterima (default 100).
    Return:
        int: angka valid yang berada di antara minimal dan maksimal.
    """
    # Ulangi terus sampai pengguna memasukkan angka yang valid
    while True:
        try:
            angka = int(input(pesan))
        except ValueError:
            print("Input harus berupa angka bulat. Coba lagi.")
            continue
        if minimal <= angka <= maksimal:
            return angka
        print(f"Angka harus antara {minimal} dan {maksimal}. Coba lagi.")
