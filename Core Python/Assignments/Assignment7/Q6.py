for i in range(1,6):

  # for j in range(1,6-i):


  print('  '*(5-i),end =' ')

  num=1
  for j in range(1,i+1):
    print(num,end=' ')
    num +=1

  num=i-1
  for j in range(1,i):
    print(num,end=' ')
    num -= 1


  print()

#output

#          1 
#        1 2 1 
#      1 2 3 2 1 
#    1 2 3 4 3 2 1 
#  1 2 3 4 5 4 3 2 1