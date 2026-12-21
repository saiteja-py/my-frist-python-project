a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))
if choice == 1:
    result = a + b
    print("Addition:", result)
elif choice == 2:
    result = a - b
    print("substraction:", result)
elif choice == 3:
    result = a * b
    print("multiplication:", result)
elif choice == 4:
    if b != 0:
        result = a / b
        print("Division:", result)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid choice")
print("My Python Calculator Project")