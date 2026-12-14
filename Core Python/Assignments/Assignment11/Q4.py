# 4. Python Program to Find the Second Largest Number in a List Using Bubble
# Sort

li=[2,4,14,6,32,9,55,7]

for i in range(1,len(li)):
  for j in range(0,len(li)-1):
    if(li[j] >li[j+1]):
      li[j],li[j+1] = li[j+1] ,li[j]

print(li)
mass =li[0]
smass =0

for i in range(0,len(li)):
  if(li[i]>mass):
    smass =mass
    mass =li[i]

  elif(li[i]>smass):
    smass =li[i]


print(smass)
