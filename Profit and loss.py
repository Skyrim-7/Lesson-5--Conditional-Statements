Costprice  = int(input("Enter your Cost price"))
Sellingprice = int(input("Enter your Selling price"))
if Costprice < Sellingprice :
    print(" You have gained profit of",Sellingprice-Costprice)
elif Costprice > Sellingprice :
    print("You have suffered a loss of",Costprice-Sellingprice)
else :
    print("You have not gained a profit nor have suffered a loss")
