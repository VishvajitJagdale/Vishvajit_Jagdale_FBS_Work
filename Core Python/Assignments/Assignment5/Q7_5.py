# Find the sum of a geometric series from 1 to n where the common ratio is 2. 

num=int(input("Enter the number:"))
sum=1

for i in range(1,num+1):
  sum +=2**i

print(sum)