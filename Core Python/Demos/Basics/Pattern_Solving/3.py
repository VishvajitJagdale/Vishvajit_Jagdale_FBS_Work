
for i in range(1,6):
  num=5
  for j in range(1,7-i):
    if(i==1 or j==1):
      print(num,end="")
      num-=1

    elif(i+j==6):
      print("1",end ="")

    else:
      print("",end="")

  print()