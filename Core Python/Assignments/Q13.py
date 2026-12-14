# 13 . Write a program to print list after removing even numbers.

li=[2,4,1,5,7,6,9,8]
li1=[]

for i in li:
  if(i%2 ==1):
    li1.append(i)


print(li1)