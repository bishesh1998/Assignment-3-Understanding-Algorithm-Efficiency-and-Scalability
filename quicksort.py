# quicksort.py
# Randomized and Deterministic Quicksort implementations plus benchmarks

from typing import List, Callable, Tuple
import random
import time
import sys
sys.setrecursionlimit(10000)


def deterministic_partition(arr, low, high):
    mid = (low + high) // 2
    pivot = arr[mid]
    i, j = low, high
    while i <= j:
        while i <= j and arr[i] < pivot:
            i += 1
        while i <= j and arr[j] > pivot:
            j -= 1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1
    return i - 1



def randomized_partition(arr: List[int], low: int, high: int) -> int:
    pivot_index = random.randint(low, high)
    arr[low], arr[pivot_index] = arr[pivot_index], arr[low]
    return deterministic_partition(arr, low, high)


def deterministic_quicksort_inplace(arr: List[int], low: int, high: int) -> None:
    if low < high:
        p = deterministic_partition(arr, low, high)
        deterministic_quicksort_inplace(arr, low, p - 1)
        deterministic_quicksort_inplace(arr, p + 1, high)


def randomized_quicksort_inplace(arr: List[int], low: int, high: int) -> None:
    if low < high:
        p = randomized_partition(arr, low, high)
        randomized_quicksort_inplace(arr, low, p - 1)
        randomized_quicksort_inplace(arr, p + 1, high)


def deterministic_quicksort(arr: List[int]) -> List[int]:
    a = arr[:]
    if a:
        deterministic_quicksort_inplace(a, 0, len(a) - 1)
    return a


def randomized_quicksort(arr: List[int]) -> List[int]:
    a = arr[:]
    if a:
        randomized_quicksort_inplace(a, 0, len(a) - 1)
    return a


def benchmark_sort(sort_fn: Callable[[List[int]], List[int]], arr: List[int]) -> float:
    arr_copy = arr[:]
    t0 = time.perf_counter()
    sort_fn(arr_copy)
    t1 = time.perf_counter()
    return t1 - t0


def generate_distributions(n: int, repeated: bool = False) -> dict:
    distributions = {}
    random_arr = [random.randint(0, n) for _ in range(n)]
    distributions["random"] = random_arr
    distributions["sorted"] = list(range(n))
    distributions["reverse"] = list(range(n - 1, -1, -1))
    if repeated:
        choices = [1, 2, 3, 5, 8]
        distributions["repeated"] = [random.choice(choices) for _ in range(n)]
    else:
        distributions["repeated"] = [random.randint(0, 5) for _ in range(n)]
    return distributions


def run_benchmarks(sizes: List[int]) -> None:
    algos: List[Tuple[str, Callable[[List[int]], List[int]]]] = [
        ("rand-qsort", randomized_quicksort),
        ("det-qsort", deterministic_quicksort),
    ]
    for n in sizes:
        distributions = generate_distributions(n, repeated=True)
        for name, arr in distributions.items():
            results = {}
            for label, fn in algos:
                t = benchmark_sort(fn, arr)
                results[label] = t
            print(f"n={n:6d} dist={name:8s} rand_q={results['rand-qsort']:.6f}s det_q={results['det-qsort']:.6f}s")


if __name__ == "__main__":
    sizes_to_test = [1000, 5000, 10000]
    run_benchmarks(sizes_to_test)
