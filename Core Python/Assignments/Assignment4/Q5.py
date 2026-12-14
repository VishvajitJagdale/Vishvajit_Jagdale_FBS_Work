# WAP to print fibonacci series upto n

num =int(input("Enter a number which fibonacci series you want:"))

a=-1
b=1

for i in range(1,num+1):
  c=a+b
  print(c)
  a=b
  b=c