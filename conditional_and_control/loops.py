#for loop
#traversing

l="python"
for i in l:
    print(i)

#in range

for j in range(2,11,2):
    print(j)


#while loop

a=10
while a>0:
    print(a)
    a-=1


#break statement- terminates loop when condition is true

for number in range(1, 6):
    if number == 3:
        break
    print(number)

for number in range(1, 6):
    if number == 3:
        continue
    print(number) 