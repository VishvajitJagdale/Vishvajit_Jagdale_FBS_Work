# Accept no. of passengers from user and per ticket cost. Then accept age of each  passenger and then calculate total amount to ticket to travel for all of them based on  following condition :  a. Children below 12 = 30% discount  b. Senior citizen (above 59) = 50% discount  c. Others need to pay full.  

passengers=int(input("Enter the number of passengers:"))
ticket_price=int(input("Enter the ticketing price:"))
total_ticket_price=0

for i in range(1,passengers+1):
  passenger_age=int(input("enter the age of passenger:"))

  if(passenger_age<12):
    total_ticket_price +=ticket_price*0.7
    print("Children")

  elif(passenger_age>59):
    total_ticket_price += ticket_price*0.5
    print("Senior Citizen")

  else:
    total_ticket_price += ticket_price


print(total_ticket_price)


