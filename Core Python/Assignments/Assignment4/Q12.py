# WAP to check if giiven number is Armstrong number or not 

num = int(input("Enter number to check:"))
temp =num
sum=0

# while(num>0):
#     d=num%10
#     num =num//10
#     cube =1    
#     for i in range (1,d+1):
#       cube =i*i*i   # armstrong number madhe digit cha cube karun tyachi sum kartat aani sum == original value aali tr to armstrong number otherwise nahi..
#     sum +=cube
power=0
count =0
while(num>0):
  d=num%10
  count +=1
  num =num//10

num = temp
while(num>0):
    d=num%10
    power=d**count
    num=num//10

    sum +=power

if(sum==temp ):
  print("Its a armstrong number")

else:
  print("Its not a armstrong number")

    


