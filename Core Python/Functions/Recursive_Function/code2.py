def sumofseries(n):
  if(n>=0):
    return n+sumofseries(n-1)
  else:
    return 0

n=5
res=sumofseries(n)
print(res)