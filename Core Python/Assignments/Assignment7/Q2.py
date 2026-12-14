for i in range(1,6):
  num=1
  for j in range(1,6):
    if(i==5 ):
      print(num,end=" ")
      num +=1
    elif(j==1):
      print(num,end =" ")

    elif( j==i):
      print(i ,end=" ")

    else:
      print(" ",end=" ")

  print()

  #output

# 1         
# 1 2       
# 1   3     
# 1     4   
# 1 2 3 4 5 