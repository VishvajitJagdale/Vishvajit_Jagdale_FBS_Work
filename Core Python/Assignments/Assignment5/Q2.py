# Enter number of students from user. For those many students accept marks of 5  subject marks from user and calculate percentage. Display all percentage and  average percentage of students.

student =int(input("Enter no.of students you want to canculate:"))
All_percentage=0
avg_percentage=0
for i in range(1,student+1):
  sub1 =int(input("Enter subject one marks:"))
  sub2 =int(input("Enter subject second marks:"))
  sub3 =int(input("Enter subject third marks:"))
  sub4 =int(input("Enter subject four marks:"))
  sub5 =int(input("Enter subject fifth marks:"))

  percentage =(sub1+sub2+sub3+sub4+sub5)/5
  print(percentage)

All_percentage +=percentage
print(All_percentage)
avg_percentage=All_percentage/student
print(avg_percentage)



    
