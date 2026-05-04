# ===============================
# TUGAS 7 - MINI SISTEM CLI
# ===============================

data = []

def input_data():
    global data
    jumlah = int(input("Masukkan jumlah data: "))
    for i in range(jumlah):
        nilai = int(input(f"Data ke-{i+1}: "))
        data.append(nilai)
    print("Data berhasil ditambahkan!\n")


def tampilkan_data():
    print("Data saat ini:", data)


def sorting_menu():
    global data
    print("\n1. Bubble Sort")
    print("2. Insertion Sort")
    pilihan = input("Pilih metode sorting: ")

    if pilihan == "1":
        data, langkah = bubble_sort(data)
        print("Hasil Bubble Sort:", data)
        print("Jumlah perbandingan:", langkah)

    elif pilihan == "2":
        data, langkah = insertion_sort(data)
        print("Hasil Insertion Sort:", data)
        print("Jumlah perbandingan:", langkah)


def searching_menu():
    if not data:
        print("Data kosong!")
        return

    target = int(input("Masukkan nilai yang dicari: "))

    print("\n1. Linear Search")
    print("2. Binary Search")
    pilihan = input("Pilih metode searching: ")

    if pilihan == "1":
        index, langkah = linear_search(data, target)
        print("Index:", index)
        print("Jumlah langkah:", langkah)

    elif pilihan == "2":
        sorted_data = sorted(data)
        index, langkah = binary_search(sorted_data, target)
        print("Data terurut:", sorted_data)
        print("Index:", index)
        print("Jumlah langkah:", langkah)


def menu():
    while True:
        print("\n===== MINI SISTEM DATA =====")
        print("1. Input Data")
        print("2. Tampilkan Data")
        print("3. Sorting")
        print("4. Searching")
        print("5. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            input_data()
        elif pilih == "2":
            tampilkan_data()
        elif pilih == "3":
            sorting_menu()
        elif pilih == "4":
            searching_menu()
        elif pilih == "5":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")


menu()