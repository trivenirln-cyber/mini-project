print("Welcome to Birthday Remainder App")
dictionary:namebirthday
birthdays={}
def Add_birthday():
    name=input("Enter your name :")
    bday=int(input("Enter your bday date DD/MM :"))
    birthdays[name]=bday
    print("Birthday added!")
def Show_all():
    print("All Birthdays :")
    for name,bday in birthdays.items():
        print(name,bday)

def search_bday():
    name=input("enter name for search ;")
    if name in birthdays:
        print(f"{name}'s Birthday is on :"{birthdays[name]})
    else:
        print("Not found")
while True :
    print("Choose an option :")
    print("1 Add birthday")
    print("2 Show birthday")
    print("3 Search birthday")
    print("4 exit!")
    choice=input("Enter choice :")
    if choice == "1":
          Add_birthday()
    elif choice=="2":
        Show_all()
    elif choice=="3":
        search_bday()
    elif choice=="4":
        print("GoodBye!")
        break
    else:
        print("Invalid choice,Try Again!")
        
    
        
