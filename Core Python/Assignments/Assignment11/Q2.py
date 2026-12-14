# 2. Python Program to Merge Two Lists and Sort it

li=[1,2,3,4,9,6,7,8]
li1=[12,11,13,14,15]
mass =li[0]

for i in li1:
  li.append(i)

# print(f" the mearge list {li}")

for i in range(1,len(li)):
  for j in range(0,len(li)-1):
    if(li[j]>li[j+1]):
      li[j],li[j+1] =li[j+1], li[j]
  

print(li)

