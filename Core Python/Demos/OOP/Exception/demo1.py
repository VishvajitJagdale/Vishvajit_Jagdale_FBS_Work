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
  print("If their is no error or exception in your code then else bock will execute...")