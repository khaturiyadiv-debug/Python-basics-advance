'''there are following data types in python
1.int
2.string
3.set
4.list
5.dictionary
6.tuple
7.Boolean
8.None
9.complex
10.binary types
11.float
'''

x=20 #int
y=3.0 #float
greet="welcome"#string
s={53,64,78}#set
l=[1,2,3]#list
d={1:"one",2:'two'}#dict
tup=(1,2,30)#tuple
bol=True#boolean
c=None 
le = [64,65,66]

b = bytes(le)
z=bytearray(le)
f=memoryview(b)
print(b)
print(type(b))
print(b,z,f)