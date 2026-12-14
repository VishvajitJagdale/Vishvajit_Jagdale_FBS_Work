def bubble_sort(list):
  size =len(list)
  for i in range(1,size):
    for j in range(0,size-i):
      if(list[j]>list[j+1]):
        list[j],list[j+1] = list[j+1],list[j]
        print(list)

list = [34,66,86,99,63,96,98,66]
print("before sorting:",list)
bubble_sort(list)
print("After sortng:",list)
