#1.Write a program to calculate the percentage of student based on marks of any 5
# subjects.

# sub1 =int(input('Enter subject no.1 marks:'))
# sub2 =int(input('Enter subject no.2 marks:'))
# sub3 =int(input('Enter subject no.3 marks:'))
# sub4 =int(input('Enter subject no.4 marks:'))
# sub5 =int(input('Enter subject no.5 marks:'))

# percentage=((sub1+sub2+sub3+sub4+sub5)/500)*100

# print( 'percentage based on the best of 5 subject is:'+str(percentage) )




#2. Write a program to calculate area of rectangle based on length and breadth.

# length=int(input('Enter length of triangle:'))
# breadth=int(input('Enter breadth of triangle:'))

# Area=length *breadth


# print('the Area of triangle is:'+str(Area))


# 3.Program to find quotient and remainder of two numbers.

# num1 =int(input('Enter the Divident number:'))
# num2 =int(input('Enter the Divisor number:'))

# #Quotient finding

# Quotient =num1//num2

# #Rimender finding
# Rimender =num1%num2

# print(Quotient)
# print(Rimender)

#4. Write a program to enter P, T, R and calculate simple Interest.

# principle=int(input('Enter principle amount:'))
# time=int(input('Enter time to borrow money:'))
# intrest=int(input('Enter the intrest rate :'))

# simple_intrest=(principle*time*intrest)/100

# print(simple_intrest)

#5. Write a program to enter P, T, R and calculate Compound Interest.

# principle=int(input('Enter principle amount:'))
# time=int(input('Enter time to borrow money:'))
# intrest=int(input('Enter the intrest rate:'))

# Total_Amount =principle*(1+(intrest/100))**time

# Compund_intrest = Total_Amount-principle

# print(Compund_intrest)


# 6. Write a Program to input two angles from user and find third angle of the
# triangle.

# Ang1=int(input('Enter first angle of tringle:'))
# Ang2 =int(input('Enter second angle of tringle:'))

# Ang3=180-(Ang1+Ang2)

# print(Ang3)

#7. Program to Find the Roots of a Quadratic Equation

# a=int(input('Enter a value:'))
# b=int(input('Enter b value:'))
# c=int(input('Enter c value:'))

# D=b*b-4*a*c
# X1=(-b+(D**0.5))/2*a

# X2=(-b-(D**0.5))/2*a

# print(X1,X2)

# 8.Write a program to convert days into years, weeks and days.

# Total_Days=int(input('Enter days you want to convert into year,month,days:'))
# year=Total_Days//365
# yearday = Total_Days%365
# week =Total_Days//7
# weekdays =Total_Days%7






# print(week)
# print(weekdays)
# print(year)
# print(yearday)

#9. Write a program to enter base and height of a triangle and find its area.

# base=int(input('Enter base value:'))
# length=int(input('Enter length value'))

# Area= (1/2)*base*length

# print(Area)


#10. Write a program to calculate area of an equilateral triangle.


# side=int(input('Enter the side value of tringle:'))

# Area= (3**0.5)/4*(side*side)

# print(Area)


# 11.Find the area and circumference of circle.

# root=int(input('Enter the root of circle:'))

# area =3.14*root*root

# print(area)

# circumferance=2*3.14*root

# print(circumferance)


#12. Find the volume of sphere.


root=int(input('Enter root of sphere:'))

volume=(4/3)*3.14*(root**3)

print(volume)