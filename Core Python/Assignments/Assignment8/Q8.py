# 8. Write a program find reverse of a number

def reverse_series(n):
  reverse=0
  while(n>0):
    d1 =n%10
    reverse = (10 * reverse) + d1
    n=n//10

  return reverse

  

n=int(input("Enter your number:"))
print(reverse_series(n))

