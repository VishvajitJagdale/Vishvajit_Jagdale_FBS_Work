# Convert temp from Celsius to Fahrenheit. (C/5 = (F-32)/9)


temp=int(input('Enter temp to convert:'))
ftemp= int(input('Enter the ftemp to convert:'))

celsius =(ftemp-32)/9*5
fehrenheit=(temp*9)/5+32

print(celsius)
print(fehrenheit)