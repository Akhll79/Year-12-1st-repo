def update_status():
    with open("christmas_challange/presents.txt", "r") as f:
        filedata = f.read()
        update_choice = int(input("Do you want to change the status to [2] Manufactured or [3] Ready for delivery? : "))
        if update_choice == 2:
            filedata = filedata.replace('Requested', 'Manufactured')
        else:
            filedata = filedata.replace('Requested', 'Ready for delivery')  

    with open("christmas_challange/presents.txt", "w") as f:
        f.write(filedata)

def gen_list():
    with open("christmas_challange/presents.txt", "r") as f:
        for line in f:
            print(line)

def stats():
    num_lines = sum(1 for _ in open("christmas_challange/presents.txt", "r"))
    print("There are", num_lines, "presents.")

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
            pass
        elif choice == 2:
            pass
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