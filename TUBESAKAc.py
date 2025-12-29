# =========================================================
# TUGAS BESAR ANALISIS KOMPLEKSITAS ALGORITMA
# Jump Search vs Binary Search
# =========================================================

import math
import time
import random
import matplotlib.pyplot as plt


# JUMP SEARCH 
def jump_search(arr, target):
    n = len(arr)
    step = int(math.sqrt(n))
    prev = 0

    while prev < n and arr[min(step, n) - 1] < target:
        prev = step
        step += int(math.sqrt(n))
        if prev >= n:
            return -1

    for i in range(prev, min(step, n)):
        if arr[i] == target:
            return i

    return -1


# BINARY SEARCH ITERATIF
def binary_search_iterative(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# BINARY SEARCH REKURSIF  
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1

    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, left, mid - 1)
    else:
        return binary_search_recursive(arr, target, mid + 1, right)


# TEST & GRAFIK
def test_and_plot():
    sizes = [100, 1000, 5000, 10000, 20000]

    jump_times = []
    binary_iter_times = []
    binary_rec_times = []

    percobaan = 10

    random.seed(0)

    print("\nPERBANDINGAN RUNNING TIME (rata-rata dari 10x)")
    print("---------------------------------------------------------------")
    print("Ukuran | Jump Search | Binary Iteratif | Binary Rekursif")
    print("---------------------------------------------------------------")

    for size in sizes:
        jump_total = 0.0
        binary_iter_total = 0.0
        binary_rec_total = 0.0
        data = list(range(size))
        for _ in range(percobaan):
            target = random.choice(data)

            start = time.time()
            jump_search(data, target)
            jump_total += (time.time() - start)

            start = time.time()
            binary_search_iterative(data, target)
            binary_iter_total += (time.time() - start)

            start = time.time()
            binary_search_recursive(data, target, 0, size - 1)
            binary_rec_total += (time.time() - start)

        jump_avg = jump_total / percobaan
        binary_iter_avg = binary_iter_total / percobaan
        binary_rec_avg = binary_rec_total / percobaan

        jump_times.append(jump_avg)
        binary_iter_times.append(binary_iter_avg)
        binary_rec_times.append(binary_rec_avg)

        print(f"{size:6} | {jump_avg:.8f} | {binary_iter_avg:.8f} | {binary_rec_avg:.8f}")

    # GRAFIK
    plt.plot(sizes, jump_times, marker='o', label='Jump Search')
    plt.plot(sizes, binary_iter_times, marker='o', label='Binary Search Iteratif')
    plt.plot(sizes, binary_rec_times, marker='o', label='Binary Search Rekursif')

    plt.xlabel("Ukuran Data (n)")
    plt.ylabel("Waktu Eksekusi (detik)")
    plt.title("Perbandingan Running Time Algoritma Pencarian")
    plt.legend()
    plt.grid(True)
    plt.show()


# MAIN 
def main():
    print("===============================================")
    print("APLIKASI ANALISIS KOMPLEKSITAS ALGORITMA")
    print("Jump Search vs Binary Search")
    print("===============================================")

    test_and_plot()


if __name__ == "__main__":
    main()
