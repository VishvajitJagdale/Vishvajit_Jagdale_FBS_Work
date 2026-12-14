import sys
try:
  a=int(input("Enter the first number="))
  b=int(input("Enter the second number="))
  print("Division of A and B =",(a//b))

except ZeroDivisionError as z:
  print("Specialize Zero Division Error Exception",z)

except ValueError as v:
  print("Specialize value Error Exception",v)

except Exception as z:
  print("Generalize Exception",z)

else:
  print(" I ma in else block")

finally:
  print("finally block will ecxecute no matter their is execption in your code or not ")
  # but only in the case where we use import sys module and use ther sys.exit fun() then after that line nothing will executes..
  # It opts out the entire code from the system..
  sys.exit()
  print("i am vishvajit")