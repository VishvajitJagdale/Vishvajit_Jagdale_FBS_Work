# Write a program to calculate profit or loss. 

cost_price =int(input("Enter the cost price:"))
selling_price =int(input("Enter selling price :"))

if(selling_price>cost_price):
  profit = selling_price - cost_price
  print(f"It is a profitable business: {profit} ")

elif(selling_price<cost_price):
  loss = cost_price - selling_price
  print(f"It is not a profitable business: {loss}")

else:
  print("the bussinese is going no where")