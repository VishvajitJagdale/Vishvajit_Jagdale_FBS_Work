# 2. Python Program to Remove the nth Index Character from a Non-Empty
#    String

s=input("Enter the string=")

n=int(input("Enter the index you want to remove="))

newword=s[:n]+s[n+1:]

print(newword)

