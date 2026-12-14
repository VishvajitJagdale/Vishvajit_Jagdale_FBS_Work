# 11. Write a program to print all numbers which are divisible by m and n in the
# list.

li =[12,34,55,63,9,55,20,10]
li1=[]

m=int(input("Enter your m number:"))
n=int(input("Enter your n number:"))


for i in li:
  if(i %m ==0 and i %n ==0):
    li1.append(i)

print(li1)

