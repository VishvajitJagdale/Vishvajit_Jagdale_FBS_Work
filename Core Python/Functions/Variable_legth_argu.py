
#1. To pass multiple parameters to the function
#2. Mention 1 Asterisk before para name in funtion defination
#3. values are stored in tuple format
#4. Use FOR loop for iterate individually from tuple  

def add(*data):
  sum=0
  for val in data:
    sum +=val
  return sum

res= add(10,20,30,40,1,2,3,4,5,6,7,8,9)

print(res)