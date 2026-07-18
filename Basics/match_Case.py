#alternative to many if else: 
#switch in other language

def day_of_week(day):
    match day:
        case 1:
            return "It is Sunday"
        case 2:
            return "It is Monday"
        case 3:
            return "It is Tuesday"
        case 4:
            return "It is Wednesday"
        case 5: 
            return "It is Thursday"
        case 6: 
            return "It is Friday"
        case 7:
            return "It is Saturday"
        case _:
            return "Not a valid day"
        
print(day_of_week(6))


def is_Weekend(day):
    match day:
        case "Sunday":
            return True
        case "Monday":
            return False
        case "Tuesday":
            return False
        case "Wednesday":
            return False
        case  "Thursday": 
            return False
        case "Friday": 
            return False
        case "Saturday":
            return True
        case _:
            return "Not a valid day"
        
print(is_Weekend("Saturday"))

def is_Weekend1(day):
    match day:
        case "Saturday" | "Sunday":
            return True
        case "Monday" | "Tuesday" |"Wednesday" |"Thursday" | "Friday":
            return False
        case _:
            return False
        
print(is_Weekend1("Monday"))




