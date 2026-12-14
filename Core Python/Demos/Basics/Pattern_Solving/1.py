

# for i in range (5,0,-1):
#   for j in range(i,0,-1):
#     print(j,end=" ")
#   print()

# a='A'
ascii_value = 65

for i in range(1,5):
  mychar = chr(ascii_value)
  for j in range (1,5):
    print(mychar,end=" ")
  ascii_value+=1 
  print()

  