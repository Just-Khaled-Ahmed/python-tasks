print("Welcome to the shop")
Menu={"Mouse":100,"Hat":50,"Umbrella":80,"Key board":450}
total_price=0
final_price=0
discount=0
isRunning=True
for key,value in Menu.items():
    print(f"{key:10} : {value}L.E")

while isRunning:
    item=input("choose the items you want to buy q to quit : ").capitalize()
    if Menu.get(item) is not None:
        total_price+=Menu[item]
    elif item=="Q":
        isRunning=False
    else:
        print("item not found")
print(f"Your price is {total_price}L.E" )
if 0<total_price<100:
    final_price=total_price
    print(f"No discount your discount is {discount}% your final price is {final_price}L.E")
elif 100<=total_price<500:
    discount=10
    final_price=total_price-(total_price*(discount/100))
    print(f"There's a discount {discount}% your final price is {final_price}L.E")
elif total_price>=500:
    discount=20
    final_price=total_price-(total_price*(discount/100))
    print(f"There's a discount {discount}% your final price is {final_price}L.E")
else:
    print("You bought no items")





    


