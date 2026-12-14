# 4. Write a program to reverse the list.

li =[1,2,4,5,6,7,3,9,10]
start =0
size =len(li)-1
end =size

for i in range(0,size-1):
  if start == end:
    break
  else:
    li[start],li[end] =li[end],li[start]
    start +=1
    end   -=1
  

print(li)