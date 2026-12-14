# WAP tp check if given number is perfect number


num = int(input("Enter number you want to check: "))
temp=num
sum=0

for i in range(1,num):
  if(num%i==0):
    sum +=i

if(sum==temp):
  print("Its a perfect number")

else:
  print("Not a perfect number")