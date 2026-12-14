# WAP to calculate total salary of employee based on basic, da=10% of basic, 
# ta=12% of basic, hra=15% of basic.

basic_salary =int(input('Enter basic salary of employee:'))

t1=basic_salary*0.1

t2=basic_salary*0.12

t3=basic_salary*0.15

total_salary=basic_salary+t1+t2+t3

print(total_salary)