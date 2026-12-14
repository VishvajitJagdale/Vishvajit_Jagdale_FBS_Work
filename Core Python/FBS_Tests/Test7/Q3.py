# 3. Write a Python program that generates a list of odd numbers from 1
# to 50 using list comprehension and filters out the even numbers

# li1=[]
# for i in range(51):
#   if i%2==1:
#     li1.append(i)

# newlist=[i%2==1 for i in li1 if i%2==0]

# print(li1)
# print(newlist)

newlist=[i for i in range(1,51) if i%2!=0]
print(newlist)
