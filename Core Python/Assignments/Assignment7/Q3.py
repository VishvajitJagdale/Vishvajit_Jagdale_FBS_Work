for i in range(1,6):
  # for spaces
  num=i
  print(" "*(5-i),end=" ")

  # for increasing number
  for j in range(i,2*i):
    print(j,end =" ")
    num +=1

  # for decreasing number
  for j in range(2*i-2,i-1,-1):
    print(j,end=" ")

  print()

  #output

#       1 
#     2 3 2 
#    3 4 5 4 3 
#   4 5 6 7 6 5 4 
#  5 6 7 8 9 8 7 6 5 

  

