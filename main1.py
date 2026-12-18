
products = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "price": 45000},
    {"id": 2, "name": "Smartphone", "category": "Electronics", "price": 20000},
    {"id": 3, "name": "Headphones", "category": "Accessories", "price": 1500},
    {"id": 4, "name": "Keyboard", "category": "Accessories", "price": 800},
    {"id": 5, "name": "Mouse", "category": "Accessories", "price": 500},
    {"id": 6, "name": "Tablet", "category": "Electronics", "price": 15000}
]


def display_products(filtered_products):
    if not filtered_products:
        print("\nNo products found!")
        return

    for product in filtered_products:
        print("\nID:", product["id"])
        print("Name:", product["name"])
        print("Category:", product["category"])
        print("Price: Rs.", product["price"])


def filter_by_price():
    max_price = int(input("\nEnter maximum price: "))

    result = [
        product for product in products
        if product["price"] <= max_price
    ]

    print("\n--- Products Within Your Budget ---")
    display_products(result)


def filter_by_category():
    category = input("\nEnter category: ")

    result = [
        product for product in products
        if product["category"].lower() == category.lower()
    ]

    print("\n--- Category Wise Products ---")
    display_products(result)


def main():
    while True:
        print("\n===== E-Commerce Product Filtering =====")
        print("1. Show All Products")
        print("2. Filter By Price")
        print("3. Filter By Category")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            display_products(products)

        elif choice == "2":
            filter_by_price()

        elif choice == "3":
            filter_by_category()

        elif choice == "4":
            print("\nThank you!")
            break

        else:
            print("\nInvalid choice!")


if __name__ == "__main__":
    main()
