# Write a program of having n number of elements in the list and find out even
# and odd elements in that list and then create two separate lists which will have
# even elements and other will have odd elements.


li=[]

n= int(input("Enter how many ele you want in the list:"))

for i in range(n):
  ele= int(input("Enter the elements you wnat in the list:"))
  li.append(ele)
  
li1=[]
li2=[]


for i in li:
  if(i %2 ==0):
    li1.append(i)

  else:
    li2.append(i)

print(f" The original list {li}")
print(f"Ele whih are even {li1}")
print(f"Ele which are odd {li2}")
