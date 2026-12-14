#calculate simple intrest using lambda function

simple_intrest=lambda principle,intrest_rate,time : (principle*intrest_rate*time)/100

res =simple_intrest(10000,12,2)
print(res)