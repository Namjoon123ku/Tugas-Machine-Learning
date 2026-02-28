kamus = {
    "kamu": "sia",
    "mandi": "maneng",
    "makan": "mangan",
    "saya": "kaji"
}

while True:
    kata = input("Masukkan satu kata yang ingin di translate : ")

    kata_list = kata.split()

    if len(kata_list) == 1:
        if kata in kamus:
            print(f"translata dari kata ['{kata}'] adalah = {kamus[kata]}")
        else:
            print("Kata tidak ditemukan")

    else:
        for k in kata_list:
            if k in kamus:
                print(f"translata dari kata {kata_list} adalah = {kamus[k]}")
            else:
                print(f"translata dari kata {kata_list} adalah = tidak ada")
    
    print() 