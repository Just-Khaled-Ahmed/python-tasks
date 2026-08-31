import os 
import csv
class Stock_Management:
    
    def __init__(self, file_path):
        self.file_path = file_path
        if not os.path.exists(self.file_path): # If the file didn't exist , create it
            with open(self.file_path, 'w', newline = '') as file:
                writer = csv.writer(file)
                writer.writerow(['product_name','stock','base_price','price_with_30_percent'
                                 ,'sold','rest','profit'])
        else: # The file is already exist
            self.products = self.load_products()

    def load_products(self):  
        with open(self.file_path, 'r', newline = '') as file:
            reader = csv.DictReader(file)
            products = []
            for row in reader:
                try:                       
                    row['stock'] = int(row['stock'])
                    row['base_price'] = float(row['base_price'])
                    row['price_with_30_percent'] = float(row['price_with_30_percent'])
                    row['sold'] = int(row['sold'])
                    row['rest'] = int(row['rest'])
                    row['profit'] = float(row['profit'])
                    products.append(row)
                except ValueError:
                    print("please, check the values in your file (numbers)")  
        return products
    
    def display_products(self):
        print("\nAvailable products: ")
        for product in self.products:
            print(f"product: {product['product_name']} price per unit: {product['price_with_30_percent']-product['base_price']}")
            
    def shop_product(self):
        self.display_products()
        product_name = input("please, Enter the product Name you want to Buy: ")
        for product in self.products:
            if product['product_name'].lower() == product_name.lower():
                    try:   
                        quantity = int(input(f"please Enter the the quantity of {product_name}: "))
                        if quantity > product['rest']:
                            print(f"Sorry, Only {product['rest']} Item left in {product['product_name']}")
                        else:
                            product['sold'] += quantity 
                            product['rest'] -= quantity
                            profit_per_unit = product['price_with_30_percent'] - product['base_price']
                            product['profit'] += profit_per_unit*quantity  # product['sold']*profit_per_unit
                            print(f"You bought {quantity} of {product['product_name']}. Remaining is {product['rest']}")
                        return
                    except ValueError :
                        print("Invalid, Please Enter a valid Number")
        else:
            print("Product Not Found, Please choose Another product")
            
    def Save_and_Exit(self):
        with open(self.file_path, 'w', newline = '') as file:
            writer = csv.DictWriter(file,fieldnames=['product_name','stock','base_price'
                                                     ,'price_with_30_percent',
                                                     'sold','rest','profit'])
            writer.writeheader()
            writer.writerows(self.products)
            
    def Add_product(self):
        self.display_products()
        product_name = input("Please Enter the Product Name: ")
        for product in self.products:
            if product['product_name'].lower().strip() == product_name.lower().strip():
                print("Product already exist")
                return
        try:
            stock = int(input("Enter the Total Quantity: "))
            base_price = float(input("Enter the base price: "))
            price_with_30_percentage = base_price * 1.30
            new_product = {'product_name': product_name,
                'stock': stock,
                'base_price': base_price,
                'price_with_30_percent': price_with_30_percentage,
                'sold': 0,
                'rest': stock,
                'profit':0}
            self.products.append(new_product)
            print(f"Product {product_name} added successfully")
            return 
        except ValueError:
                print("Invalid, Please Enter a valid Number")
                
    def Remove_product(self):
        self.display_products()
        product_name = input("Enter the name of product to remove: ")
        for product in self.products:
            if product['product_name'].lower().strip() == product_name.lower().strip():
                self.products.remove(product)
                print(f"The product {product['product_name']} removed successfully")
                return
        print("Product Not Found.")
    
    def show_menu(self):
        while True:
            print("\n1. Shop For Products")
            print("2. Add Products")
            print("3. Remove Products")
            print("4. Save and Exit")
            
            choice = input("please, choose from options(1-4): ")
            if choice == "1" :
                self.shop_product()
#                 print("shop_product",self.products)
            elif choice == "2":
                self.Add_product()
                print("Add_product", self.products)
            elif choice == "3":
                self.Remove_product()
            elif choice == "4":
                print('Save_and_Exit', self.products)
                self.Save_and_Exit()
                print("Thank you for using Our system")
                break
            else:
                print("Invalid choice, Please Try Again")

if __name__ == "__main__":
    file_path = r"C:\Users\User\Desktop\AI\python\Stock_Products.csv"
    Stock_1 = Stock_Management(file_path)
    Stock_1.show_menu()