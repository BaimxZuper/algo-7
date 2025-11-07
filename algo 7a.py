def cek_prima(angka):
    def tampilkan_hasil():
        if angka <= 1:
            print(angka, "bukan bilangan prima.")
        else:
            for i in range(2, angka):
                if angka % i == 0:
                    print(angka, "bukan bilangan prima.")
                    return
            print(angka, "adalah bilangan prima.")

    tampilkan_hasil()

bilangan = int(input("Masukkan bilangan: "))
cek_prima(bilangan)
