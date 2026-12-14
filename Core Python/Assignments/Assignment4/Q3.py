# WAP to print sum of series until n

num = int(input("enter the number you want series of:"))

sum=0
for i in range(1,num+1):
  sum+=i
  
print(f"The final sum of series will be: {sum}")

