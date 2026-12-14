# n=123
# sum=0
# reverse =0
# while(n>0):
#   d=n%10
#   n=n//10
#   sum +=d
#   reverse =reverse *10 +d

# print(sum)
# print(reverse)


n=123


def sumofdigits(n):
  if(n>0):
    d=n%10
    n=n//10
    return d+sumofdigits(n)

  else:
    return 0

sumofdigits(n)
print(sumofdigits(n))