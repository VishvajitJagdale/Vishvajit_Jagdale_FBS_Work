# 2. Write a program to find maximum and minimum element in a list.

li =[10,23,45,78,12,33,96,1,79]
most =li[0]
size =len(li)
least =li[0]

for i in range(1,size-1):
  if li[i]>most:
    most =li[i]

for i in range(1,size-1):
  if least>li[i]:
    least =li[i]

print(most)
print(least)
