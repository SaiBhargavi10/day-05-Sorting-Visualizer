import time
import os
import random

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print("=" * 50)
    print("        SORTING ALGORITHM VISUALIZER")
    print("        Interactive Console Application")
    print("=" * 50)
    
def visualize_array(arr, active=None, speed=0.4):
    for i, val in enumerate(arr):
        bar = "█" * val
        if active and i in active:
            print(f"> {bar}")
        else:
            print(f"  {bar}")
    print("-" * 50)
    time.sleep(speed)

def bubble_sort(arr, visualize=False, speed=0.4):
    comparisons = swaps = 0
    n = len(arr)

    start = time.time()
    for i in range(n):
        for j in range(n - i - 1):
            comparisons += 1
            if visualize:
                clear_screen()
                banner()
                print("\nBubble Sort Running...\n")
                visualize_array(arr, [j, j+1], speed)

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1

    return comparisons, swaps, round(time.time() - start, 4)

def selection_sort(arr, visualize=False, speed=0.4):
    comparisons = swaps = 0
    n = len(arr)

    start = time.time()
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if visualize:
                clear_screen()
                banner()
                print("\nSelection Sort Running...\n")
                visualize_array(arr, [min_idx, j], speed)

            if arr[j] < arr[min_idx]:
                min_idx = j

        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1

    return comparisons, swaps, round(time.time() - start, 4)

def main():
    clear_screen()
    banner()

    print("\n1. Enter custom array")
    print("2. Generate random array")
    choice = input("\nChoose input type: ")

    if choice == "1":
        arr = list(map(int, input("\nEnter numbers (max 12): ").split()))
    else:
        arr = [random.randint(1, 10) for _ in range(10)]
        print("\nGenerated Array:", arr)
        time.sleep(2)

    print("\nVisualization Mode?")
    visualize = input("Enable visualization (y/n): ").lower() == 'y'
    speed = 0.4

    if visualize:
        try:
            speed = float(input("Enter visualization speed (0.1–1.0): "))
        except:
            pass

    results = []

    for algo_name, algo in [
        ("Bubble Sort", bubble_sort),
        ("Selection Sort", selection_sort)
    ]:
        arr_copy = arr.copy()
        comps, swaps, t = algo(arr_copy, visualize, speed)
        results.append((algo_name, comps, swaps, t))

    clear_screen()
    banner()
    print("\nSORTING SUMMARY REPORT\n")
    print(f"{'Algorithm':15}{'Comparisons':15}{'Swaps':10}{'Time(s)'}")
    print("-" * 50)

    for r in results:
        print(f"{r[0]:15}{r[1]:15}{r[2]:10}{r[3]}")

    print("\nFinal Sorted Array:", sorted(arr))

if __name__ == "__main__":
    main()