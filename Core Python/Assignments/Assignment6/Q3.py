#patterns

for i in range(1,6):
  count=0
  for j in range(1,6):
    if(j<=i):
      print(chr(65+count),end=" ")
      count +=1

    else:
      print(" ",end=" ")

  print()

#output

# A         
# A B       
# A B C     
# A B C D   
# A B C D E