
def linear_search(list,search_ele):
  for ind in range(0,len(list)):
    if(search_ele ==list[ind]):
      return ind

  else:
    return -1

list=[56, 23, 96, 78, 88, 55, 34]
ele =int(input("provide the element you want to search:"))
res= linear_search(list,ele)

if(res != -1):
  print(f"{ele} is present at index {res}")

else:
  print(f"{ele} is not present in the list")


# Time complexity (O):
#1. best case: O(1)
#2. worst case :O(n)
#3. avarage case: O(n)