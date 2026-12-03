#set => unordered collection of unique elements
#mutable, doesn't support indexing,contains immutable value
student = {101, 102, 103, 101, 102}
print(student)

#empty set
emp=set()
print(emp)

#creating set using constructor
hero=set(['hulk','superman','batman'])

#adding element
hero.add('flash')
print(hero)

#updating elements
# update() method adds multiple elements from one or more iterables
#  (such as lists, tuples, strings, or other sets) into an existing set.
hero.update(['thor','captain marvel'])
print(hero)

#removing elements
#remove(x)	Removes x; raises KeyError if absent
numbers = {10, 20, 30, 40}
print(numbers.remove(20)) #returns nothing
print(numbers)

#discard(x)	Removes x; no error if absent
numbers.discard(10)
print(numbers)

#pop()	Removes and returns an arbitrary element
#removes random element as set is unordered
print(hero.pop())
print(hero)

#clear()	Removes all elements
numbers.clear()



#*****************************Mathematics of set********************************

#union(set1|set2)
s1={10,20,30,40,50}
s2={5,10,15,20,25,30,35,40,45,50}

print(s1|s2) 
#union method
print(s1.union(s2))

#intersection
print(s1&s2)
print(s1.intersection(s2))

#difference
print(s1-s2)

#Symmetric Difference ^
#Returns elements that are in either set, but not in both.
print(s1^s2)

'''issubset() =checks whether every element of one set exists in another.
issuperset() =checks whether a set contains every element of another.
isdisjoint()= checks whether two sets have no common elements.'''

c= set()
for i in range(1,30):
    c.add(i)
print(c)

print(s2.issuperset(s1))
print(s2.issubset(c))
print(s1.isdisjoint(c))

#A frozenset is an immutable version of a set.
d=frozenset(c)
print(c)