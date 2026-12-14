def outerfun(a):
  print("I am in decorator")
  def innerfun(*ar):
    print('time started')
    a(*ar)
    print("time stopped")
  return innerfun

@outerfun
def login():
  print("i am in login")

@outerfun
def logout():
  print("I am in logout")

@outerfun
def add(a,b):
  print(a+b)

# res=outerfun(login)
# res()
login()
add(10,12)

  