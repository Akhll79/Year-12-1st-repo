def addition(num1, num2):
    with open("Calculator_logs.txt", "a") as f:
        f.write(f"{num1} + {num2} = {num1 + num2} \n")
    return num1 + num2

def substraction(num1, num2):
    with open("Calculator_logs.txt", "a") as f:
        f.write(f"{num1} - {num2} = {num1 - num2} \n")
    return num1 - num2

def division(num1, num2):
    if num2 == 0:
        return "Cannot divide by 0"
    else:
        with open("Calculator_logs.txt", "a") as f:
            f.write(f"{num1} / {num2} = {num1 / num2} \n")
        return num1 / num2

def multiplication(num1, num2):
    with open("Calculator_logs.txt", "a") as f:
        f.write(f"{num1} * {num2} = {num1 * num2} \n")
    return num1 * num2

def main_menu():
    while True:
        num1 = int(input("Enter the first number: "))
        print("1. Addition")
        print("2. Substraction")
        print("3. Division")
        print("4. Multiplication")
        print("5. Quit")
        choice = int(input("Choose the operation (1/2/3/4/5): "))
        if choice == 5:
            print("Ending")
            break
        num2 = int(input("Enter the second number: "))
        if choice == 1:
            print(addition(num1, num2))
        elif choice == 2:
            print(substraction(num1, num2))
        elif choice == 3:
            print(division(num1, num2))
        elif choice == 4:
            print(multiplication(num1, num2))
        else:
            print("Nothing chosen.")

main_menu()