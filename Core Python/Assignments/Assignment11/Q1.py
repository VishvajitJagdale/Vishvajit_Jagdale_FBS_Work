# 1. Python Program to Put Even and Odd elements of a List into two Different
# Lists

li=[1,2,34,5,6,3,8,5]

even=[]
odd=[]

for i in li:
  if(i%2 ==0):
    even.append(i)

  else:
    odd.append(i)

print(even)
print(odd)