def great_customer():
    print("Welcome to the Art Supplies Store!")
    print("Let's calculate your art supplies bill.")
def calculate_total(price, item):
    total = price * items
    return total
def calculate_change(paid, total):
    change = paid - total
    return change
def thank_you_message(items):
    if item >= 5:
        return "Thank you for your big order! Enjoy creating your art!"
    else:
        return "Thank you for shopping with us today!"
great_customer()
price = float(input("Enter the price per art item: $))
items = int(input("Enter the number of items bought: "))
total_cost = round(calculate_total(price, itmes), 2)
print(f"Your total cost is: ${total_cost}")
amount_paid = float(input("Enter the amount paid: $))
change_due = round(calculate_change(amount_paid, total_cost), 2)
closing_msg = thank_you_message(items)
print("\n--- ART SUPPLIES BILL SUMMARY ---")
print(f"Price per item: ${price:.2f}")
print(f"Items brought:   {items}")
print(f"Total cost:      ${total_cost:.2f}")
print(f"Amount paid:     ${amount_paid:.2f}")
print(f"Change due:      ${change_due:.2f}")
print("----------------------------------")
print(closing_msg)