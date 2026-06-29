import time

class Transaction:
    def __init__(self, transactionID, customerName, productName, amount, transactionDate):
        self.transactionID = transactionID        # Integer
        self.customerName = customerName          # String
        self.productName = productName            # String
        self.amount = amount                      # Float
        self.transactionDate = transactionDate    # String

    def __str__(self):
        return f"{self.transactionID:<8} {self.customerName:<15} {self.productName:<15} RM{self.amount:<10.2f} {self.transactionDate}"


def display_transactions(transactions):
    print("\nTransaction List:")
    print("-" * 70)
    print(f"{'ID':<8} {'Customer':<15} {'Product':<15} {'Amount':<12} {'Date'}")
    print("-" * 70)

    for transaction in transactions:
        print(transaction)

    print("-" * 70)

recursive_calls = 0


def merge_sort(transactions):
    global recursive_calls
    recursive_calls += 1

    if len(transactions) <= 1:
        return transactions

    middle = len(transactions) // 2
    left_half = transactions[:middle]
    right_half = transactions[middle:]

    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    return merge(left_sorted, right_sorted)


def merge(left, right):
    sorted_list = []
    i = 0
    j = 0

    # Compare transactionID
    while i < len(left) and j < len(right):
        if left[i].transactionID < right[j].transactionID:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])

    return sorted_list

def binary_search(transactions, targetID, low, high):
    # Base case: transaction not found
    if low > high:
        return None


    middle = (low + high) // 2

    if transactions[middle].transactionID == targetID:
        return transactions[middle]

    elif targetID < transactions[middle].transactionID:
        return binary_search(transactions, targetID, low, middle - 1)

    else:
        return binary_search(transactions, targetID, middle + 1, high)


def linear_search(transactions, targetID):
    for transaction in transactions:
        if transaction.transactionID == targetID:
            return transaction

    return None


def display_time_complexity():
    print("\nTime Complexity Analysis")
    print("-" * 55)
    print(f"{'Algorithm':<20} {'Best Case':<12} {'Average Case':<12} {'Worst Case'}")
    print("-" * 55)
    print(f"{'Merge Sort':<20} {'O(n log n)':<12} {'O(n log n)':<12} {'O(n log n)'}")
    print(f"{'Binary Search':<20} {'O(1)':<12} {'O(log n)':<12} {'O(log n)'}")
    print(f"{'Linear Search':<20} {'O(1)':<12} {'O(n)':<12} {'O(n)'}")
    print("-" * 55)

transactions = [
    Transaction(105, "Ali", "Keyboard", 120.50, "2026-06-01"),
    Transaction(101, "Melissa", "Mouse", 55.90, "2026-06-02"),
    Transaction(110, "John", "Monitor", 650.00, "2026-06-03"),
    Transaction(103, "Siti", "Laptop Bag", 89.90, "2026-06-04"),
    Transaction(108, "Daniel", "Headset", 150.00, "2026-06-05"),
    Transaction(102, "Aina", "USB Cable", 25.50, "2026-06-06"),
    Transaction(109, "Jason", "Webcam", 230.00, "2026-06-07"),
    Transaction(104, "Farah", "Speaker", 180.00, "2026-06-08"),
    Transaction(107, "Mei Ling", "Power Bank", 99.90, "2026-06-09"),
    Transaction(106, "Kumar", "Tablet", 899.00, "2026-06-10")
]


def compare_performance(transactions):
    global recursive_calls
    recursive_calls = 0

    print("\nPerformance Comparison")

    start_time = time.perf_counter()
    sorted_transactions = merge_sort(transactions)
    end_time = time.perf_counter()

    merge_sort_time = end_time - start_time

    targetID = 103
    start_time = time.perf_counter()
    binary_search(sorted_transactions, targetID, 0, len(sorted_transactions) - 1)
    end_time = time.perf_counter()

    binary_search_time = end_time - start_time

    print("-" * 50)
    print(f"Merge Sort Time  : {merge_sort_time:.10f} seconds")
    print(f"Binary Search Time: {binary_search_time:.10f} seconds")
    print(f"Recursive Calls in Merge Sort: {recursive_calls}")
    print("-" * 50)

    print("\nAnalysis:")
    print("Merge Sort takes more time because it must sort the entire transaction list.")
    print("Binary Search is faster because it only searches half of the list each time.")
    print("However, Binary Search only works correctly after the data has been sorted.")


def menu():
    global transactions
    sorted_transactions = transactions

    while True:
        print("\n========== Online Shopping Transaction System ==========")
        print("1. Display all transactions")
        print("2. Sort transactions using Merge Sort")
        print("3. Search transaction using Binary Search")
        print("4. Search transaction using Linear Search")
        print("5. Insert new transaction")
        print("6. Display time complexity analysis")
        print("7. Compare Merge Sort and Binary Search performance")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_transactions(transactions)

        elif choice == "2":
            print("\nBefore Sorting:")
            display_transactions(transactions)

            recursive_calls = 0
            sorted_transactions = merge_sort(transactions)
            transactions = sorted_transactions

            print("\nAfter Sorting:")
            display_transactions(transactions)

        elif choice == "3":
            transactions = merge_sort(transactions)

            targetID = int(input("Enter transaction ID to search: "))
            result = binary_search(transactions, targetID, 0, len(transactions) - 1)

            if result:
                print("\nTransaction found:")
                print(result)
            else:
                print("\nTransaction not found.")

        elif choice == "4":
            targetID = int(input("Enter transaction ID to search: "))
            result = linear_search(transactions, targetID)

            if result:
                print("\nTransaction found:")
                print(result)
            else:
                print("\nTransaction not found.")

        elif choice == "5":
            transactionID = int(input("Enter transaction ID: "))
            customerName = input("Enter customer name: ")
            productName = input("Enter product name: ")
            amount = float(input("Enter amount: "))
            transactionDate = input("Enter transaction date YYYY-MM-DD: ")

            new_transaction = Transaction(
                transactionID,
                customerName,
                productName,
                amount,
                transactionDate
            )

            transactions.append(new_transaction)
            print("\nNew transaction inserted successfully.")

        elif choice == "6":
            display_time_complexity()

        elif choice == "7":
            compare_performance(transactions)

        elif choice == "8":
            print("Exiting program. Thank you.")
            break

        else:
            print("Invalid choice. Please try again.")


menu()