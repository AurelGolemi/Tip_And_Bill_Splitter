drink = 20
food = 50
people = 2
tip = 5

def total_bills (bill):
    bill = ((drink + food + tip) / people)
    return bill

print(total_bills(5));