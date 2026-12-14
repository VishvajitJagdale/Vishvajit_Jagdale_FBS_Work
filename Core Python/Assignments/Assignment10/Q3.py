# 3. Write a program to find the second largest element in the list.

li =[23,45,12,55,6,78,44,99]
most =li[0]
sec =0

for i in range(1,len(li)):
  if (li[i]>most):
    sec =most
    most =li[i]

  elif(sec >li[i]):
    sec =li[i]

print(most)
print(sec)