
# to perform same task multiple times with different input
# to reduce the lines of code


def sq(n):
  return n * n

data = [1,2,3,4,5,6,7,8,9,10]

#Method 1

# res=list(map(sq,data))
# print(res)

#Method 2

res =list(map(lambda n:n * n ,data))
print(res)
