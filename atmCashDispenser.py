""" 
A campus ATM has a limited set of note denominations, such as Rs. 500, Rs. 200 and Rs. 100. A student
requests a withdrawal, and the ATM should dispense the amount using as few notes as possible. The
program must also identify amounts that cannot be dispensed exactly with the available denominations.
"""

"""
Input a withdrawal amount and the available denominations in descending order. Apply a largest-
denomination-first rule and display the number of notes of each denomination, or report that exact
payment is not possible. Sample input: amount=1300; denominations=[500,200,100]. Sample output: 2
notes of Rs. 500, 1 note of Rs. 200, 1 note of Rs. 100; total notes=4.
"""

balence = 0

def deposit(balence, amount): # deposit function to add amount to balence
    balence += amount
    return balence
   
def display_menu():
     print("1.check Bank Balence \n2.Add amount \n3.Withdrw Money\n4.Exit") # display menu function to display the options
     choice = int(input("enter your choice : "))
     return choice

def balance_check(balence): #check balence function to display the current balence
    print(f"Your account balance is => {balence}")

def withdraw(balence, withdraw_amount): #withdraw function to withdraw the amount from balence
    original_amount = withdraw_amount
    cash = [500,200,100] # available denominations
    notes = {}
    for note in cash:
        if withdraw_amount >= note:
            notes[note] = withdraw_amount // note
            withdraw_amount = withdraw_amount % note
    if withdraw_amount > 0:
        print("Exact payment is not possible with the available denominations.")
    else:
        balence -= original_amount
        print("Dispensed notes:")
        for note, count in notes.items():
            print(f"{count} notes of Rs. {note}")
        print(f"Total notes = {sum(notes.values())}")
    return balence

while True:
    choice = display_menu()
    if choice == 1:
        balance_check(balence)

    if choice == 2:
        amount = int(input("Enter amount to deposit: "))
        balence = deposit(balence, amount)
        print("Amount added successfully")


    if choice == 3:
        withdraw_amount = int(input("Enter amount to withdraw: "))
        if withdraw_amount > balence:
            print("Insufficient balance. Please add funds to your account.")
        else:
            balence = withdraw(balence, withdraw_amount)
            print(f"Your new account balance is => {balence}")
        # print("Thank you for using our ATM service")
        # break

    if choice == 4 :
        print("Thank you for using our ATM service")
        break