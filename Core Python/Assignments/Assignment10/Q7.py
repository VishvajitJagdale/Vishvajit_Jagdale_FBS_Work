# 7. Write a program to create a new list from existing list which contains cube of
# each number of list.

li1=[1,2,3,4,5,6,7,8,9]

li2=[]

for i in li1:
  li2.append(i*i*i)

print(li2)

