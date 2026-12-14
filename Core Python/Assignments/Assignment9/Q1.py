# Write a program to find sum of following series using recursive functions:
# i. 1! + 2! + 3! + 4! +..... + n!

def factorial(n):
  if n == 0:
    return 1
  else:
    return n * factorial(n-1)

def sum_fact(n):
  if n == 0:
    return 0
  else:
    return factorial(n) + sum_fact(n-1)

n = int(input("Enter your input:"))
print(f"sum of series is {sum_fact(n)}")
