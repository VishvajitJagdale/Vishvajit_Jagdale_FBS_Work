# 9. Write a program to check if entered number is a palindrome or
# # not.

def pelindrome(n):
  original =n
  reverse=0
  while(n>0):
    d=n%10
    reverse= (10 * reverse) + d
    n=n//10

  if(original == reverse):
    print("Given number is pelindrom !!")
    return True

  else:
    print("Not a pelindrome number.")
    return False

n=int(input("Enter your number:"))
print(pelindrome(n))
