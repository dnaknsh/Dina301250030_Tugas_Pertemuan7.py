# ===============================
# TUGAS 6 - SORTING
# ===============================

def bubble_sort(data):
    arr = data.copy()
    n = len(arr)
    perbandingan = 0

    for i in range(n):
        for j in range(0, n - i - 1):
            perbandingan += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr, perbandingan


def insertion_sort(data):
    arr = data.copy()
    perbandingan = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0:
            perbandingan += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, perbandingan


data_sort = [5, 12, 7, 20, 3, 25, 17, 8, 30, 15,
             2, 18, 11, 9, 22, 27, 6, 14, 19, 10]

hasil_bubble, banding_bubble = bubble_sort(data_sort)
hasil_insertion, banding_insertion = insertion_sort(data_sort)

print("\nBubble Sort:")
print("Hasil:", hasil_bubble)
print("Jumlah perbandingan:", banding_bubble)

print("\nInsertion Sort:")
print("Hasil:", hasil_insertion)
print("Jumlah perbandingan:", banding_insertion)