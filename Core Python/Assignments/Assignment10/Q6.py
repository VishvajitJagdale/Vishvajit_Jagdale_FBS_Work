# 6. Write a program to remove duplicates from the list.

li=[3,5,3,25,9,6,4,0,2,4,3]

Unique_li =[]

for i in li:
  if i not in Unique_li:
    Unique_li.append(i)

print(Unique_li)