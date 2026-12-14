# 1.
# a=10
# b=20

# print(a+b)

# 2.
# a="Vishvajit"
# b="Jagdale"

# print(a+b)


# 3.
# li1=[1,2,3,4]
# li2=[5,6,7,8]

# print(li1 +li2)



class Time:
  def __init__(self,hr,min,sec):
    self.hr=hr
    self.min=min
    self.sec=sec

# Operator Conversion
  def __add__(self, other):
    tsec=self.sec +other.sec
    cmin=tsec//60
    tsec=tsec%60

    tmin=self.min +other.min +cmin
    chr=tmin//60
    tmin=tmin%60

    thr=self.hr +other.hr +chr

    t=Time(thr,tmin,tsec)
    return t


# Operator Overloading
  # def __add__(self, other):
  #   thr=self.hr+other.hr
  #   tmin =self.min +other.min
  #   tsec= self.sec + other.sec
  #   t=time(thr ,tmin, tsec)
  #   return t   

  def __str__(self):
    return f"{self.hr}:{self.min}:{self.sec}"

t1=Time(12,55,34)
t2=Time(3,45,64)
t3=t1+t2
print(t3)
