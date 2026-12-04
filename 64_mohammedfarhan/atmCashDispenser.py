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

balance = 0
denominations = [500, 200, 100]  # available denominations in descending order

def deposit(balance, amount): # deposit function to add amount to balance
    balance += amount
    return balance
   
def display_menu():
     print("1.Check Bank Balance \n2.Add amount \n3.Withdraw Money\n4.Exit") # display menu function to display the options
     try:
         choice = int(input("Enter your choice : "))
     except ValueError:
         choice = 0 # invalid choice (letters or symbols entered)
     return choice

def balance_check(balance): #check balance function to display the current balance
    print(f"Your account balance is => {balance}")

def withdraw(balance, withdraw_amount, cash): #withdraw function to withdraw the amount from balance, cash = available denominations
    if withdraw_amount <= 0: # reject zero and negative amounts
        print("Amount must be greater than zero.")
        return balance
    original_amount = withdraw_amount
    notes = {}
    for note in cash: # largest denomination first
        if withdraw_amount >= note:
            notes[note] = withdraw_amount // note
            withdraw_amount = withdraw_amount % note
    if withdraw_amount > 0:
        print("Exact payment is not possible with the available denominations.")
    else:
        balance -= original_amount
        print("Dispensed notes:")
        for note, count in notes.items():
            print(f"{count} notes of Rs. {note}")
        print(f"Total notes = {sum(notes.values())}")
    return balance

while True:
    choice = display_menu()
    if choice == 1:
        balance_check(balance)

    if choice == 2:
        try:
            amount = int(input("Enter amount to deposit: "))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                balance = deposit(balance, amount)
                print("Amount added successfully")
        except ValueError:
            print("Invalid input. Enter a whole number.")

    if choice == 3:
        try:
            withdraw_amount = int(input("Enter amount to withdraw: "))
            if withdraw_amount > balance:
                print("Insufficient balance. Please add funds to your account.")
            else:
                balance = withdraw(balance, withdraw_amount, denominations)
                # print(f"Your new account balance is => {balance}")
        except ValueError:
            print("Invalid input. Enter a whole number.")
        # print("Thank you for using our ATM service")
        # break

    if choice == 4 :
        print("Thank you for using our ATM service")
        break

    if choice not in (1, 2, 3, 4):
        print("Invalid choice. Enter a number from 1 to 4.")