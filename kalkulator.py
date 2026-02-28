while True:
    operasi = input("Masukkan Operasi :")

    if operasi == "exit":
        print("Program selesai. Terima kasih!")
        break

    if operasi not in ["+", "-", "*", "/"]:
        print("Operasi tidak dikenali\n")
        continue

    angka1 = int(input("Memasukkan angka pertama :"))
    angka2 = int(input("Memasukkan angka kedua :"))

    if operasi == "+":
        hasil = angka1 + angka2
        print("Hasil :",hasil)
    
    elif operasi == "-":
        hasil = angka1 - angka2
        print("Hasil :", hasil)
    
    elif operasi == "*":
        hasil = angka1 * angka2
        print("Hasil :", hasil)
    
    elif operasi =="/":
        if angka2 !=0:
            hasil = angka1 / angka2
            print("Hasil :", int(hasil))
        else:
            print("Tidak bisa dibagi dengan nol")

    print()

