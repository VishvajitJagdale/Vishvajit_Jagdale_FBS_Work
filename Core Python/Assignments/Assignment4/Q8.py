# WAP to find which number are divisible by 7 and multiple of 5 in given range.

num = int(input("Enter your number you wanna check:"))

for i in range (1,num+1):
  if(i%7==0 or i%5 ==0):
    continue

  print(i)