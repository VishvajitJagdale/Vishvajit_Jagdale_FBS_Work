# b. N + N^2 + N^3+N^4 …..+N^N (here ^ means exponent) 

num =int(input("Enter your number:"))
sum=0
operand=0
for i in range(1,num+1):
  operand =num**i
  sum +=operand

print(sum)

