def presents():
    number_child = int(input("How many children are we getting presents for? "))
    
    with open("christmas_challange/presents.txt", "a") as f:
        for i in range(number_child):
            name=input("enter childs name: ")
            age=input("enter childs age: ")
            country = input("Enter childs country: ")
            present_request = input("What present would you like? ")
            f.write(f"{name} {age} {country} {present_request} Requested\n")


def search_present():
    nameofchild=input("what is your childs name")
    
    



             #Search for a child's presents 





