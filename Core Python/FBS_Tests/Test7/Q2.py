# 2. Write a Python program that takes a list of strings as input and
# returns a new list containing the uppercase versions of the strings
# using list comprehension.

li1=[]
no=int(input("enter how many string you want to add="))
# li1=[0]*no
for i in range(no):
  s=input("Enter the strings=")
  li1.append(s)

newlist=[s.upper() for s in li1]
  
  

print("Original List:",li1)
print("Newlist:",newlist)


