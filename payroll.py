# payroll program
def calculate_bouns(base_salary,preformance_rating):
    if preformance_rating==5:
        bouns=20
        base_salary*=(bouns/100)
    elif preformance_rating==3 or preformance_rating==4:
        bouns=10
        base_salary*=(bouns/100)
        return base_salary
    elif preformance_rating<3:
        bouns=0
        base_salary*=(bouns/100)
    else:
        print("Invalid rating")
    return base_salary
def calculate_tax(gross_salary):
    if gross_salary>7000:
        tax_percentage=0.15
    elif 3000<gross_salary<=7000:
        tax_percentage=0.10
    else:
        tax_percentage=0.0
    return gross_salary*tax_percentage
def main():
    Employee=input("Enter the employee name: ")
    Department=input("Enter the department name: ")
    base_salary=float(input("Enter the base salary: "))
    performance_rate=int(input("Enter the performance rate: "))
    bouns=calculate_bouns(base_salary,performance_rate)
    gross_salary=base_salary+bouns
    tax=calculate_tax(gross_salary)
    net_salary=gross_salary-tax
    print("****Profile summary****")
    print(f"name:{Employee}")
    print(f"department:{Department}")
    print(f"base salary:{base_salary}")
    print(f"performance rate:{performance_rate}")
    print(f"gross salary:{gross_salary}")
    print(f"tax:{tax}")
    print(f"net salary:{net_salary}")
if __name__ =="__main__":
    main()
    

        
