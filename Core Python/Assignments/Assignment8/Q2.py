# 2. Write a program to calculate area of circle

# Using normal function
def area_circle(radius):
  return 3.14 * radius**2

# radius=int(input("enter the radius"))
res=area_circle(5)
print(res)

#using lambda function
area_circle=lambda radius : 3.14*radius**2
res=area_circle(5)

print(res)