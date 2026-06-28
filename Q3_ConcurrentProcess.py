import threading
import time


# ==================================
# Factorial Function
# ==================================

def factorial(n):

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# ==================================
# Thread Worker
# ==================================

def calculate_factorial(number):

    factorial(number)


# ==================================
# MULTITHREADING EXPERIMENT
# ==================================

print("\n===== MULTITHREADING =====")

multi_times = []

for round_num in range(1, 11):

    start_time = time.perf_counter_ns()

    t1 = threading.Thread(target=calculate_factorial, args=(50,))
    t2 = threading.Thread(target=calculate_factorial, args=(100,))
    t3 = threading.Thread(target=calculate_factorial, args=(200,))

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    end_time = time.perf_counter_ns()

    elapsed = end_time - start_time

    multi_times.append(elapsed)

    print(f"Round {round_num}: {elapsed} ns")

average_multi = sum(multi_times) / len(multi_times)

print("\nAverage Multithreading Time:", average_multi, "ns")


# ==================================
# SINGLE THREAD EXPERIMENT
# ==================================

print("\n===== SINGLE THREAD =====")

single_times = []

for round_num in range(1, 11):

    start_time = time.perf_counter_ns()

    factorial(50)
    factorial(100)
    factorial(200)

    end_time = time.perf_counter_ns()

    elapsed = end_time - start_time

    single_times.append(elapsed)

    print(f"Round {round_num}: {elapsed} ns")

average_single = sum(single_times) / len(single_times)

print("\nAverage Single Thread Time:", average_single, "ns")


# ==================================
# COMPARISON
# ==================================

print("\n===== PERFORMANCE COMPARISON =====")

print("Average Multithreading Time :", average_multi, "ns")
print("Average Single Thread Time  :", average_single, "ns")

if average_multi < average_single:
    print("Multithreading is faster.")
else:
    print("Single Thread is faster.")