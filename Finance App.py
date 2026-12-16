#Take an income
#Take an expense
#View all transactions
#View the current balance
#View total income and expenses
#Exit application


#Main loop

def main() -> None:
    running = True
    repeatedIncorrectInput = 0
    incomeValue = int
    expenseValue = int
    balance = 0
    transactionsList = []
    incomeTransactions = []
    expenseTransactions = []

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
                balance = addIncome(incomeValue, balance, transactionsList, incomeTransactions)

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
                balance = addExpense(expenseValue, balance, transactionsList, expenseTransactions)
        
        elif option == "3": # View previous transactions
            repeatedIncorrectInput = 0

            if transactionsList:

                transactionListLength = len(transactionsList)
                printTransactions(transactionsList, transactionListLength)
                        

        elif option == "4": # View current balance
            repeatedIncorrectInput = 0
            print(f"Current balance: £{balance:.2f}")
        
        elif option == "5": # View total income
            repeatedIncorrectInput = 0
            if incomeTransactions:
                print(f"Total income of £{sum(incomeTransactions, start=0):.2f}")

        elif option == "6": # View total expenses
            repeatedIncorrectInput = 0
            if expenseTransactions:
                print(f"Total expense of £{sum(expenseTransactions, start=0):.2f}")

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

def addIncome(value: float, bal: float, transactions: list[str], income: list[float]) -> float: # Update balance, and previous transactions.
    
    transactionInput = "+" + str(value)
    transactions.append(transactionInput)
    income.append(value)
    return bal + value

def addExpense(value: float, bal: float, transactions: list[str], expense: list[float]) -> float: # Update balance, and previous transactions.
    
    transactionInput = "-" + str(value)
    transactions.append(transactionInput)
    expense.append(value)
    return bal - value

def printTransactions(transactions: list[str], length: int) -> None: # Prints the contents of the transaction list.

    print("The transactions that have been made so far:")

    for i in range(0, length):
        print(transactions[i])

if __name__ == "__main__":
    main()
