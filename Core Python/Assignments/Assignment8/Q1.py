# 1. Write a program to calculate area of rectangle

def area_rectangle(length,breath):
  return length* breath

length=int(input("Enter the size of length:"))
breath=int(input("Enter the size of breath:"))

res=area_rectangle(length,breath)


print(f"Area of the rectangle will be :{res}")