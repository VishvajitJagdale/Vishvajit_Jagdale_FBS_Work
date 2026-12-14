# 4. Ask the user to enter marks.

# Then show the result based on these rules:

# om

# If marks are more than 75→ show "Distinction"
# If marks are more than 65 show "First Class"
# If marks are more than 55 show "Second Class"
# If marks are 40 or more show "Pass Class"
# If marks are less than 40 show "Fail"

marks=int(input("Enter your marks you achived in exam:"))

if(marks >75):
  print("Vishvajit you are passed with Distinction!!")

elif(marks >65):
  print("Vishvajit you are passed with First Class!!")

elif(marks >55):
  print("Vishvajit you are passed with second Class!!")

elif(marks >40):
  print("Vishvajit you are bearly passed. Needs improvement!!")

else:
  print("Sorry to inform that Your are Fail!!")
