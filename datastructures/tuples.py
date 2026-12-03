#tuple=>ordered immutable collection
#can contain duplicate elements
fruits=('apple','cherry ','banana')
a=56,36,4
print(type(a))

#using constructor
b=tuple([45,65,85])
print(b)

#single element tuple
g=(10)
print(type(g))
g=(10,)
print(type(g))



#can be indexed and sliced
print(a[2])
print(a[1:2])

#methods of tuple

print(fruits.count('cherry '))
print(fruits.count('mango'))
#count return zero if element is not found in given tuple

print(fruits.index('banana'))
#index(x) raises value error if given element not found

marks = (80, 90, 75, 95)

print(len(fruits))
print(max(fruits))
print(min(fruits))
print(sum(marks))
print(sorted(fruits))

num=78,77,76 #tuple packing
#unpacking
x,y,z=num
print(num)
print(x,y,z)

#extended unpacking
l=(45,46,47,78,36,45)
f,*m,last=l
print(f,m,last)