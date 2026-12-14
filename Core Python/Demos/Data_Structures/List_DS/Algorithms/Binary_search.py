def binary_search(list,search_ele):
  beg=0
  end=len(list)-1

  while(beg <=end):
    print("beg:",beg)
    print("end:",end)
    mid =(beg +end)//2
    print("mid:",mid)

    if(search_ele ==list[mid]):
      return mid
    
    elif(search_ele <list[mid]):
      end = mid-1

    elif(search_ele> list[mid]):
      beg = mid+1

  else:
    return -1

list =[10,20,30,40,50,60]
ele=int(input("Enter your element to search:"))
res=binary_search(list,ele)

if(res != -1):
  print(f"{ele} is present at index {res}")

else:
  print(f'{ele} is not present in the list')

  