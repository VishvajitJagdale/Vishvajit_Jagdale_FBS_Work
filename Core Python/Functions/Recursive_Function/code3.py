# n=5
# fact =1
# for i in range(1,n+1):
#   fact*=i

# print(fact)

n=5
fact =1
def factorial(n):
  if (n>=1):
    return n * factorial(n-1)

  else:
    return fact

# res=fact * factorial(n-1)
res=factorial(n)
print(res)