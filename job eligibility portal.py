skills=input("Do you master python? (Y/N) : ").lower()
experience=int(input("How much years of experience: "))
certificate=input("Do you have certificate form bootcamp/cs (Y/N)?: ").lower()
if skills=="y" and experience>=2 and certificate=="y":
    print("Congratulations! you are accepted to the next stage")
else:
    print("Sorry! your current qualifications do not match the requirements for this position ")
    