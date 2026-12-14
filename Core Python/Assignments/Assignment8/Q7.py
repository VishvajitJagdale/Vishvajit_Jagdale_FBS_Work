# 7. Write a program to find sum of digits of a number.

def sum_series(n):
  sum=0
  for i in range(1,n+1):
    sum +=i

  return sum

n=int(input("Enter youe number:"))
print(sum_series(n))

