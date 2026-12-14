# 6. Write a program to find print the following Fibonacci series using
# functions:
# 1 1 2 3 5 8 n terms

# 1. method using reguular function
# def fibboo_series(n):
#   a= -1
#   b=  1
#   for i in range(0,n):
#     c=a+b
#     print(c)
#     a=b
#     b=c
  

# n=int(input("Enter your number:"))
# fibboo_series(n)

def fibbo_series(n):
  a=1
  b=1
  for i in range(1,n+1):
    print(a)
    a,b = b,a + b     #pythons inbuild swapping method like if x,y =y,x will swap the values with each other
    

n=int(input("Enter your number:"))
fibbo_series(n)

