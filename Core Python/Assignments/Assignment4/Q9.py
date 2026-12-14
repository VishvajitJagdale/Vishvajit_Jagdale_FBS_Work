# WAP to print all numbers in a range divisible by a given number

num1 =int(input("enter the end of range:"))
num =int(input("enter the number you want to check the divisiblity against: "))

for i in range(1,num1+1):
  if(i%num==0):
    print(i)