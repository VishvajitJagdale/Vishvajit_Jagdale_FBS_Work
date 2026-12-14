# 10. Write a program to check if person is eligible to marry or not (male age >=21 and female age>=18)

gender=input("enter the persons gender(M/F):").upper()

age = int(input("enter age of person:"))

if(gender == "M"):
  if(age >21):
    print("Boy Eligible for marriage")

  else:
    print("Not Eligible for marriage")

else:
  if(age> 18):
    print("Girl is eligible for marriage")

  else:
    print("you are not eligible for marriage")