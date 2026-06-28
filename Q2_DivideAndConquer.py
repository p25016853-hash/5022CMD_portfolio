import time


# Transaction Entity Class
class Transaction:

    def __init__(self, transaction_id, customer_name,
                 product_name, amount, transaction_date):

        self.transaction_id = transaction_id
        self.customer_name = customer_name
        self.product_name = product_name
        self.amount = amount
        self.transaction_date = transaction_date

    def __str__(self):

        return (f"{self.transaction_id} | "
                f"{self.customer_name} | "
                f"{self.product_name} | "
                f"RM{self.amount:.2f} | "
                f"{self.transaction_date}")


# Dataset
transactions = [
    Transaction(1001, "Alice", "Laptop", 3500.00, "2025-01-10"),
    Transaction(1005, "Bob", "Mouse", 89.90, "2025-01-12"),
    Transaction(1003, "Charlie", "Keyboard", 150.50, "2025-01-11"),
    Transaction(1008, "David", "Monitor", 899.00, "2025-01-15"),
    Transaction(1002, "Emma", "Headset", 199.90, "2025-01-10"),
    Transaction(1007, "Frank", "SSD", 320.00, "2025-01-14"),
    Transaction(1004, "Grace", "Printer", 650.00, "2025-01-13"),
    Transaction(1006, "Henry", "Webcam", 120.00, "2025-01-13"),
    Transaction(1009, "Ivy", "Tablet", 1299.00, "2025-01-16"),
    Transaction(1010, "Jack", "Smartphone", 2599.00, "2025-01-17")
]


# Display Function
def display_transactions(data):

    print("\n===== TRANSACTION LIST =====")

    for transaction in data:
        print(transaction)


# Merge Sort
def merge_sort(data):

    if len(data) > 1:

        mid = len(data) // 2

        left = data[:mid]
        right = data[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):

            if left[i].transaction_id < right[j].transaction_id:
                data[k] = left[i]
                i += 1
            else:
                data[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            data[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            data[k] = right[j]
            j += 1
            k += 1


# Binary Search
def binary_search(data, target):

    left = 0
    right = len(data) - 1

    while left <= right:

        mid = (left + right) // 2

        if data[mid].transaction_id == target:
            return data[mid]

        elif data[mid].transaction_id < target:
            left = mid + 1

        else:
            right = mid - 1

    return None


# Linear Search
def linear_search(data, target):

    for transaction in data:

        if transaction.transaction_id == target:
            return transaction

    return None


# Before Sorting
print("\n===== BEFORE SORTING =====")
display_transactions(transactions)

# Merge Sort
merge_sort(transactions)

# After Sorting
print("\n===== AFTER SORTING =====")
display_transactions(transactions)

# Existing Search
print("\n===== EXISTING TRANSACTION SEARCH =====")

result = binary_search(transactions, 1005)

if result:
    print(result)
else:
    print("Transaction not found")

# Non-existing Search
print("\n===== NON-EXISTING TRANSACTION SEARCH =====")

result = binary_search(transactions, 9999)

if result:
    print(result)
else:
    print("Transaction not found")

# Performance Comparison
print("\n===== PERFORMANCE COMPARISON =====")

start = time.perf_counter_ns()
binary_search(transactions, 1009)
end = time.perf_counter_ns()

binary_time = end - start

start = time.perf_counter_ns()
linear_search(transactions, 1009)
end = time.perf_counter_ns()

linear_time = end - start

print("Binary Search Time:", binary_time, "ns")
print("Linear Search Time:", linear_time, "ns")