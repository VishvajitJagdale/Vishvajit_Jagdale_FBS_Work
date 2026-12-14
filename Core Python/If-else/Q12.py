# Calculating total salary based on basic.If base 5000 da, ta and hra will be 10%, 20% and 25% respectively otherwise da, ta and hra will be 15% 25% and 30% respectively.

base_salary =int(input("Enter you basic salary:"))

if(base_salary <=5000):
  DA=base_salary*0.1

  TA=base_salary*0.2

  HRA=base_salary*0.25



else:
  DA=base_salary*0.15

  TA=base_salary*0.25

  HRA=base_salary*0.30


total_salary=base_salary+DA+TA+HRA
print(f"your total salary will be: {total_salary}")
