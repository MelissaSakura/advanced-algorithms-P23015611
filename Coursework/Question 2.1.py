def merge_sort(transactions):
    """
    Sort customer transactions using Merge Sort.
    Sorting is based on transaction_id.
    """

    # Base case:
    # If the list has 0 or 1 item, it is already sorted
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

    # Compare transaction_id from both lists
    while i < len(left) and j < len(right):
        if left[i]["transaction_id"] < right[j]["transaction_id"]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    # Add remaining items from left list
    while i < len(left):
        sorted_list.append(left[i])
        i += 1

    # Add remaining items from right list
    while j < len(right):
        sorted_list.append(right[j])
        j += 1

    return sorted_list


def binary_search(transactions, target_id, low, high):

    if low > high:
        return None

    mid = (low + high) // 2

    if transactions[mid]["transaction_id"] == target_id:
        return transactions[mid]

    elif target_id < transactions[mid]["transaction_id"]:
        return binary_search(transactions, target_id, low, mid - 1)

    else:
        return binary_search(transactions, target_id, mid + 1, high)


transactions = [
    {"transaction_id": 105, "customer_name": "Ali", "amount": 250.00},
    {"transaction_id": 101, "customer_name": "Melissa", "amount": 120.50},
    {"transaction_id": 108, "customer_name": "John", "amount": 500.00},
    {"transaction_id": 103, "customer_name": "Siti", "amount": 75.90},
    {"transaction_id": 102, "customer_name": "Daniel", "amount": 300.00}
]

print("Original Transaction Data:")
for transaction in transactions:
    print(transaction)

sorted_transactions = merge_sort(transactions)

print("\nSorted Transaction Data:")
for transaction in sorted_transactions:
    print(transaction)

target_id = 103

result = binary_search(
    sorted_transactions,
    target_id,
    0,
    len(sorted_transactions) - 1
)

print("\nSearch Result:")
if result:
    print("Transaction found:")
    print(result)
else:
    print("Transaction not found.")