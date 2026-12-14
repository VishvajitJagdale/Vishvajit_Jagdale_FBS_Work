number = int(input("Enter the number you want to check:"))

temp=number
sum=0

while(number>0):
  d =number%10
  number=number//10

# print(d)

  fact =1
  for i in range(1,d+1):
    fact *=i
    #print(fact)

  sum +=fact

if(sum ==temp):
  print("its an strong number")

else:
  print("Its not a strong number")