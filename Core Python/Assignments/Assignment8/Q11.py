# 11. WAP to check if a given number is Armstrong number or not. For
# each task create separate functions.


def count_func(n):
  temp=n
  count=0
  while(n>0):
    d=n%10
    count +=1
    n = n//10

  return count



def armstrong_num(n):
  temp =n
  armstrong=0
  while(n>0):
    d=n%10
    armstrong +=d**count_func(temp)
    n = n//10

  return armstrong




n=int(input("Enter your number:"))
# print(armstrong_num(n))
if(n ==armstrong_num(n)):
  print(f" {n} a Armstrong number!!")

else:
  print(f"{n} not a Armstrong number.")




