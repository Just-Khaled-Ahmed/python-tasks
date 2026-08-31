# shopping cart program
foods=[]
prices=[]
total=0
while True:
    food=input("Enter food u like to buy (q to quit): ")
    if food.lower()=="q":
        break
    else:
        price=float(input(f"Enter the price of ${food}"))
        foods.append(food)
        prices.append(price)
print(foods,end=" ")
for price in prices:
    total+=price
print()
print(f"the total price is ${total}")
