#10. Write a program to reverse three-digit number. 

number=int(input('Enter the value to reverse:'))

last_digit=number%10
number=number//10

Middle_digit=number%10
number=number//10

First_digit=number%10
number=number//10

reverse_number=last_digit*100+Middle_digit*10+First_digit


print("the reverse number is:",str(reverse_number))
