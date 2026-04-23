from project1.Student_account import StudentAccount
from project1.Current_account import CurrentAccount
from project1.Saving_account import SavingAccount

name = input("Enter your name: ").strip()

while True:
    pin = input("Enter strong pin: ")
    if(pin.isalnum() and any(c.isalpha() for c in pin) and any(c.isdigit() for c in pin)):
        break
    else:
        print("Pin must contain letters and numbers")

sa = SavingAccount(name, pin)
ca = CurrentAccount(name, pin)
st = StudentAccount(name, pin)

while True:   # 🔴 OUTER LOOP (ACCOUNT MENU)

    print("\nEnter Account Type:")
    print("1. Saving Account")
    print("2. Current Account")
    print("3. Student Account")
    print("4. Exit")

    option = int(input("Enter option: "))

    match option:
        case 1:
            acc = sa
        case 2:
            acc = ca
        case 3:
            acc = st
        case 4:
            break
        case _:
            print("Invalid option")
            continue

    
    while True:
        print("\nWhat do you wish to do?")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Back to Account Menu")

        choice = int(input("Enter choice: "))

        match choice:
            case 1:
                amount = int(input("Enter amount to deposit: "))
                acc.credit(amount)

            case 2:
                amount = int(input("Enter amount to withdraw: "))
                acc.debit(amount)

            case 3:
                acc.print_bal

            case 4:
                break   

            case _:
                print("Invalid Choice!!!")
            
        