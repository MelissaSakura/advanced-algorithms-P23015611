class Medicine:
    def __init__(self, medicine_id, name, item_type, quantity, price):
        self.medicine_id = medicine_id
        self.name = name
        self.item_type = item_type
        self.quantity = quantity
        self.price = price

    def __str__(self):
        return f"ID: {self.medicine_id}, Name: {self.name}, Type: {self.item_type}, Quantity: {self.quantity}, Price: RM{self.price:.2f}"


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return key % self.size

    def insert(self, medicine):
        index = self.hash_function(medicine.medicine_id)
        start_index = index

        while self.table[index] is not None:
            if self.table[index].medicine_id == medicine.medicine_id:
                self.table[index] = medicine
                print("Medicine updated successfully.")
                return

            index = (index + 1) % self.size

            if index == start_index:
                print("Hash table is full. Cannot insert medicine.")
                return

        self.table[index] = medicine
        print("Medicine inserted successfully.")

    def search(self, medicine_id):
        index = self.hash_function(medicine_id)
        start_index = index

        while self.table[index] is not None:
            if self.table[index].medicine_id == medicine_id:
                return self.table[index]

            index = (index + 1) % self.size

            if index == start_index:
                break

        return None

    def display(self):
        print("\n--- Pharmacy Inventory ---")
        for i in range(self.size):
            if self.table[i] is not None:
                print(f"Index {i}: {self.table[i]}")
            else:
                print(f"Index {i}: Empty")

    def delete(self, medicine_id):
        index = self.hash_function(medicine_id)
        start_index = index

        while self.table[index] is not None:
            if self.table[index].medicine_id == medicine_id:
                self.table[index] = None
                print("Medicine deleted successfully.")
                return

            index = (index + 1) % self.size

            if index == start_index:
                break

        print("Medicine not found.")

    def edit(self, medicine_id):
        medicine = self.search(medicine_id)

        if medicine is None:
            print("Medicine not found.")
            return

        print("Current Medicine Details:")
        print(medicine)

        medicine.name = input("Enter new medicine name: ")
        medicine.item_type = input("Enter new item type: ")
        medicine.quantity = int(input("Enter new quantity: "))
        medicine.price = float(input("Enter new price: "))

        print("Medicine edited successfully.")


def main():
    pharmacy = HashTable(10)

    sample_medicines = [
        Medicine(101, "Paracetamol", "Tablet", 100, 5.50),
        Medicine(102, "Cough Syrup", "Syrup", 50, 12.00),
        Medicine(103, "Vitamin C", "Supplement", 80, 18.90),
        Medicine(111, "Aspirin", "Tablet", 60, 7.20),
        Medicine(112, "Antacid", "Tablet", 40, 6.80)
    ]

    for medicine in sample_medicines:
        pharmacy.insert(medicine)

    while True:
        print("\n===== Pharmacy Inventory System =====")
        print("1. Display all medicines")
        print("2. Insert new medicine")
        print("3. Search medicine")
        print("4. Edit medicine")
        print("5. Delete medicine")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            pharmacy.display()

        elif choice == "2":
            medicine_id = int(input("Enter medicine ID: "))
            name = input("Enter medicine name: ")
            item_type = input("Enter item type: ")
            quantity = int(input("Enter quantity: "))
            price = float(input("Enter price: "))

            new_medicine = Medicine(medicine_id, name, item_type, quantity, price)
            pharmacy.insert(new_medicine)

        elif choice == "3":
            medicine_id = int(input("Enter medicine ID to search: "))
            result = pharmacy.search(medicine_id)

            if result:
                print("Medicine found:")
                print(result)
            else:
                print("Medicine not found.")

        elif choice == "4":
            medicine_id = int(input("Enter medicine ID to edit: "))
            pharmacy.edit(medicine_id)

        elif choice == "5":
            medicine_id = int(input("Enter medicine ID to delete: "))
            pharmacy.delete(medicine_id)

        elif choice == "6":
            print("Exiting Pharmacy Inventory System...")
            break

        else:
            print("Invalid choice. Please try again.")


main()