amount_due = 50
print(f"Amount Due: {amount_due}")
while amount_due > 0:
    inserted_amount = int(input("Insert Coin: "))
    match inserted_amount:
        case 5 | 10 | 25:
            amount_due -= inserted_amount
    if amount_due > 0:
        print(f"Amount Due: {amount_due}")
print(f"Change Owed: {abs(amount_due)}")
