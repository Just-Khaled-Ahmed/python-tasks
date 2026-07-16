accounts={}
def main_menu():
    print("1.Register")
    print("2.Login")
    print("3.Exit")

def Register():
        username=input("Enter your username: ")
        if username =="":
            print("username must not be empty")
            return
        if username in accounts:
            print("this username is already exist")
            return
                             #Kido
        password=input("Enter your password: ")
        if len(password)<6:
            print("the password must be more than 6 characters")
        accounts[username]={"password":password,"balance":0}
        print("register successful")
    #main_menu()
def login():
        username=input("Enter your username: ")
        password=input("Enter your password: ")
        if username not in accounts or accounts[username]["password"]!=password:
            print("username or password is incorrect")
            return
        else:
            print("Login successful")
            return bank_menu(username)
def check_balance(username):
    print(f"your balance: {accounts[username]["balance"]} ")
def deposite(username):
    amount=float(input("Enter an amount to deposit: "))
    if amount<=0:
        print("Invalid amount")
        return
    accounts[username]["balance"]+=amount
    print("Deposite successful")
def withdraw(username):
    amount=float(input("Enter amount withdraw:"))
    if amount<0:
        print("Invalid amount")
    elif amount>accounts[username]["balance"]:
        print("insufficient funds")
    else:
        accounts[username]["balance"]-=amount
        print("withdraw successful")
def transfer(username):
    amount=float(input("Enter amount to transfer: "))
    if amount > accounts[username]["balance"]:
        print("insufficient funds")
        return
    if amount<0:
        print("Invalid amount")
        return
    recipient_username=input("Enter recipient username: ")
    if recipient_username not in accounts:
        print("username not exist")
        return
    if recipient_username==username :
        print("can't transfer to yourself")
        return
    accounts[username]["balance"]-=amount
    accounts[recipient_username]["balance"]+=amount
def change_password(username):
    current_pw=input("Enter old password: ")
    if current_pw!=accounts[username]["password"]:
        print("Incorrect password")
        return
    new_pw=input("Enter new password: ")
    if len(new_pw)<6:
        print("the password must be more than 6 characters")
        return
    accounts[username]["password"]=new_pw
def bank_menu(username):
    while True:
        print("==== bank menu =====")
        print("1.check balance")
        print("2.deposite")
        print("3.withdraw")
        print("4.transfer")
        print("5.change password")
        print("6.logout")
        choice=input("Enter a choice: ")
        match choice:
            case "1":
                check_balance(username)
            case "2":
                deposite(username)
            case "3":
                withdraw(username)
            case "4":
                transfer(username)
            case "5":
                change_password(username)
            case "6":
                break
def main():
    while True:
        main_menu()
        choice=input("Enter your choice: ")
        match choice:
            case "1":
                Register()
            case "2":
                login()
            case "3":
                break
if __name__=="__main__":
    main()


    




        
        
