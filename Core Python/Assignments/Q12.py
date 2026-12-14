# 12. Write a program to create three lists of numbers, their squares
# and cubes

li=[1,2,3,5,6,8,9,10]
squares=[]
cubes=[]

for i in li:
  squares.append(i*i)
  cubes.append(i*i*i)

print(li)
print(squares)
print(cubes)
