#there are four ways for variable swaping
#1.third variable 2.Addition subtraction 3.Multiplication divison 4.tuple unpacking

a,b=20,30

#1 third variable
c=b
b=a
a=c
print(a,b)

#now a=30, b=20
#2 addition subtraction  (results a=20,b=30)

a=a+b
b=a-b
a=a-b
print(a,b)

#multiplication divison (results a=30,b=20)
a=a*b
b=int(a/b)
a=int(a/b)
print(a,b)

#tuple unpacking
a,b=b,a
print(a,b)
