import os
import sys

def tampilkan_ui():
    print("================================================")
    print("Selamat Datang di Aplikasi Sederhana")
    print("(Dari 30 soal ulangan)")
    print("Panduan ketik -> ?")
    print("================================================")


# ?. Bantuan
def bantuan():
    print("Ketik (!) angka dari pilihan yang tertera untuk menggunakan fitur (1/2/3-30).")


# /. Keluar
def keluar():
    print("Terimakasih sudah mencoba Aplikasi Sederhana ini!")
    sys.exit()


def daftar_fitur():
    print("================================================")
    print("Daftar Fitur")
    print("+--------------------------------+")
    print("|    1. Luas persegi panjang.    |")
    print("|    2. Angka genap-ganjil.      |")
    print("|    3. Hitung total belanja.    |")
    print("|    4. Tentukan lulus           |")
    print("|    5. Login username-password  |")
    print("|    6. Angka sampai 10.         |")
    print("|    7. Angka sampai 1.          |")
    print("|    8. Bilangan genap.          |")
    print("|    9. Hitung penjumlahan.      |")
    print("|    10. Luas lingkaran.         |")
    print("|    11. Kalkulator sederhana.   |")
    print("|    12. Umur voting.            |")
    print("|    13. Hitung mean.            |")
    print("|    14. Cek password.           |")
    print("|    15. Hitung diskon.          |")
    print("|    16. Cetak nama.             |")
    print("|    17. Tabel perkalian.        |")
    print("|    18. Hitung jumlah angka     |")
    print("|    19. Bilangan terbesar.      |")
    print("|    20. Tampilkan menu.         |")
    print("|    21. Cek tahun kabisat.      |")
    print("|    22. Konversi jam-menit.     |")
    print("|    23. Hitun BMI.              |")
    print("|    24. Luas keliling persegi.  |")
    print("|    25. Cek angka.              |")
    print("|    26. Simulasi ATM.           |")
    print("|    27. Hitung faktorial.       |")
    print("|    28. Hitung jumlah huruf.    |")
    print("|    29. Kata palindrome.        |")
    print("|    30. Tebak angka.            |")
    print("+--------------------------------+")
    print("================================================")


# 1. Buat progam menghitung luas persegi panjang dari input panjang dan lebar.
# Rumus: Luas = panjang * lebar

def luas_persegi_panjang():

    panjang = int(input("Masukkan panjang persegi panjang: "))
    lebar = int(input("Masukkan lebar persegi panjang: "))

    luas = panjang * lebar

    print(f"Luas persegi panjang: {luas}")

# output: 
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question_1.py
# Masukkan panjang persegi panjang: 5
# Masukkan lebar persegi panjang: 10
# Luas persegi panjang: 50


# 2. Buat program mengecek apakah angka yang diinput bilangan genap atau ganjil.

def angka_genap_ganjil():

    angka = int(input("Masukkan angka: "))

    if angka % 2 == 0:
        print("Bilangan genap!")
    else:
        print("Bilangan ganjil!")

# output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question_2.py
# Masukkan angka: 1
# Bilangan ganjil!
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question_2.py
# Masukkan angka: 2
# Bilangan genap!
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> 


# 3. Buat program menghitung total belanja dari harga barang * jumlah barang.

def hitung_total_belanja():

    harga_barang = int(input("Masukkan harga barang: "))
    jumlah_barang = int(input("Masukkan jumlah barang: "))

    total_belanja = harga_barang * jumlah_barang

    print(f"Total belanja: {total_belanja}")

# output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan harga barang: 10000
# Masukkan jumlah barang: 67
# Total belanja: 670000
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> 


# 4. Buat program menentukan lulus atau tidak berdasarkan nilai siswa.

def tentukan_lulus():

    nilai = int(input("Masukkan nilai siswa: "))

    if nilai >= 76:
        print("Status: lulus!")
    else:
        print("Status: tidak lulus!")

# output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan nilai siswa: 67
# Status: tidak lulus!
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan nilai siswa: 80
# Status: lulus!
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> 

# 5. Buat program login sederhana dengan username dan password.

def login_username_password():

    username = "Fatih"
    password = "123"

    username_input = input("Masukkan username: ")
    password_input = input("Masukkan password: ")

    if username_input == username and password_input == password:
        print("Login berhasil!")
    else:
        print("Login tidak berhasil!")

# output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan username: Admin
# Masukkan password: 6767
# Login tidak berhasil!
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan username: Fatih
# Masukkan password: 123
# Login berhasil!
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> 


# 6. Buat program menampilkan angka 1-10 menggunakan for.

def angka_sampai_10():

    for i in range (1, 11):
        print(i)

# output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> 


# 7. Buatkan program menampilkan angka 10-1 menggunakan while.

def angka_sampai_1():

    i = 10

    while i >= 1:
        print(i)
        i -= 1

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> 


# 8. Buat program mencetak semua bilangan genap dari 1-20.

def bilangan_genap():

    for i in range (1, 21):
        if i % 2 == 0:
            print(i)

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> 


# 9. Buat function untuk menghitung penjumlahan dua angka.

def hitung_penjumlahan():

    def hitung_penjumlahan(angka_1, angka_2):
        return angka_1 + angka_2

    input_1 = int(input("Masukkan angka pertama: "))
    input_2 = int(input("Masukkan angka kedua: "))

    hasil = hitung_penjumlahan(input_1, input_2)

    print(f"Hasil penjumlahan = {hasil}")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka pertama: 5
# Masukkan angka kedua: 20
# Hasil penjumlahan = 25


# 10. Buat function untuk menghitung luas lingkaran.

def luas_lingkaran():

    def hitung_luas_lingkaran(jari_jari):
        phi = 3.14
        return phi * (jari_jari ** 2)

    r = float(input("Masukkan jari-jari lingkaran: "))

    luas = hitung_luas_lingkaran(r)

    print(f"Luas lingkaran = {luas}")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan jari-jari lingkaran: 5
# Luas lingkaran = 78.5


# 11. Buat program kalkulator sederhana (+, -, *, /)

def kalkulator_sederhana():

    angka_1 = int(input("Masukkan angka pertama: "))
    angka_2 = int(input("Masukkan angka kedua: "))

    operator = input("Masukkan operator (+, -, *, /): ")

    if operator == "+":
        hasil = angka_1 + angka_2
    elif operator == "-":
        hasil = angka_1 - angka_2
    elif operator == "*":
        hasil = angka_1 * angka_2
    elif operator == "/":
        if angka_2 != 0:
            hasil = angka_1 / angka_2
        else:
            hasil = "Error! Pembagian dengan nol tidak bisa."
    else:
        hasil = "Operator tidak valid!"

    # if type(hasil) in [int, float]:
    #     print(f"Hasil = {int(hasil)}")
    # else:
    #     print(f"hasil = {hasil}")

    print(f"Hasil = {hasil}")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka pertama: 1
# Masukkan angka kedua: 2
# Masukkan operator (+, -, *, /): +
# Hasil = 3
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka pertama: 1
# Masukkan angka kedua: 2
# Masukkan operator (+, -, *, /): -
# Hasil = -1
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka pertama: 1
# Masukkan angka kedua: 2
# Masukkan operator (+, -, *, /): *
# Hasil = 2
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka pertama: 1
# Masukkan angka kedua: 2
# Masukkan operator (+, -, *, /): /
# Hasil = 0.5


# 12. Buat program menentukan apakah seseorang boleh voting (umur >= 17).

def umur_voting():

    umur = int(input("Masukkan umur: "))

    if umur >= 17:
        print("Boleh voting")
    else:
        print("Tidak boleh voting")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan umur: 17
# Boleh voting
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan umur: 12
# Tidak boleh voting


# 13. Buat program menghitung rata-rata 3 nilai.

def hitung_mean():

    nilai_1 = int(input("Masukkan nilai pertama: "))
    nilai_2 = int(input("Masukkan nilai kedua: "))
    nilai_3 = int(input("Masukkan nilai ketiga: "))

    rata_rata = (nilai_1 + nilai_2 + nilai_3) / 3

    print(f"Rata-rata = {int(rata_rata)}")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan nilai pertama: 40
# Masukkan nilai kedua: 40
# Masukkan nilai ketiga: 5
# Rata-rata = 28


# 14. Buat program mengecek password minimal 8 karakter.

def cek_password():

    password = input("Masukkan password: ")

    if len(password) >= 8:
        print("Password valid")
    else:
        print("Password kurang dari 8 karakter!")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan password: 1019snoo
# Password valid
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan password: 6767o
# Password kurang dari 8 karakter!


# 15. Buat program menghitung diskon belanja jika total > 100000.

def hitung_diskon():

    total_belanja = int(input("Masukkan total belanja: "))

    if total_belanja > 100000:
        print("Anda mendapat diskon")
    else:
        print("Anda tidak mendapat diskon")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan total belanja: 67000
# Anda tidak mendapat diskon
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan total belanja: 167000
# Anda mendapat diskon


# 16. Buat program mencetak nama sebanyak n kali menggunakan loop.

def cetak_nama():

    nama = input("Masukkan nama: ")
    n = int(input("Masukkan jumlah perulangan: "))

    for i in range(n):
        print(nama)

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan nama: Fatih
# Masukkan jumlah perulangan: 67
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih
# Fatih


# 17. Buat program tabel perkalian dari angka yang diinput user.

def tabel_perkalian():

    angka = int(input("Masukkan angka perkalian: "))

    for i in range(1, 11):
        print(f"{angka} * {i} = {angka * i}")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka perkalian: 67
# 67 * 1 = 67
# 67 * 2 = 134
# 67 * 3 = 201
# 67 * 4 = 268
# 67 * 5 = 335
# 67 * 6 = 402
# 67 * 7 = 469
# 67 * 8 = 536
# 67 * 9 = 603
# 67 * 10 = 670


# 18. Buat program menghitung jumlah angka dari 1 sampai n.

def hitung_jumlah_angka():

    n = int(input("Masukkan nilai n: "))

    jumlah_total = 0

    for i in range(1, n + 1):
        jumlah_total += i

    print(f"Jumlah total = {jumlah_total}")

# # output:
# Masukkan nilai n: 2
# Jumlah total = 3

# 19. Buat program menentukan bilangan terbesar dari 3 angka.

def bilangan_terbesar():

    angka_1 = int(input("Masukkan angka pertama: "))
    angka_2 = int(input("Masukkan angka kedua: "))
    angka_3 = int(input("Masukkan angka ketiga: "))

    terbesar = max(angka_1, angka_2, angka_3)

    print(f"Bilangan terbesar = {terbesar}")

# # output: 
# Masukkan angka pertama: 1
# Masukkan angka kedua: 2
# Masukkan angka ketiga: 3
# Bilangan terbesar = 3


# 20. Buat program menu sederhana: 
#   1. Tambah
#   2. Kurang
#   3. Keluar

def tampilkan_menu():

    pilihan_1 = "Tambah"
    pilihan_2 = "Kurang"
    pilihan_3 = "Keluar"

    pilihan = input("Masukkan pilihan (1/2/3): ")

    if pilihan == "1":
        print(f"Menu dipilih: {pilihan_1}")
    elif pilihan == "2":
        print(f"Menu dipilih: {pilihan_2}")
    elif pilihan == "3":
        print(f"Menu dipilih: {pilihan_3}")
    else:
        print("Pilihan tidak ada!")

# # output:
# Masukkan pilihan (1/2/3): 1
# Menu dipilih: Tambah
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan pilihan (1/2/3): 2
# Menu dipilih: Kurang
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan pilihan (1/2/3): 3
# Menu dipilih: Keluar
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan pilihan (1/2/3): 4
# Pilihan tidak ada!


# 21. Buat program mengecek tahun kabisat.
# Skip

def cek_tahun_kabisat():

    tahun = int(input("Masukkan tahun: "))

    if tahun % 4 == 0:
        print("Tahun kabisat")
    else:
        print("Bukan tahun kabisat")

# # output:
# Masukkan tahun: 2026
# Bukan tahun kabisat
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan tahun: 2020
# Tahun kabisat


# 22. Buat program konversi jam ke menit.

def konversi_jam_menit():

    jam = int(input("Masukkan jam: "))

    menit = jam * 60

    print(f"{menit} menit")

# # output:
# Masukkan jam: 12
# 720 menit


# 23. Buat program menghitung BMI sederhana.

def hitung_bmi():

    berat = float(input("Masukkan berat badan (kg): "))
    tinggi_cm = float(input("Masukkan tinggi badan (cm): "))

    tinggi_meter = tinggi_cm / 100

    bmi = berat / (tinggi_meter ** 2)

    bmi_bulat = round(bmi, 1)

    print(f"BM = {bmi_bulat}")

# # output:
# Masukkan berat badan (kg): 80
# Masukkan tinggi badan (cm): 170
# BM = 27.7


# 24. Buat program menghitung luas dan keliling persegi.

def luas_keliling_persegi():

    sisi = int(input("Masukkan sisi: "))

    luas = sisi * sisi
    keliling = 4 * sisi

    print(f"Luas = {luas}")
    print(f"Keliling = {keliling}")

# # output:
# Masukkan sisi: 10
# Luas = 100
# Keliling = 40


# 25. Buat program mengecek apakah angka positif, negatif, atau nol.

def cek_angka():

    angka = float(input("Masukkan angka: "))

    if angka > 0:
        print("Bilangan positif")
    elif angka < 0:
        print("Bilangan negaif")
    else:
        print("Bilangan nol")

# # output:
# Masukkan angka: 1
# Bilangan positif
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka: -1
# Bilangan negaif
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan angka: 0
# Bilangan nol


# 26. Buat program simulasi ATM sederhana:
#   - cek saldo
#   - tarik saldo
#   - keluar

def simulasi_atm():

    saldo = "67.000"

    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        print(f"Saldo Anda adalah: Rp{saldo}")
    elif pilihan == "2":
        print(f"Saldo senilai Rp {saldo}. Berhasil ditarik!")
    elif pilihan == "3":
        print("Terimakasih sudah menggunakan program ATM sederhana ini!")
    else:
        print("Pilihan tidak valid!")

# # output:
# Pilih menu (1/2/3): 1
# Saldo Anda adalah: Rp67.000
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Pilih menu (1/2/3): 2
# Saldo senilai Rp 67.000. Berhasil ditarik!
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Pilih menu (1/2/3): 3
# Terimakasih sudah menggunakan program ATM sederhana ini!


# 27. Buat program menghitung faktorial menggunakan loop.

def hitung_faktorial():

    angka = int(input("Masukkan angka: "))

    hasil_faktorial = 1

    for i in range(1, angka + 1):
        hasil_faktorial *= i

    print(f"Faktorial = {hasil_faktorial}")

# # output:
# Masukkan angka: 67
# Faktorial = 36471110918188685288249859096605464427167635314049524593701628500267962436943872000000000000000


# 28. Buat program menghitung jumlah dalam sebuah kata.

def hitung_jumlah_huruf():

    kata = input("Masukkan kata: ")

    total_huruf = len(kata)

    print(f"Jumlah huruf = {total_huruf}")

# # output:
# Masukkan kata: Fatih
# Jumlah huruf = 5


# 29. Buat program mengecek apakah sebuah kata adalah palindrome.

def kata_palindrome():

    kata = input("Masukkan kata: ").lower()

    kata_terbalik = kata[::-1]

    if kata == kata_terbalik:
        print("Palindrome")
    else:
        print("Bukan palindrome")

# # output:
# Masukkan kata: Fatih
# Bukan palindrome
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Masukkan kata: katak
# Palindrome


# 30. Buat program game tebak angka sederhana.

def tebak_angka():
    
    angka_rahasia = 67

    print("Coba tebak angka 1-100!")

    while True:
        tebakan = int(input("Masukkan tebakan: "))

        if tebakan == angka_rahasia:
            print("Selamat, tebakan benar!")
            break
        elif tebakan < angka_rahasia:
            print("Tebakan terlalu kecil!")
        else:
            print("Tebakan terlalu besar!")

# # output:
# PS C:\Users\achma\Documents\vocational\course\kka\python\30-quetions> python3 question.py
# Coba tebak angka 1-100!
# Masukkan tebakan: 10
# Tebakan terlalu kecil!
# Masukkan tebakan: 100
# Tebakan terlalu besar!
# Masukkan tebakan: 67
# Selamat, tebakan benar!

def main():
    while True:
        tampilkan_ui()
        pilihan = input("Masukkan pilihan anda: ")

        if pilihan == "?":
            bantuan()
        elif pilihan == "!":
            daftar_fitur()
        elif pilihan == "/":
            keluar()
        elif pilihan == "1":
            luas_persegi_panjang()
        elif pilihan == "2":
            angka_genap_ganjil()
        elif pilihan == "3":
            hitung_total_belanja()
        elif pilihan == "4":
            tentukan_lulus()
        elif pilihan == "5":
            login_username_password()
        elif pilihan == "6":
            angka_sampai_10()
        elif pilihan == "7":
            angka_sampai_1()
        elif pilihan == "8":
            bilangan_genap()
        elif pilihan == "9":
            hitung_penjumlahan()
        elif pilihan == "10":
            luas_lingkaran()
        elif pilihan == "11":
            kalkulator_sederhana()
        elif pilihan == "12":
            umur_voting()
        elif pilihan == "13":
            hitung_mean()
        elif pilihan == "14":
            cek_password()
        elif pilihan == "15":
            hitung_diskon()
        elif pilihan == "16":
            cetak_nama()
        elif pilihan == "17":
            tabel_perkalian()
        elif pilihan == "18":
            hitung_jumlah_angka()
        elif pilihan == "19":
            bilangan_terbesar()
        elif pilihan == "20":
            tampilkan_menu()
        elif pilihan == "21":
            cek_tahun_kabisat()
        elif pilihan == "22":
            konversi_jam_menit()
        elif pilihan == "23":
            hitung_bmi()
        elif pilihan == "24":
            luas_keliling_persegi()
        elif pilihan == "25":
            cek_angka()
        elif pilihan == "26":
            simulasi_atm()
        elif pilihan == "27":
            hitung_faktorial()
        elif pilihan == "28":
            hitung_jumlah_huruf()
        elif pilihan == "29":
            kata_palindrome()
        elif pilihan == "30":
            tebak_angka()
        else:
            print("Pilihan tidak valid!")
main()