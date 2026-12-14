def selection_sort(list):
  size=len(list)
  for i in range(0,size-1):
    mid_ind =i
    for j in range(i+1,size):
      if(list[j] < list[mid_ind]):
        mid_ind =j

    list[i],list[mid_ind] =list[mid_ind],list[i]

list =[60,50,65,83,85,90]
selection_sort(list)
print("after selection sort:",list)