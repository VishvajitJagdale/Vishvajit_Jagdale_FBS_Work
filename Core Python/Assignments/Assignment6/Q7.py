for i in range (1,5):
  num =1
  for j in range(1,6-i):
    print(' ',end=" ")
  for j in range(1,i+1):
    if(i%2==0):
      print(" ",end=" ")
    else:
      print(num,end=' ')
      num +=1

  print()