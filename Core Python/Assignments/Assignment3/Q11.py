# 9. Input 5 subject marks from user and display grade(eg.First class,Second class ..)

sub1= int(input("Enter the sub1 marks:"))
sub2 =int(input("Enter the sub2 marks:"))
sub3 =int(input("Enter the sub3 marks:"))
sub4 =int(input("Enter the sub4 marks:"))
sub5 =int(input("Enter the sub5 marks:"))

result = ((sub1+sub2+sub3+sub4+sub5)/500)*100

if(result>75):
  print("Vishvajit passed with distiction")

elif(result>65):
  print("Vishvajit passed with first class")

elif(result>55):
  print("Vishvajit passed with second class")

elif(result>40):
  print("Vishvajit you have bearly passed.needs improvement!!")

else:
  Print("You failed Dum ass!!")
