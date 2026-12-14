
# Without prameter 
# Without returning value 

def Addition():
  num1 =int(input("Enter number1:"))
  num2 =int(input("Enter number2:"))

  sum =num1 +num2

  print("Addition :",sum)

Addition()


# With parameter
# Without returning value

def Addition(num1 ,num2):

  sum =num1 +num2

  print("Addition :",sum)

x =int(input("Enter number1:"))
y =int(input("Enter number2:"))


Addition(x,y)


# Without Parameters
# With returning value

def Addition():
  num1 =int(input("Enter number1:"))
  num2 =int(input("Enter number2:"))

  sum =num1 +num2

  return sum

res = Addition()

print("Result : ",res)

