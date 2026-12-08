drink = 5
food = 8
people = 2
tip = 0.5

def total_bills (bill):
    bill = ((drink + food) * people) + tip
    return bill

print(total_bills(5));