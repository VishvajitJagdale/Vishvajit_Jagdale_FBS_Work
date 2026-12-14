# # num1=int(input('Enter number 1:'))
# # num2=int(input('Enter number 2:'))

# # sum= num1+num2

# # print(f'additioin of{num1} and{num2} is {sum}')



# num =int(input("Enter the number you want to check:"))

# if(num>1):  
#   for i in range(2,num):  
#     if(num%i==0):                                
#       print("Its not a prime number")
#       break

#   else:
#     print("It is a prime number")

# else:
#   print(f"Its not a prime number : {num}")


#   num =int(input("Enter the number you want to check:"))

# if(num>1):  
#   for i in range(2,num//2+1):  
#     print(i)
#     if(num%i==0):                                
#       print("Its not a prime number")
#       break

#   else:
#     print("It is a prime number")

# else:
#   print(f"Its not a prime number : {num}")


number=int(input("Enter the number you want to check:"))

temp = number
sum =0

d1 = number%10
number = number//10

d2 = number%10
number = number//10

d3 =number%10
number =number//10

for i in range(1,d1+1):
  sum +=i

for i in range (1,d2+1):
  sum *=i

for i in range(1,d3+1):
  sum*=i

if(sum ==temp):
  print("Its a strong number")

else:
  print("Its not a strong number")



