
cart = {}
while True:
    print("\n--- Shopping Cart ---")
    print("1. Add item")
    print("2. View cart")
    print("3. Checkout")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter item name: ")
        price = float(input("Enter item price: "))
        cart[name] = price
        print("Item added successfully!")
    elif choice == "2":
        total = 0
        print("\nYour Cart:")
        for name, price in cart.items():
            print(name, "Rs", price)
            total += price
        print("Total: Rs", total)
    elif choice == "3":

        total = 0
        for price in cart.values():
            total += price
        print("Total: Rs", total)
        if total > 5000:
            discount = total * 0.10
            total = total - discount
            print("Discount: Rs", discount)
        print("Final Total: Rs", total)

        break
    else:
        print("Invalid choice!")
