list=[54,67,24,98,64,90,1]

max=list[0]
smax=0

for i in range(0,len(list)):
  if(list[i]>max):
    smax=max
    max =list[i]

  elif(list[i]>smax):
    smax=list[i]

print("Maximum number:",max)
print("Second maximum number:",smax)
print("VISHVAJIT")