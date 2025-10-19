"""Project
You are tasked with creating a simple inventory management system for a market. The system should allow users to add, update, view, and
remove items from the inventory. Each item in the inventory will have a name, price, quantity, and category.
Functionality:
Add Item: Create a function add_item that allows users to add a new item to the inventory. Users should input the name, price, quantity,
and category of the item.
Update Item: Implement a function update_item that allows users to update the details of an existing item in the inventory.
Users should be able to update the price, quantity, and category of the item.
View Inventory: Develop a function view_inventory that displays all
items in the inventory along with their details (name, price, quantity, and category).
Remove Item: Create a function remove_item that allows users to remove an item from the inventory based on its name.
Search by Category: Implement a function search_by_category that allows users to search for items in the inventory based on their category.
The function should display all items belonging to the specified category.
Project Structure:
Define a list inventory to store the items in the market inventory. Each item should be represented as a dictionary with keys for name, price,
quantity, and category.
Implement the functions add_item, update_item, view_inventory, remove_item, and search_by_category to manage the inventory.
Create a main loop to interact with the user. The loop should prompt the user to choose from various options such as adding, updating, viewing,
removing items, or searching by category."""

inventory = []

def add_item():
    try:
        name = input("Enter item name: ").strip()
        price = float(input("Enter item price: "))
        quantity = int(input("Enter item quantity: "))
        category = input("Enter item category: ").strip()

        #check if item already exists
        for item in inventory:
            if item['name'].lower() == name.lower():
                print("Item already exists. Use update item option to modify")
                return

        item = {
            "name": name,
            "price": price,
            "quantity": quantity,
            "category": category
        }
        inventory.append(item)
        print(f" Item '{name}' added successfully.")
    except ValueError:
        print("Invalid input. Please enter correct data types.")

def update_item():
    try:
        uname = input("Enter the name of item you want to update: ").strip()
        for item in inventory:
            if item['name'].lower() == uname.lower():
                print("1: Update Price")
                print("2: Update Quantity")
                print("3: Update Category")

                uchoice = input("Choose an option (1-3): ").strip()

                if uchoice == '1':
                    uprice = float(input("Enter new value of price: "))
                    item['price'] = uprice
                    print("Item Price updated successfully")

                if uchoice == '2':
                    uquantity = int(input("Enter new value of Quantity: "))
                    item['quantity'] = uquantity
                    print("Item quantity updated successfully")

                if uchoice == '3':
                    ucat = input("Enter new value of Category: ").strip()
                    item['category'] = ucat
                    print("Item Category updated successfully")

                return
            else:
                print("Item not found in the Inventory List")


    except ValueError:
        print("Invalid input. Please enter correct data types.")

def view_inventory():
    try:
        for item in inventory:
            print(item)
            # print("Name: ", item['name'])
            # print("Price: ", item['price'])
            # print("Quantity: ", item['quantity'])
            # print("Category: ", item['category'])
            print("=============")

    except ValueError:
        print("Invalid input. Item name is either invalid or not found in the inventory list.")

def remove_item():
    rname = input("Enter the name of item you want to remove from Inventory: ").strip()

    try:
        for item in inventory:
            if item['name'].lower() == rname.lower():
                inventory.remove(item)
            print("Following item removed from list: ",item)
            # print("Name: ", item['name'])
            # print("Price: ", item['price'])
            # print("Quantity: ", item['quantity'])
            # print("Category: ", item['category'])
            print("=============")

    except ValueError:
        print("Invalid input. Item name is either invalid or not found in the inventory list.")

def search_category():
    try:
        uname = input("Enter the category of item you want to search: ").strip()
        for item in inventory:
            if item['category'].lower() == uname.lower():
                print(item)
                # print("Name: ", item['name'])
                # print("Price: ", item['price'])
                # print("Quantity: ", item['quantity'])
                # print("Category: ", item['category'])
                print("=============")

    except ValueError:
        print("Invalid input. Item name is either invalid or not found in the inventory list.")


def main():
    while 1:
        print("\n=== Market Inventory Menu ===")
        print("1. Add Item")
        print("2. Update Item")
        print("3. View Inventory")
        print("4. Remove Item")
        print("5. Search by Category")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == '1':
            add_item()
        elif choice == '2':
            update_item()
        elif choice == '3':
            view_inventory()
        elif choice == '4':
            remove_item()
        elif choice == '5':
            search_category()
        elif choice == '6':
            print("\n Exiting Inventory System. Goodbye!")
            break
        else:
            print("Invalid Option. Please enter a number between 1 and 6")

main()