# f=open("abcd.txt",'r+')
# f.write("Virat")
# print(f.read())
# # f.write("\n I am from Niwali")


# with open("abcd.txt",'w+') as f:
#   f.writelines(["I am from latur \nI am from Niwali"])
#   print(f.tell())
#   print(f.seek(0))
#   d=f.read()
#   print(d)

with open ("abcd.txt",'a+') as f:
  # print(f.read())
  print(f.tell())
  f.write("Vishvajit")
  print(f.tell())
  d=f.read()
  print(d)

