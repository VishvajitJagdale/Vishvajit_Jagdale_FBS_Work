number=int(input('Enter number you want to seperate:'))

d1=number%10
number=number//10

d2=number%10
number=number//10

d3=number%10
number=number//10


# d1=number%10
# num1=number//10

# d2=num1%10
# num2=num1//10

# d3=num2%10
# num3=num2//10


some_of_all=d1+d2+d3

print(some_of_all)