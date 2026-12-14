# WAP to print Armstrong number within a given range 

start_range=int(input("Enter the starting range number:"))
end_range=int(input("Enter the end range number:"))


for i in range(start_range,end_range+1):
  num=i
  temp=num
  count=0
  sum=0

  while(num>0):
    d=num%10
    num=num//10
    count +=1
  num=temp
  while(num>0):
    d=num%10
    num=num//10
    Number=d**count
    sum +=Number

  if(sum==temp):
    print(i)


