# 4. Write a program to input all sides of a triangle and check whether triangle is valid or not. 

a = int(input("Enter the first side:"))
b = int(input("Enter the second side:"))
c = int(input("Enter the third side:"))

if(a+b >c and b+c >a and c+a >b):
  print("It is not a valid triangle")

else:
  print("It is not a valid Triangle")