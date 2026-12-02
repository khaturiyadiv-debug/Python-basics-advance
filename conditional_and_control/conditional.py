#if-else

age = 20
status=None
if age >= 18:
    status = "Adult"
else:
    status = "Minor"

print(status)

#tenary approach
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)

#match case
day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case _:
        print("Invalid day")
    
#case _ => acts like else

