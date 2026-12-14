# WAP check if a number is strong number or not

num = int(input("Enter number to check:"))
temp =num
sum=0

while(num>0):
    d=num%10
    num =num//10
    fact =1
    for i in range (1,d+1):
      fact *=i
    sum +=fact
    

if(sum==temp):
  print("Its a strong number")

else:
  print("it is not a strong number")


