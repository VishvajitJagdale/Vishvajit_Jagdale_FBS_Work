import pickle
class Student:
  def __init__(self,sid,name,marks):
    self.sid=sid
    self.name=name
    self.marks=marks

  def getsid(self):
    return self.sid
  def setsid(self,sid):
    self.sid=sid

  def getname(self):
    return self.name
  def setname(self,name):
    self.name=name

  def getmarks(self):
    return self.marks
  def setmarks(self,marks):
    self.marks=marks

  def display(self):
    print(f"SID={self.sid} Name={self.name} Marks={self.marks}")

  def __str__(self):
    return f"SId={self.sid} Name={self.name} Marks={self.marks}"


s1=Student(1,"Vishvajit",88)
s2=Student(2,"sahil",79)
s3=Student(3,"sairaj",92)

# s1.display()

li=[s1,s2,s3]

size=len(li)

for i in range(1,size):
  for j in range(0,size-i):
    if (li[j].getmarks() >li[j+1].getmarks()):
      li[j],li[j+1]=li[j+1],li[j]

# for student in li:
#   student.display()


f=open("studet.dbt","wb+")
for i in li:
  pickle.dump(i,f)
f.seek(0)

for i in li:
  d=pickle.load(f)
  print(str(d))




