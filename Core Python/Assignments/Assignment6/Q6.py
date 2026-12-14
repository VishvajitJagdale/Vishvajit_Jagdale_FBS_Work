#patterns

for i in range(1,6):
  count = 0

  for j in range(1,6-i):
    print(" ",end=" ")

  for j in range(1,i+1):
    print(chr(65+count),end =" ")
    count +=1

  for j in range(1,i):
    print(chr(65+count),end =" ")
    count +=1

  print()

#output

#         A 
#       A B C 
#     A B C D E 
#   A B C D E F G 
# A B C D E F G H I 