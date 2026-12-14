# Write a program to check whether a given year is a leap year

year = int(input("Enter year you want to check:"))

if(year %100 ==0 or year %400 ==0 or year %4 ==0):
  print("This is an leap year!!")

else:
  print("Its not an leap year!!")