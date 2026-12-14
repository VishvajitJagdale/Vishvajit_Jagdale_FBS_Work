for i in range(1,6):
  num =1
  #print(" "*(5-i),end =" ")
  for j in range(1,5*2):
    if(i+j == 6):
      print(num,end=" ")
      num+=1

    elif(j-i == 4):
      print(i,end=" ")

    elif( i==5 and j%2 != 0):
      print(num,end=" ")
      num +=1

    else:
      print(" ",end =' ')


  print()

  # output

#         1          
#       1   2       
#     1       3     
#   1           4   
# 1   2   3   4   5
