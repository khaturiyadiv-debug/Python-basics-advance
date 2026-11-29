name=input("enter your name:  ")
print(name)
print(type(name))
age=int(input("enter your age: "))

#there are two types of separator; 
#sep and end separator
#sep between two quantities
print('sun','moon','earth',sep='-')
#end after every quantity
print('sun','moon','earth',end='-')
#to clear buffer
#flush =True


#STRING FORMATTION
#F string

print(f"hello my name is {name} and my age is {age}")

#format 
print("hello my name is {} and my age is {}".format(name,age))

#% formatting (older method)
print("hello my name is %s and my age is %d"%(name,age))