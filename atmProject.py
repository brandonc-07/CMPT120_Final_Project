username ="user100" #Hard code the username
password = "Money123" #Hard code the password
balance=0 #Initialize Balance
correctLoginInfo=False #Boolean for the correct login info

while correctLoginInfo == False: #Checks if the login info is true or false
    inputUsername = input("Enter your username: ")
    inputPassword = input("Enter your password: ")
    if inputUsername == username and inputPassword == password: #Checks to see if the username and password match the record
        correctLoginInfo = True
        print("Welcome " + inputUsername)
    else:
        print("Wrong username or password")
userOption=9 #Initialized the userOption
while userOption!=0: #While the user doesn't exit the program
    print("1. Current Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("0. Exit")
    userOption=int(input("Enter your choice: "))
    if userOption==1:
        print("Current Balance: " + str(balance)) #Prints the current balance
    elif userOption==2:
        moneyDeposit=int(input("Enter the amount to deposit: "))
        if balance+moneyDeposit > 0: #Checks to make sure that the user doesn't deposit a negative amount
            balance+=moneyDeposit
        else:
            print("Enter a positive amount.")
    elif userOption==3:
        moneyWithdraw=int(input("Enter the amount to withdraw: "))
        if moneyWithdraw >balance: #Checks to make sure that the user doesn't withdraw more than the balance
            print("Not enough funds.")
        elif moneyWithdraw<=0: #Checks if the user tries to withdraw a negative amount
            print("Enter a positive number.")
        else:
            balance-=moneyWithdraw #Withdraws the money
    elif userOption==0:
        print("Exiting...")
    else:
        print("Enter a valid option.")