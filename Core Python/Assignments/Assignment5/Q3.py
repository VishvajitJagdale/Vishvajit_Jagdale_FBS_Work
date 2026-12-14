# Write a program to print first n prime numbers.  

num =int(input("Enter your number:"))
for i in range(2,num):
  if(num%i==0):
    continue

else:
  print(i)
    # continue
    



