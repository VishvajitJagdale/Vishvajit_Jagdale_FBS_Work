# Find the sum of three-digit number.

number=int(input('Enter the input value:'))

d1=number%10
number=number//10

d2=number%10
number=number//10

d3=number%10
number=number//10

sum = d1+d2+d3

print(sum)

