#patterns

num=1
for i in range(1,5):
  for j in range(1,5):
    if(j<=i):
      print(num,end=" ")
      num +=1
    else:
      print(" ",end=" ")

  print()

  #output

# 1       
# 2 3     
# 4 5 6   
# 7 8 9 10 