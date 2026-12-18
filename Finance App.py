from datetime import datetime

class Account:
    def __init__(self, balance, transaction_list):
        self.balance = balance
        self.transaction_list = transaction_list
        self.tempSum = 0

    def add_money(self, amount):
        self.balance += amount
        self.transaction_list.append(Transaction(amount, 1))

    def remove_money(self, amount):
        self.balance -= amount
        self.transaction_list.append(Transaction(amount, 0))

    def displayTransactionHistory(self):
        for item in self.transaction_list:
            if item.sign == 1:
                print(f"+£{item.amount}   {item.date}")
            else:
                print(f"-£{item.amount}   {item.date}")

    def incomeTransactionHistory(self):
        tempSum = 0
        for item in self.transaction_list:
            if item.sign == 1:
                tempSum += item.amount

        return tempSum

    def displayIncomeTransactionHistory(self):
        tempSum = 0
        for item in self.transaction_list:
            if item.sign == 1:
                tempSum += item.amount
                print(f"£{item.amount}")

        print(f"Total income of £{tempSum}")
        
    def expenseTransactionHistory(self):
        tempSum = 0
        for item in self.transaction_list:
            if item.sign == 0:
                tempSum += item.amount

        return tempSum

    def displayExpenseTransactionHistory(self):
        tempSum = 0
        for item in self.transaction_list:
            if item.sign == 0:
                tempSum += item.amount
                print(f"£{item.amount}")

        print(f"Total expenses of £{tempSum}")

    def display_balance(self):
        return self.balance

class Transaction:
    def __init__(self, amount, sign):
        self.amount = amount
        self.sign = sign
        self.date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

#Main loop

def main() -> None:
    running = True
    repeatedIncorrectInput = 0
    incomeValue = int
    expenseValue = int
    profile = Account(0, [])

    while running:
        print('''\n1. Add an income
2. Add an expense
3. View previous transactions
4. View current balance
5. View total income
6. View total expenses
7. Exit loop
''')
        option = input(": ")
        print("")

        if option == "1": # Add an income
            repeatedIncorrectInput = 0
            print("You selected Add an income. \nEnter the income to add below. \nEnter 0 to return to the previous page.")  

            while True:
                    incomeValue = input("£").strip()
                    if countDecimal(incomeValue) > 2:
                        print("No more than 2 decimal places are allowed.")
                        continue
                    
                    try:
                        incomeValue = float(incomeValue)
                    except ValueError:
                        print("Not a valid input. Try and follow the format of xx.xx")
                        continue

                    if incomeValue < 0:
                        print("Please only enter positive numbers.")
                        continue

                    break

            if incomeValue != 0:
                profile.add_money(incomeValue)

        elif option == "2": # Add an expense
            repeatedIncorrectInput = 0
            print("\nYou selected Add an expense. \nEnter the expense below. \nEnter 0 to return to the previous page.")  

            while True:
                    expenseValue = input("£").strip()
                    if countDecimal(expenseValue) > 2:
                        print("No more than 2 decimal places are allowed.")
                        continue
                    
                    try:
                        expenseValue = float(expenseValue)
                    except ValueError:
                        print("Not a valid input. Try and follow the format of xx.xx")
                        continue

                    if expenseValue < 0:
                        print("Please only enter positive numbers.")
                        continue

                    break

            if expenseValue != 0:
                profile.remove_money(expenseValue)
        
        elif option == "3": # View previous transactions
            repeatedIncorrectInput = 0

            profile.displayTransactionHistory()
                        

        elif option == "4": # View current balance
            repeatedIncorrectInput = 0

            print(f"Current balance: £{profile.display_balance()}")
        
        elif option == "5": # View total income
            repeatedIncorrectInput = 0
            profile.displayIncomeTransactionHistory()

        elif option == "6": # View total expenses
            repeatedIncorrectInput = 0
            profile.displayExpenseTransactionHistory()

        elif option == "7": # Terminate program
            running = False

        else:
            repeatedIncorrectInput += 1

            if repeatedIncorrectInput == 5:
                print("The program will automatically terminate due to too many incorrect inputs.")
                running = False

            print("Please enter a value 1-7")

def countDecimal(s: str) -> int: # Returns the amount of decimals in a string.

    if "." in s:
        return len(s.split(".")[1])
    return 0

if __name__ == "__main__":
    main()
