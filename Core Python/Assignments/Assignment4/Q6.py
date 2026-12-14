# WAP to check if a number is prime number or not

num = int(input("Enter the number you want to check:"))

if(num>1):
  for i in range(2,num):
    if(num%i==0):
      print("Its not a prime number!!")
      break

  else:
      print("Its a prime number")

else:
  print("Given number is invalid")


# num =int(input("enter your number:"))

# for i in range (2,num):
#   if(num%i==0):
#     print("its not an prime number")
#   break

# else:
#     print("Its an prime number")