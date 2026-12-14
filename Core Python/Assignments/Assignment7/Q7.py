for i in range(1,6):
  num=1
  for j in range(1,i):
    print(num,end=' ')
    num +=1

  for j in range(1,2*(5-i)+1):
    print(' ',end=' ')

  num=i-1

  for j in range(1,i):
    print(num,end =' ')
    num -=1

  for j in range(1,6):
    if(i==5):
      print(num,end =' ')

  print()


# 1                 1 
# 1 2             2 1 
# 1 2 3         3 2 1 
# 1 2 3 4     4 3 2 1 
# 1 2 3 4 5 5 4 3 2 1 
