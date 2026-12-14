# WAP to print all odd number until n

num =int(input("enter the number till you want the odd numbers to print:"))

for i in range(1,num+1):
  if(i%2==1):
    print(i)