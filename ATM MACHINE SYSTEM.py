balance=1000.0

#code for check_balance
def check_balance():
    print(f"Your current balance is :\n{balance}")

#code for deposit
def deposit():
    global balance
    amount=float(input("Enter the Amount which you want to deposite\n"))
    if amount<0 and amount == 0:
        print("PLEASE ENTER CORRECT AMOUNT---------!")
    elif amount>0:
        balance=balance+amount
        print(f"Your amount {amount} deposited successfully")
        print(f"Transaction Successsful")
        print(f"Your current balance is:\n{balance}")
    else:
        pass

#code for withdrawl
def withdraw():
    global balance
    amount=float(input("Enter your withdrawal Amount\n"))
    if amount<=0:
        print("please Enter a correct Amount")
    elif amount>balance:
        print("Insufficient Amount")
    elif amount<=balance:
        balance=balance-amount
        print("Transaction Successful")
        print(f"your amount{amount} withdraw successfully")
        print(f"Your available balance is {balance}")
    else:
        print("Access Denied!!!!!!")


while True:
    user_id = ["abc1", "abc2", "abc3", "abc4", "abc5", "abc6", "abc7", "abc8", "abc9", "abc10"]
    password = "123@"
    user = input("Enter User_Id:\n")
    passw = input("Enter Password:\n")
    if user in user_id and password == passw:
        print("Login Successful")
        print("\nWelcome to ATM system")
        print("\n-------ATM MENU---------")
        print("\n 1.CHECK BALANCE")
        print("\n 2.DEPOSITE")
        print("\n 3.WITHDRAWAL")
        print("\n 4.QUIT")
        choice=int(input("Enter your choice (1-4):\n"))
        if choice==1:
          check_balance()
        elif choice==2:
          deposit()
        elif choice==3:
          withdraw()
        elif choice==4:
          break
        else:
         print("Invalid Choice\nPlease enter a valid Choice !!!")
    else:
       print("Enter a valid User_id or Password")






