# benchmark_assignment3.py
# Run empirical comparisons for Quicksort variants and test HashTable performance

from quicksort import randomized_quicksort, deterministic_quicksort
from hashtable_chaining import HashTable
import random
import time
import sys
sys.setrecursionlimit(10000)


def benchmark_sorts():
    sizes = [1000, 5000, 10000]
    distributions = ["random", "sorted", "reverse", "repeated"]
    for n in sizes:
        for dist in distributions:
            if dist == "random":
                arr = [random.randint(0, n) for _ in range(n)]
            elif dist == "sorted":
                arr = list(range(n))
            elif dist == "reverse":
                arr = list(range(n - 1, -1, -1))
            else:
                vals = [1, 2, 3, 5, 8]
                arr = [random.choice(vals) for _ in range(n)]

            t_rand = time_sort(randomized_quicksort, arr)
            t_det = time_sort(deterministic_quicksort, arr)
            print(f"n={n:6d} dist={dist:8s} rand_q={t_rand:.6f}s det_q={t_det:.6f}s")


def time_sort(sort_fn, arr):
    arr_copy = arr[:]
    t0 = time.perf_counter()
    sort_fn(arr_copy)
    t1 = time.perf_counter()
    return t1 - t0


def benchmark_hashtable():
    n = 50000
    keys = list(range(n))
    random.shuffle(keys)
    ht = HashTable(initial_capacity=16)

    t0 = time.perf_counter()
    for k in keys:
        ht.insert(k, k * 2)
    t1 = time.perf_counter()
    insert_time = t1 - t0

    random.shuffle(keys)
    t0 = time.perf_counter()
    found = 0
    for k in keys:
        v = ht.search(k)
        if v is not None:
            found += 1
    t1 = time.perf_counter()
    search_time = t1 - t0

    t0 = time.perf_counter()
    removed = 0
    for k in keys[: n // 2]:
        if ht.delete(k):
            removed += 1
    t1 = time.perf_counter()
    delete_time = t1 - t0

    print(f"hashtable: inserts={insert_time:.6f}s searches={search_time:.6f}s deletes={delete_time:.6f}s size_after={len(ht)}")


if __name__ == "__main__":
    benchmark_sorts()
    benchmark_hashtable()
