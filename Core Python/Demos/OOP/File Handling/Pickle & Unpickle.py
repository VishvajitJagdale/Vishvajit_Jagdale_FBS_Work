import pickle
class Student:
  def __init__(self,sid,name):
    self.sid=sid
    self.name=name

  def getsid(self):
    return self.sid

  def setsid(self,sid):
    self.sid=sid

  def getname(self):
    return self.name

  def setname(self,name):
    self.name=name

  def display(self):
    print(f"Id={self.sid}    Name={self.name}")
    

  # def __str__(self):
  #   return f" {self.sid} ={self.name} "


s1=Student(1,"vishva")
s2=Student(2,"sai")
s3=Student(3,"sahil")
# print(s1)
# print(s2)
# print(s3)
# s1.display()


# f=open("xyz.txt","w")
# f.write(str(s1))
# f.write(str(s2))
# f.write(str(s3))


# f=open("xyz.dbt",'rb+')
# pickle.dump(s1,f)
# pickle.dump(s2,f)
# f.seek(0)
# # v=open("xyz.dbt",'rb+')
# d1=pickle.load(f)
# d2=pickle.load(f)
# f.seek(0)

# d1.display()

f=open("xyz.dbt","wb+")
li=[s1,s2,s3]

pickle.dump(li,f)
f.seek(0)
d=pickle.load(f)
for i in d:
  i.display()

