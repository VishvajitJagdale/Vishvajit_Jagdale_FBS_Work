# Pass - Neglect expected indented block error
for i in range(1,10):

  pass


#break - to terminate the loop
for i in range (1,5):
  if(i == 3):
    break
  print(i)


# continue - to stop the current iteration
for i in range (1,5):
  if(i==3):
    continue
  print(i)

#Else - will execute when loop executes successfully

for i in range(1,5):
  if(i==6):
    break
  print(i)

else:
  print("Else block is executed successfully")
