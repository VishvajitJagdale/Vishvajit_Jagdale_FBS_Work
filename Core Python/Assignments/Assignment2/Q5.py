# WAP to calculate selling price of book based on cost price and discount.

cost_price =int(input('Enter cost price:'))
discount=int(input('Enter the discount amount:'))

selling_price=cost_price -cost_price*discount/100

print(selling_price)