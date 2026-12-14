from abc import ABC,abstractmethod

class Vehical(ABC):
  def __init__(self,noofpersons):
    self.noofpersons=noofpersons

  @abstractmethod
  def calToll(self):
    pass

class TwoWheeler(Vehical):
    def __init__(self, noofpersons):
      super().__init__(noofpersons)

    def calToll(self):
      basic_toll=20
      extraCharges=0
      if self.noofpersons >2:
        extraCharges=(self.noofpersons-2)*10
      return basic_toll+extraCharges


class ThreeWheeler(Vehical):
  def __init__(self, noofpersons):
    super().__init__(noofpersons)

  def calToll(self):
    basic_toll=30
    extraCharges=0
    if self.noofpersons > 3:
      extraCharges=(self.noofpersons -3)*20
    return basic_toll + extraCharges


class FourWheeler(Vehical):
    def __init__(self, noofpersons):
      super().__init__(noofpersons)

    def calToll(self):
      basic_toll=40
      extraCharge=0
      if self.noofpersons >4:
        extraCharge=(self.noofpersons -4)*40

      return basic_toll + extraCharge

class HeavyVehical(Vehical):
  def __init__(self, noofpersons):
    super().__init__(noofpersons)

  def calToll(self):
    basic_toll=60
    extraCharge=0
    if self.noofpersons > 6:
      extraCharge = (self.noofpersons -6)*100
      
    return basic_toll + extraCharge


while True:
    print(f"ONLINE TOLL COLLECTION SYSTEM")
    print(f"1.Two wheeler")
    print(f"2.Three Wheeler")
    print(f"3.Four Wheeler")
    print(f"4.Heavy Vehical")
    print(f"5.Exit")

    ch=int(input("Enter your choice ="))
    

    if ch==5:
      print(f" Thank You Visit Again !!")
      break

    elif ch in [1,2,3,4]:
      try:
        noofpersons=int(input("Enter no. of persons are travelling = "))

      except ValueError:
        print("Please enter valid passengers..")
        continue

      if ch ==1:
        
        vehical=TwoWheeler(noofpersons)

      elif ch==2:
        vehical=ThreeWheeler(noofpersons)

      elif ch==3:
        vehical=FourWheeler(noofpersons)
      
      elif ch==4:
        vehical=HeavyVehical(noofpersons)
    

    else:
      print("Invalid credentials  ")
      continue

    # vehical=HeavyVehical(noofpersons)
    print(f"Total toll= {vehical.calToll()}")

    # Total_toll=vehical.calToll()
    
    # print(f"Total Toll Amount = ",Total_toll)
    
      

    
    

# vehical=TwoWheeler(3)
# Total_toll=vehical.calToll()
# print(Total_toll)


  

  