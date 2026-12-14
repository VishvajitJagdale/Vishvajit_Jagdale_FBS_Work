# x - x2/3 + x3/5 - x4/7 + …. to n terms

x=int(input("Enter x value:"))
sum=0

for i in range(1,x+1):

  if(i%2==0):
    # sum -=((x**i)/(i*2-1))
    sum -=((x**i)/(i+(i-1)))

  else:
    # sum +=((x**i)/(i*2-1))
    sum +=((x**i)/(i+(i-1)))


print(sum)

