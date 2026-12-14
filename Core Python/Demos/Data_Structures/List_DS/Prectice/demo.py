def Selection_sort(list):
  size=len(list)
  for i in range(0,size-1):
    mid_ind=i
    for j in range(i+1,size):
      if (list[j] < list[mid_ind]):
        mid_ind=j

    list[i],list[mid_ind] = list[mid_ind],list[i]

list=[10,20,100,40,50,60,70,90]
print(list)
Selection_sort(list)
print("After Selection sort:",list)
