class Store:
    def __init__(self):
        self.items = {}
    
    def add(self, item : str, quantity : int) -> None:
        if item in self.items:
            print(f"Item: {item} already exists.")
            return
        
        self.items[item] = quantity
        print(f"Item: {item} added successfully.")
    
    def update(self, item : str, quantity : int) -> None:
        if item not in self.items:
            print(f"Item: {item} doesn't exist.")
            return
        
        pre_quantity = self.items[item]
        self.items[item] += quantity
        print(f"Item {item} updated successfully from quantity: {pre_quantity} to {self.items[item]}.")
    
    def remove(self, item : str, quantity : int) -> None:
        if item not in self.items:
            print(f"Item: {item} doesn't exist.")
            return
        
        if self.items[item] - quantity < 0:
            print(f"Quantity {self.items[item]} is not enough.")
            return
        
        pre_quantity = self.items[item]
        self.items[item] -= quantity
        print(f"Item {item} removed successfully from quantity: {pre_quantity} to {self.items[item]}.")
    
    def search(self, item : str) -> None:
        if item in self.items:
            print(f"Item: {item} found, quantity: {self.items[item]}")
        else:
            print(f"Item: {item} doesn't exist.")
    
    def display_items(self) -> None: 
        if not self.items:
            print("No items exist.")
            return
        
        for num, (item, quantity) in enumerate(self.items.items(), start=1):
            print(f"Item {num}: {item}, Quantity: {quantity}")
    
    def low_stock_alerts(self) -> None:
        for item, quantity in self.items.items():
            if quantity < 10:
                print(f"Alert: Only {quantity} of {item} left in stock.")

def display_menu():
    print("\nWelcome to our Inventory Management System")
    print("Choose an option: ")
    print("1. Add an item")
    print("2. Update an item")
    print("3. Remove an item")
    print("4. Search for an item")
    print("5. Display items")
    print("6. Check for low stock alerts")
    print("7. Exit")

store = Store()

while True:
    display_menu()
    
    option = input("Enter your option: ").strip().lower()
    
    if option == "1":
        item = input("Enter the item: ").strip().title()
        quantity = int(input(f"Enter {item}'s quantity: "))
        store.add(item, quantity)
    
    elif option == "2":
        item = input("Enter item's name: ").strip().title()
        quantity = int(input(f"Enter the quantity to add: "))
        store.update(item, quantity)
    
    elif option == "3":
        item = input("Enter item's name: ").strip().title()
        quantity = int(input(f"Enter the quantity to remove: "))
        store.remove(item, quantity)
    
    elif option == "4":
        item = input("Enter item's name: ").strip().title()
        store.search(item)
    
    elif option == "5":
        store.display_items()
    
    elif option == "6":
        store.low_stock_alerts()
    
    elif option == "7":
        print("Thanks for using our system!")
        break
    
    else:
        print("Invalid choice, please follow the instructions")
