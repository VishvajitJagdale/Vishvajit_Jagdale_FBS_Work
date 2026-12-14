# 10. Write a program to remove all occurrences of a given element in the list.

li=[2,3,4,2,6,8,2]
li1 =[]

n=int(input("Enter number you want to check:"))

for i in (li):
  if(i != n):
    li1.append(i)
    

print(li1)
