'''there are two types of type conversions
Implicit(automatic by compiler) and Explicit(manually by programmer)
'''

 #implicit
a=5.0
b=8
c=a*b
print(type(a),type(b),type(c))


#explicit
a=455
b=str(a)
print(type(b))


#str(),int(),float(),bool(),dict(),list(),tuple(),set()
#for bool conversion
#0, False, None, empty strings and empty collections are falsy.Most other values are truthy.

#can't convert string into int if it doesn't contain only int
