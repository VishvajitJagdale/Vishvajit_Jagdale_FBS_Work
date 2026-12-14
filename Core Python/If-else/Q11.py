# Write a program to check whether a given character is uppercase or lowercase

char = input("Enter the character you want to check:")

if(char >= "A" and char <= "Z"):
  print("This character belongs to Uppercase")

elif(char >="a" and char <="z"):
  print("This character belongs to Lowercase")

else:
  print("This is not a alphabet!!")