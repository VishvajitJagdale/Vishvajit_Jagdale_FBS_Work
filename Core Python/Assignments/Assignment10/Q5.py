# 5. Accept a number from user and check if this element is present in the list or
# not. Also tell how many times it is present in the list.

li =[2,4,2,6,7,3,0,4,8]

search_ele =int(input("Enter your ele:"))
count =0

for i in range(0,len(li)):
  if search_ele ==li[i]:
    count +=1

print(f" {search_ele} is present in the list and it occures {count} times!!")
# print(count)
