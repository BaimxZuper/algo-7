def cek_angka(n):
    if 10 <= n % 100 <= 20:
        return "th"
    elif n % 10 == 1:
        return "st"
    elif n % 10 == 2:
        return "nd"
    elif n % 10 == 3:
        return "rd"
    else:
        return "th"

while True:
    angka = int(input("Masukkan angka (0 untuk berhenti): "))
    if angka == 0:
        print("Terima kasih telah menggunakan program saya")
        break
    else:
        hasil = cek_angka(angka)
        print(str(angka) + hasil)
