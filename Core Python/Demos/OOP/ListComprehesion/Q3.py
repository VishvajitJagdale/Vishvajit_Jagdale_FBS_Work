li=[1,2,3,4,5,6,7]
# newList=[]

# for ele in li:
#   if ele%2==1:
#     newList.append(ele**2)

# print(newList)

newList=[ele**2 for ele in li if ele%2==1]

print(newList)
