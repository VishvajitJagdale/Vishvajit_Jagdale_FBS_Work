# 3. Write a program to find sum of following series using functions :
# a. 1+ 2 + 3 + 4+..... + n
# b. 1!+ 2! + 3! + 4!+..... + n!
# # c. 1^1 + 2^2 + 3^3+ ...... n^n


# a. 1+ 2 + 3 + 4+..... + n

# def sum_series(n):
#   sum=0
#   for i in range(1,n+1):
#     sum +=i
#   return sum


# n=int(input("Enter the number:"))
# res =sum_series(n)
# print(res)

# b. 1!+ 2! + 3! + 4!+..... + n!

# def sum_series(n):
#   fact=1
#   sum=0
#   for i in range(1,n+1):
#     fact *=i
#     sum +=fact

#   return sum
# n=int(input("Enter your number:"))
# res =sum_series(n)
# print(res)

#c. 1^1 + 2^2 + 3^3+ ...... n^n

# def sum_series(n):
#   sum=0
#   for i in range(1,n+1):
#     sum +=i**i
#   return sum

# n=int(input("Enter your number:"))
# res=sum_series(n)
# print(res)

sum=0
# n=int(input("Enter your number:"))

sum_series= lambda n :n**n
res=sum_series(3)
print(res)


  

