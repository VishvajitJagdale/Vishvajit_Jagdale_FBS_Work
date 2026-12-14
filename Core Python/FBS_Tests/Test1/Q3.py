# 3. Write a program to accept basic salary of n emp. (n should be
# accepted from user). If basic salary is below 20000 then
# da=10%,ta=12% and hra=15% otherwise da=15%,ta=18% and
# hra=20%. Based on this calculate the total salary of each emp
# and also total salary of all emp.


n =int(input("Enter the number of employees:"))
total_salary=0

for i in range(1,n+1):
  Base_salary=int(input("Enter the salary of employee:"))

  if(Base_salary<20000):
    da =Base_salary*0.1
    ta =Base_salary*0.12
    hra =Base_salary*0.15
    emp_salary=Base_salary+da+ta+hra
    print(f" salary of emp is {emp_salary}")

    total_salary +=emp_salary

  else:
      da =Base_salary*0.15
      ta =Base_salary*0.18
      hra =Base_salary*0.20
      emp_salary=Base_salary+da+ta+hra
      print(f" salary of emp is {emp_salary}")
      
      total_salary +=emp_salary

print( f" Total salary of all emp will be :{total_salary}")

