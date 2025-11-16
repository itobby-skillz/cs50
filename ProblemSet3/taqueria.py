item_prices = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

item_total = 0.0

while True:
    try:
        item = input("Item: ").strip().title()
        if item in item_prices:
            item_total += item_prices[item]
        print(f"Total: ${item_total:.2f}", sep="")
    except EOFError:
        print()
        break
    except KeyError:
        pass
