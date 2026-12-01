#arithmetic operators
print(10+3)
print(10-3)
print(10*3)
print(10/3)
print(10//3)
print(10**3)


#comparisonal operator
a,b=5,6
#<=,>=,<,>,!=,==
#gives bool value
print(a<=b)

#assignment operator
#+=,-=,*=,/=,**=

a=10
a*=10
print(a)

#logical operators
#and  - returns true if both true
#is - returns true if any one condition is true
#not- complement the answer
#precedence => not>and>is

print((a>b)and(a!=b))

#identity operators
#is and is not

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)  
print(a is c)  
print(a == c)  

#is check same memory reference == checks value

#membership opertor=> in , not in
print(30 in b)