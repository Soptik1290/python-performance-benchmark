from __future__ import print_function  # kvůli kompatibilitě s Python 2
import time
import math
import multiprocessing
import sys


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def count_primes_in_range(start, end):
    count = 0
    for i in range(start, end):
        if is_prime(i):
            count += 1
    return count


def single_core_test():
    print("🔹 Running single-core test...")
    start = time.time()
    count_primes_in_range(2, 200000)
    end = time.time()
    return end - start


def multi_core_test():
    print("🔹 Running multi-core test...")
    start = time.time()
    cores = multiprocessing.cpu_count()
    pool = multiprocessing.Pool(cores)

    step = 200000 // cores
    tasks = [(i * step, (i + 1) * step) for i in range(cores)]

    results = pool.starmap(count_primes_in_range, tasks)
    pool.close()
    pool.join()

    total_primes = sum(results)
    end = time.time()
    return end - start, total_primes


if __name__ == "__main__":
    print("=== Python Performance Benchmark ===")
    print("Python version:", sys.version.split()[0])
    print("CPU cores detected:", multiprocessing.cpu_count())
    print("------------------------------------")

    single = single_core_test()
    multi, primes = multi_core_test()

    print("\n=== Results ===")
    print("Single-core time: %.2f s" % single)
    print("Multi-core time:  %.2f s" % multi)
    print("Speed-up:         %.2fx faster on multiple cores" % (single / multi))
    print("Primes found:     %d" % primes)
