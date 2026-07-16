PIN=1234
balance=5000.00
pw=int(input("Enter the PIN : "))
if pw==PIN:
    print("1.checkBalance")
    print("2.withdraw")
    choice=input("Choose an option: ")
    if choice=="1":
        print(f"Your current balance is {balance:.2f}")
    elif choice=="2":
        amount=float(input("Enter the amount you want to withdraw: "))
        if amount>balance:
            print("insufficient funds")
        elif amount<0:
            print("the amount of withdraw must be positive")
        elif amount==0:
            print("You can not withdraw zero value")
        else:
            balance-=amount
            print("The amount is withdrawed")
            print(f"Your current balance is {balance:.2f}")
else:
    print("incorrect PIN")

