# TUGAS 5 - SEARCHING

data = [5, 12, 7, 20, 3, 25, 17, 8, 30, 15,
        2, 18, 11, 9, 22, 27, 6, 14, 19, 10]

def linear_search(data, target):
    langkah = 0
    for i in range(len(data)):
        langkah += 1
        if data[i] == target:
            return i, langkah
    return -1, langkah

def binary_search(data, target):
    data = sorted(data)
    left = 0
    right = len(data) - 1
    langkah = 0

    while left <= right:
        langkah += 1
        mid = (left + right) // 2

        if data[mid] == target:
            return mid, langkah
        elif data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1, langkah

print("DATA:", data)
target = int(input("Masukkan angka yang ingin dicari: "))

index1, langkah1 = linear_search(data, target)
index2, langkah2 = binary_search(data, target)

print("\n=== HASIL LINEAR SEARCH ===")
print("Index:", index1)
print("Jumlah langkah:", langkah1)

print("\n=== HASIL BINARY SEARCH ===")
print("Index:", index2)
print("Jumlah langkah:", langkah2)