import pandas as pd
import datetime as dt
from tabulate import tabulate

total_amt=0
mini_statement=[]
now=dt.datetime.now()

# Function to handle deposit
def deposit(amount):
    global total_amt
    total_amt+=amount
    transaction_record={"Amount":amount,
          "Transaction":"Deposit",
            "Date":now.date(),
            "Time":now.time().strftime("%H:%M:%S"),
          "Transaction fee":0,
          "Transaction ID":("TXN"+str(len(mini_statement)+1)+str(int(amount)))
          }
    mini_statement.append(transaction_record)
    print(f"Deposited: {amount}")

# Function to handle withdrawal
def withdraw(amount):
    global total_amt
    if amount>total_amt:
        print("Insufficient balance")
    else:
        per=0.5/100*amount
        amount+=per
        total_amt-=amount
        transaction_record={"Amount":amount,
              "Transaction":"Withdraw",
              "Date":now.date(),
              "Time":now.time().strftime("%H:%M:%S"),
              "Transaction fee":per,
              "Transaction ID":("TXN"+str(len(mini_statement)+1)+str(int(per)))
              }
        mini_statement.append(transaction_record)
        print(f"Withdraw: {amount}")

# Function to check balance
def check_balance():
    print(f"Current balance: {total_amt}")

# Function to print mini statement
def print_mini_statement():
    if not mini_statement:
        print("No transactions yet.")
        return
    df=pd.DataFrame(mini_statement)
    print(tabulate(df, headers="keys", tablefmt="grid", showindex=True))

# Menu-driven interface
while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Print Mini Statement")
    print("5. Exit")
    
    choice=int(input("Enter your choice: "))
    
    if choice==1:
        amount=float(input("Enter amount to deposit: "))
        deposit(amount)
    elif choice==2:
        amount=float(input("Enter amount to withdraw: "))
        withdraw(amount)
    elif choice==3:
        check_balance()
    elif choice==4:
        print_mini_statement()
    elif choice==5:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")