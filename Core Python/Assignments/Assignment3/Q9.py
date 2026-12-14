# 12. Write a program to check if given 3 digit number is a palindrome or not.

Original_number = int(input("Enter the number you want to check: "))

number =Original_number

d1=number%10
number = number//10

d2 = number %10
number = number//10

d3 = number%10
number = number//10

reverse_number=d3*100 + d2*10 +d3

if(Original_number == reverse_number):
  print("Number is Pelindrome number!!")

else:
  print("This is not a pelindrome number!!")

