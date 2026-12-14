# Accept two numbers from the user and one operator based on (+,-,*,/,%) these perform the desire operation


num1=int (input('Enter the first number'))
num2 = int(input('Enter the second number'))

operator=input('Enter the operator with you want to perform the operation:')

if(operator == "+"):
  result = num1 +num2
  print(result)

elif(operator == "-"):
  result =num1 -num2
  print(result)

elif(operator == "*"):
  result = num1 *num2
  print(result)

elif(operator == "/"):
  result=num1/ num2
  print(result)

elif(operator == "%"):
  result= num1 %num2
  print(result)

else:
  print("invalid operator !!")