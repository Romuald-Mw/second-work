day=int(input("enter a number between(1 and 7): "))

match day:
   
    case 1:
        print("monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("thusday")
    case 5:
        print("friday")
    case 6:
        print("satuday")
    case 7:
        print("sunday")
    case _:
        print("invalide case. enter a number ( 1 to 7)")