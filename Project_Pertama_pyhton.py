# PROJECT BUAT KALKULATOR #
# PAKAI IF ELSE AJA CONDITIONAL #
print("SELAMAT DATANG DI KALKULATOR GEOMETRI")
print("PILIH BENTUK GEOMETRI YANG INGIN DIHITUNG:")
print("1. Persegi")
print("2. Persegi Panjang")
print("3. Segitiga")
print("4. Lingkaran")
print("5. Trapesium")
print("6. Jajar Genjang")
print("7. Belah Ketupat")
Pilihan_bentuk = int(input("MASUKKAN PILIHAN ANDA (1-7): "))

if Pilihan_bentuk == 1:
    Sisi = float(input("Masukkan panjang sisi persegi: "))
    Luas = Sisi * Sisi
    Keliling = 4 * Sisi
    print("Luas Perseginya adalah:", Luas)
    print("Keliling Perseginya adalah:", Keliling)
elif Pilihan_bentuk == 2:
    Panjang = float(input("Masukkan panjang persegi panjang: "))
    Lebar = float(input("Masukkan lebar persegi panjang: "))
    Luas = Panjang * Lebar
    Keliling = 2 * (Panjang + Lebar)
    print("Luas Persegi Panjangnya adalah:", Luas, "cm2")
    print("Keliling Persegi Panjangnya adalah:", Keliling, "cm")
elif Pilihan_bentuk == 3:
    Alas = float(input("Masukkan alas segitiga: "))
    Tinggi = float(input("Masukkan tinggi segitiga: "))
    Luas = 0.5 * Alas * Tinggi
    Keliling = float(input("Masukkan keliling segitiga: "))
    print("Luas Segitiganya adalah:", Luas, "cm2")
    print("Keliling Segitiganya adalah:", Keliling, "cm")
elif Pilihan_bentuk == 4:
    Jari_jari = float(input("Masukkan jari-jari lingkaran: "))
    Luas = 3.14 * Jari_jari * Jari_jari
    Keliling = 2 * 3.14 * Jari_jari
    print("Luas Lingkarannya adalah:", Luas, "cm2")
    print("Keliling Lingkarannya adalah:", Keliling, "cm")
elif Pilihan_bentuk == 5:
    Sisi_a = float(input("Masukkan sisi a trapesium: "))
    Sisi_b = float(input("Masukkan sisi b trapesium: "))
    AB = float(input("Masukkan sisi miring trapesium1: "))
    BC = float(input("Masukkan sisi miring trapesium2: "))
    CD = float(input("Masukkan sisi miring trapesium3: "))
    AD = float(input("Masukkan sisi miring trapesium4: "))
    Tinggi = float(input("Masukkan tinggi trapesium: "))
    Luas = 0.5 * (Sisi_a + Sisi_b) * Tinggi
    Keliling = AB + BC + CD + AD
    print("Luas Trapesiumnya adalah:", Luas, "cm2")
    print("Keliling Trapesiumnya adalah:", Keliling, "cm")
elif Pilihan_bentuk == 6:
    Alas = float(input("Masukkan alas jajar genjang: "))
    Tinggi = float(input("Masukkan tinggi jajar genjang: "))
    Sisi_miring = float(input("Masukkan sisi miring jajar genjang: "))
    Luas = Alas * Tinggi
    Keliling = 2 * (Alas + Sisi_miring)
    print("Luas Jajar Genjangnya adalah:", Luas, "cm2")
    print("Keliling Jajar Genjangnya adalah:", Keliling, "cm")
elif Pilihan_bentuk == 7:
    Diagonal_1 = float(input("Masukkan diagonal 1 belah ketupat: "))
    Diagonal_2 = float(input("Masukkan diagonal 2 belah ketupat: "))
    Sisi = float(input("Masukkan panjang sisi belah ketupat: "))
    Luas = 0.5 * Diagonal_1 * Diagonal_2
    Keliling = 4 * Sisi
    print("Luas Belah Ketupatnya adalah:", Luas, "cm2")
    print("Keliling Belah Ketupatnya adalah:", Keliling, "cm")
else:
    print("Pilihan tidak valid. Silakan pilih angka antara 1-7.")

Ulangi = input("Apakah Anda ingin menghitung lagi? (ya/tidak): ")
if Ulangi.lower() == "ya":
    exec(open("Project_Pertama_pyhton.py").read())
else:
    print("Terima kasih telah menggunakan kalkulator geometri!")