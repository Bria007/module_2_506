import random
import time
import csv


# =========================================
# STAGE 1: DATA INGESTION
# =========================================

def generate_data(n):
    """
    Generate unsorted dataset of size n.
    """
    return random.sample(range(n * 10), n)


# =========================================
# STAGE 2: DATA TRANSFORMATION
# =========================================

def prepare_data_for_binary(arr):
    """
    Sort data for binary search.
    """
    return sorted(arr)


# =========================================
# STAGE 3: PROCESSING LAYER (ALGORITHMS)
# =========================================

def linear_search(arr, target):
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1


def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# =========================================
# STAGE 4: PERFORMANCE MEASUREMENT
# =========================================

def measure_execution_time(function):
    start = time.perf_counter()
    result = function()
    end = time.perf_counter()
    return result, (end - start)


# =========================================
# STAGE 5: PIPELINE EXECUTION
# =========================================

def run_pipeline(sizes=(100, 1000, 10000)):
    results = []

    for n in sizes:
        print(f"\nProcessing dataset size: {n}")

        # Ingest
        raw_data = generate_data(n)

        # Transform
        sorted_data = prepare_data_for_binary(raw_data)

        # Targets
        present_target = random.choice(raw_data)
        absent_target = n * 10 + 99999

        for target, label in [(present_target, "Present"),
                              (absent_target, "Absent")]:

            # Linear Search
            lin_result, lin_time = measure_execution_time(
                lambda: linear_search(raw_data, target)
            )

            # Binary Search
            bin_result, bin_time = measure_execution_time(
                lambda: binary_search(sorted_data, target)
            )

            results.append({
                "DatasetSize": n,
                "TargetType": label,
                "LinearTime": lin_time,
                "BinaryTime": bin_time,
                "LinearResult": lin_result,
                "BinaryResult": bin_result
            })

            print(f"Target {label}:")
            print(f"  Linear Time: {lin_time:.8f}")
            print(f"  Binary Time: {bin_time:.8f}")

    return results


# =========================================
# STAGE 6: STORE RESULTS (LOAD)
# =========================================

def save_results(results, filename="pipeline_results.csv"):
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "DatasetSize",
            "TargetType",
            "LinearTime",
            "BinaryTime",
            "LinearResult",
            "BinaryResult"
        ])

        for row in results:
            writer.writerow(row.values())

    print(f"\nResults saved to {filename}")


# =========================================
# MAIN EXECUTION
# =========================================

if __name__ == "__main__":
    results = run_pipeline()
    save_results(results)