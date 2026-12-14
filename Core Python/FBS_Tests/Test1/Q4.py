# 4. Write a program to print pattern
# 10101
# 01010
# 10101
# 01010
# 10101

num1=1
num2 =0

for i in range (1,6):
  for j in range(1,6):
    if(i%2 !=0):
      if(j%2 !=0):
        print(num1,end=" ")
      else:
        print(num2,end=" ")
    else:
      if(j%2 ==0):
        print(num1,end=' ')
      else:
        print(num2,end=" ")

  print()
