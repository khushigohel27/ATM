# Multi-user ATM system[OOP style].
class Account:
    def __init__(self,bal,acc_no,pin):
        self.bal = bal
        self.acc_no = acc_no
        self.pin = pin
        self.history = []

    def check_bal(self):
        return self.bal
    
    def deposit(self,amt):
        self.bal+=amt
        self.history.append(f"Deposited : {amt} | Balance : {self.bal}")
        print("Deposited:", amt)

    def withdraw(self,amt):
        if amt > self.bal:
            print("Insufficient funds")
            return False
        elif self.bal - amt < 1000:
            print("Minimum balance of 1000 must be maintained")
            return False
        else:
            self.bal -= amt
            self.history.append(f"Withdrew {amt} | Balance {self.bal}")
            print("Withdrawn:", amt)
            return True
    
    def show_history(self):
        if not self.history:
            print("No transactions yet")
        else:
            for t in self.history:
                print(t)
class ATM:
    def __init__(self, account):
        self.account = account

    def menu(self):
        while True:
            print("\n--- ATM MENU ---")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transaction History")
            print("5. Exit")

            choice = int(input("Enter your choice : "))
            if choice == 1:
                print("Balance:", self.account.check_bal())

            elif choice == 2:
                amt = int(input("Enter amount: "))
                self.account.deposit(amt)

            elif choice == 3:
                amt = int(input("Enter amount: "))
                success = self.account.withdraw(amt)
                if success:
                    print("Transaction completed!")

            elif choice == 4:
                self.account.show_history()

            elif choice == 5:
                print("Thank you for using ATM!")
                break
            else:
                print("Invalid choice!")
# Multi-user system logic:
accounts = {
    101: Account(2000,101,5252),
    102: Account(3000,102,9879),
    103: Account(6000,103,8980)
}
print("----- Welcome to ATM System -----")
acc_no = int(input("Enter your account number : "))
if acc_no in accounts:
    acc = accounts[acc_no]
    attempts = 3
    while attempts > 0:
        pin = int(input("Enter your pin : "))
        if pin == acc.pin:
            print("Login Successful!")
            atm = ATM(acc)
            atm.menu()
            break
        else:
            attempts -= 1
            print("Wrong PIN!")
            print("Attempts left:", attempts)

    if attempts == 0:
        print("Too many failed attempts , Account locked!")
else:
    print("Invalid Account Number!")
    