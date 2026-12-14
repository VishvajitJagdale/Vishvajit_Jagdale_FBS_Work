#pattern

for i in range (1,6):
  num=1
  for j in range(1,6-i):
    print(" ",end=" ")

  for j in range (1,i+1):
    print(num,end=" ")
    num +=1

  for j in range(1,i):
    print(num,end =" ")
    num +=1

  print()

#output

#         1 
#       1 2 3 
#     1 2 3 4 5 
#   1 2 3 4 5 6 7 
# 1 2 3 4 5 6 7 8 9 