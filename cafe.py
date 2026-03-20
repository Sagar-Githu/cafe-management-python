menu = {
    "coffee": 75,
    "tea": 50,
    "sandwich": 50,
    "pizza": 100,
    "salad": 120,
    "water": 30
}

print("Welcome to the Cafe!")
print("Here is the menu:")
print("coffee - 75 Rs \n | tea - 50 Rs \n | sandwich - 50 Rs \n | pizza - 100 Rs \n | salad - 120 Rs \n | water - 30 Rs \n ")

order_total = 0
item_1 = input("Enter the first item you want to order: ")

if item_1 in menu:
    qty_1 = int(input(f"How many {item_1}s would you like to order? "))
    order_total += menu[item_1] * qty_1
    print(f"{qty_1} {item_1}(s) have been added to your cart.")
    more = input("Do you want to order more items? (yes/no): ")
    if more.lower() == "yes":
        item_2 = input("Enter the second item you want to order: ")
        if item_2 in menu:
            qty_2 = int(input(f"How many {item_2}s would you like to order? "))
            order_total += menu[item_2] * qty_2
            print(f"{qty_2} {item_2}(s) have been added to your cart.")
            print(f"Your total order amount is {order_total} Rs.")
        else:
            print(f"Sorry, {item_2} is not available in the menu or something is wrong.")
else:
    print(f"Sorry, {item_1} is not available in the menu or something is wrong.")
    
if order_total > 200:
    discount = order_total * 0.10
    final_total = order_total - discount
    print("Congratulations! You have received a 10% discount on your order.")
    print(f"Your total order amount after discount is {final_total:.2f} Rs.")
else:
    print(f"Your total order amount is {order_total} Rs.")

print("Thank you for visiting the cafe!")
