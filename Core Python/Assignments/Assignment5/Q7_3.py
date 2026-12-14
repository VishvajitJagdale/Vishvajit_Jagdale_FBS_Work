#  S = a + a2 / 2 + a3 / 3 + …… + a10 / 10 


a =int(input("Enter your number:"))
sum=0
operand=0
for i in range(1,a+1):
  operand =a**i/i
  sum +=operand

print(sum)