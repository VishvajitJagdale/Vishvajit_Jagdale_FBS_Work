# 3. Python Program to Sort the List According to the Second Element in Sublist

li=[[2, 1], [3, 2], [1, 5], [4, 8]]

for i in range(1,len(li)):
  for j in range(0,len(li)-1):
    if(li[0][1]> li[1][1]):
      li[0][1] ,li[1][1] =li[1][1] ,li[0][1]

print(li)