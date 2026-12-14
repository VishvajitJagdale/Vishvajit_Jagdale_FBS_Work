n=123
reverse=0

def reversedigit(n):
  if(n>0):
    d=n%10
    n=n//10
    reverse =d*100 + reversedigit(n)
    return

  else:
    return 0

res=reverse
reversedigit(n)
print(reversedigit(n))
print(res)