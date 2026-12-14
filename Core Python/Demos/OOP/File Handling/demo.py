# f=open("abc.txt",'r')
# d=f.read()
# print(d)

# f=open("abcd.txt",'w')
# # d=f.write("Ab thodi der aur their jaa jalima...")
# f.writelines("We are from pune \n""I am from latur actually..")
# # print(d)

# f=open("abcd.txt",'a')
# f.write("\nI am a Indian Citizen")

# f=open("abcd.txt",'r')
# d=f.read()
# print(d)

try:
  with open ("abc.txt",'r') as f:
    print(f.read())

except Exception as e:
  print(e)

