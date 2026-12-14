# 8. Write a program to create a duplicate of an existing list. It should not point to
# same list.


li1=[23,5,3,66,86,44,220]

li2=[]

for i in li1:
  li2.append(i)

# li2.append(57)

# print(li1 is li2)

print(li2)