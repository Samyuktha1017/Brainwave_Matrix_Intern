
# Simple ATM CLI in Python
balance = 1000.0
def show_menu():
    print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Exit")
while True:
    show_menu()
    c = input("Choose: ")
    if c == '1':
        print(f"Balance: {balance:.2f}")
    elif c == '2':
        x = float(input("Enter deposit: "))
        balance += x
        print("Deposited")
    elif c == '3':
        x = float(input("Enter withdraw: "))
        if x > balance: print("Insufficient funds")
        else:
            balance -= x
            print("Withdrawn")
    elif c == '4':
        break
    else:
        print("Invalid")
