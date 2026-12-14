# WAP to print all intergers upto n that aren't divisible by 2 and 3.

num=int(input("Enter your number you want to check: "))

for i in range(1,num+1):
  if(i%2==0 or i%3==0):
    continue
  
  print(i)