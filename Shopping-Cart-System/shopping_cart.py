PRODUCTS = {
    "apple": 30,
    "banana": 10,
    "bread": 45,
    "milk": 60,
    "rice": 80,
}


def show_products():
    print("\nAvailable products")
    for name, price in PRODUCTS.items():
        print(f"{name.title():10} Rs.{price}")


def main():
    cart = {}
    print("Shopping Cart System")

    while True:
        print("\n1. Show Products\n2. Add Item\n3. View Cart\n4. Checkout\n5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_products()
        elif choice == "2":
            item = input("Enter product name: ").lower().strip()
            if item not in PRODUCTS:
                print("Product not found.")
                continue
            try:
                quantity = int(input("Enter quantity: "))
            except ValueError:
                print("Enter a valid quantity.")
                continue
            if quantity <= 0:
                print("Quantity must be positive.")
                continue
            cart[item] = cart.get(item, 0) + quantity
            print("Item added.")
        elif choice == "3":
            total = 0
            print("\nYour cart")
            for item, quantity in cart.items():
                amount = PRODUCTS[item] * quantity
                total += amount
                print(f"{item.title()} x {quantity} = Rs.{amount}")
            print(f"Total: Rs.{total}")
        elif choice == "4":
            total = sum(PRODUCTS[item] * quantity for item, quantity in cart.items())
            print(f"Pay Rs.{total}. Thank you for shopping.")
            cart.clear()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
