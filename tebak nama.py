daftar_nama = ["Septi", "Bayu", "Budi", "Tono", "Dika", "Danu", "Anto", "Elga", "Safi", "Anto"]

print("Selamat datang di game sederhana Kami")
print("#" * 80)

print("Daftar Nama :",",".join(daftar_nama))
print("Player 1 : Buatlah Secret Name Berdasarkan dari daftar Nama di atas")

secret_name = input("Masukkan secret name : ")
print("\n" * 50)

print("\nSecret name yang anda masukkan sudah tersimpan di sistem kami, biarkan teman anda untuk menebaknya")
print("Daftar Nama :",",".join(daftar_nama))
print("Sekarang giliran lawanmu yang menebak")

kesempatan = 3
player = 1

while kesempatan > 0:
    tebakan = input(f"Player{player}: Masukkan secret name yang akan kamu tebak :")

    if tebakan == secret_name:
        print("Selamat Tebakan Benar!")
        break
    else:
        kesempatan -=1
    if kesempatan > 0:
        print(f"{player}. Maaf Tebakanmu Salah | coba lagi ya...")
        print(f"sisa anda mencoba {kesempatan} kali lagi\n")
    
    else:
        print("Kesempatan habis! Game Over")
    
    player +=1
