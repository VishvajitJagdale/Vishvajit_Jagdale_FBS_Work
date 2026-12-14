class Book:
  def __init__(self,bid,name,price,author):
    self.bid=bid
    self.name=name
    self.price=price
    self.author=author

  def getbid(self):
    return self.bid

  def setbid(self,bid):
    self.bid=bid

  def getname(self):
    return self.name
  
  def setname(self,name):
    self.name=name

  def getprice(self):
    return self.price
  
  def setprice(self,price):
    self.price=price

  def getauthor(self):
    return self.author
  
  def setauthor(self,author):
    self.author=author

  
