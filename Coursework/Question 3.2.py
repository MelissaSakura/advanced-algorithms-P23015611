import threading
import time

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def run_multithreading():
    numbers = [50, 100, 200]
    results = {}

    def worker(num):
        results[num] = factorial(num)

    start_time = time.time_ns()

    threads = []
    for num in numbers:
        t = threading.Thread(target=worker, args=(num,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    end_time = time.time_ns()

    return end_time - start_time

def run_without_multithreading():
    numbers = [50, 100, 200]
    results = {}

    start_time = time.time_ns()

    for num in numbers:
        results[num] = factorial(num)

    end_time = time.time_ns()

    return end_time - start_time

rounds = 10

multi_times = []
normal_times = []

print("MULTITHREADING RESULTS")
print("----------------------")

for i in range(1, rounds + 1):
    elapsed_time = run_multithreading()
    multi_times.append(elapsed_time)
    print(f"Round {i}: {elapsed_time} ns")

average_multi = sum(multi_times) / rounds
print(f"Average time using multithreading: {average_multi:.2f} ns")


print("\nWITHOUT MULTITHREADING RESULTS")
print("-----------------------------")

for i in range(1, rounds + 1):
    elapsed_time = run_without_multithreading()
    normal_times.append(elapsed_time)
    print(f"Round {i}: {elapsed_time} ns")

average_normal = sum(normal_times) / rounds
print(f"Average time without multithreading: {average_normal:.2f} ns")