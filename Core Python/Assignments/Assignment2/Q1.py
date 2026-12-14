#Convert the time entered in hh,min and sec into seconds.

hour=int(input("Enter the hours:"))
min = int(input('Enter the minutes:'))
sec =int(input('Enter the seconds:'))

HRSec= hour*3600

MinSec =min*60

Secsec = sec*1

Total_Seconds=HRSec+MinSec+Secsec


print(Total_Seconds)