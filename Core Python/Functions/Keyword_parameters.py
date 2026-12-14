#1. Why we use this -To negalect positional parameter concept
#2. Assign values to parameters in function call
#3. Name of para in function call and function defination should be same
#4.flow should be right to left  


def emp(id,name,sal,dept):
  return f"ID: {id}\nName:{name}\nSalary:{sal}\nDept:{dept}"

res=emp(id="ABC", sal=35000,dept="IT",id=101)
print(res)