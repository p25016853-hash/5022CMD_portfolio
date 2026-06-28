# Product Entity Class
class Product:

    def __init__(self, product_id, name, category, price, quantity):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return (f"{self.product_id} | {self.name} | "
                f"{self.category} | RM{self.price:.2f} | "
                f"Stock: {self.quantity}")


# Hash Table Class
class HashTable:

    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return key % self.size

    # Insert Function (Linear Probing)
    def insert(self, product):

        index = self.hash_function(product.product_id)

        while self.table[index] is not None:
            index = (index + 1) % self.size

        self.table[index] = product

    # Search Function
    def search(self, product_id):

        index = self.hash_function(product_id)
        start = index

        while self.table[index] is not None:

            if self.table[index].product_id == product_id:
                return self.table[index]

            index = (index + 1) % self.size

            if index == start:
                break

        return None

    # Display Function
    def display(self):

        print("\n===== PHARMACY INVENTORY =====")

        for item in self.table:

            if item is not None:
                print(item)


# Create Hash Table
ht = HashTable(10)

# Sample Pharmacy Products
products = [
    Product(101, "Panadol", "Tablet", 12.50, 50),
    Product(102, "Vitamin C", "Supplement", 25.00, 30),
    Product(103, "Cough Syrup", "Syrup", 18.90, 20),
    Product(104, "Fish Oil", "Supplement", 35.50, 15),
    Product(105, "Antacid", "Tablet", 9.90, 40)
]

# Insert Products into Hash Table
for product in products:
    ht.insert(product)

# Display Inventory
ht.display()