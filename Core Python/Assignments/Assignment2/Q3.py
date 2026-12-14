#Convert distant given in feet and inches into meter and centimeter.

feet=int(input('Enter feet value:'))
inch =int(input('Enter inch value:'))

centimeter1 = feet*30
centimeter2=inch*2.54

total_centimeter = centimeter1+centimeter2

meter =total_centimeter//100

cent=total_centimeter%100

print(meter)
print(cent)

