def presents():
    number_child = int(input("How many children are we getting presents for? "))
    
    with open("christmas_challange/presents.txt", "a") as f:
        for i in range(number_child):
            while True:
                name = input("Enter the childs name: ")
                if name.isdigit():
                    print("Your name cannot be a number.")
                else:
                    break  #jhgygddy

            while True:           
                age=input("enter childs age: ")
                if age.isalpha():
                    print("Your age cannot be a letter.")
                else:
                    break

            while True:
                country = input("Enter childs country: ")
                if country.isdigit():
                    print("Your country cannot be a number.")
                else:
                    break

            present_request = input("What present would you like? ")
            f.write(f"{name} {age} {country} {present_request} Requested\n")

def present_view():
    with open("christmas_challange/presents.txt", "r") as o:
        print("\nSaved presents:")
        print(o.read())

def update_status():
    with open("christmas_challange/presents.txt", "r") as f:
        filedata = f.read()
        update_choice = int(input("Do you want to change the status to [2] Manufactured or [3] Ready for delivery? : "))
        if update_choice == 2:
            filedata = filedata.replace('Requested', 'Manufactured')
        else:
            filedata = filedata.replace('Manufactured', 'Ready for delivery')  

    with open("christmas_challange/presents.txt", "w") as f:
        f.write(filedata)

def gen_list():
    with open("christmas_challange/presents.txt", "r") as f:
        for line in f:
            print(line)

def stats():
    num_lines = sum(1 for _ in open("christmas_challange/presents.txt", "r"))
    print(num_lines)

def main_menu():
    print("Welcome to Santas worshop.")
    print("[1]. Add a present request")
    print("[2]. View all present requests ")
    print("[3]. Search for a child's presents")
    print("[4]. Update a present's status")
    print("[5]. Generate Santa's delivery listt")
    print("[6]. View workshop statistics")
    print("[7]. Exit")

    while True:
        choice = int(input("What would you like to do? : "))
        if choice == 1:
            presents()
        elif choice == 2:
            present_view()
        elif choice == 3:
            pass
        elif choice == 4:
            update_status()
        elif choice == 5:
            gen_list()
        elif choice == 6:
            stats()
        elif choice == 7:
            break

main_menu()