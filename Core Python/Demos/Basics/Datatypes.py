#int 
var = 10

#float 
var =3.14


#Complex 
var =10 + 5j      #real + imaginary


print(type(var))

#Text

#1. String

var ='FirstBit Solutions'
var = "FirstBit Solutions"

var =''' This is the first line.
This is the second line.'''

var = ''' 
Name = Datatype.py
Author = Vishvajit Jagdale
Date= 22/09/2002'''

print(type(var))


### 3. Sequential

#1. List
var =[10,20,30,40] 
print(type(var))

#2.tuple
var = (10,20,30,40)
print(type(var))

#3.Range
var =range(1,5)
print(type(var))

##set type

#1. Set 
var ={ 10,20,30,40}
print(type(var))

#2. Frozenset
var = frozenset({10,20,30,40})
print(type(var))

##Mapping
#1. Dictionary
var = {1:"Python",2:"JAva",3:"C"}
print(type(var))

#other
#1. Boolean
var = True
print(type(var))

#2. None type
var = None
print(type(var))