# 10. Write a program to check if entered year is a leap year or not.


def leap_year(n):
  if(n%400 ==0 or n%4 ==0 or n%100 ==0):
    print("Its a leap year")
    return True
  else:
    print("Its a not leap year!!")
    return False

n=int(input("Enter your year number:"))
print(leap_year(n))