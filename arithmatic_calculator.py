print("="*40)
print("\t ARITHMATIC OPERATION ")
print("="*40)

print("\t 1. Addition")
print("\t 2. Substraction")
print("\t 3. Multiplication")
print("\t 4. Division")
print("\t 5. Modulus")
print("\t 6. Exponent")

print("="*40)

ch = int(input("Enter your choice: "))
match ch:
    case 1:
        n1 = float(input("Enter First number: "))
        n2 = float(input("Enter Second number: "))

        print("Sum({},{}) = {}".format(n1,n2,n1+n2))

    case 2:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))

        print("Sub({},{}) = {}".format(n1,n2,n1-n2))

    case 3:

        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))

        print("Mul({},{}) = {}".format(n1,n2,n1*n2))

    case 4:

        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))

        print("Div({},{}) = {}".format(n1,n2,n1/n2))

    case 5:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))

        print("Modulo({},{}) = {}".format(n1,n2,n1%n2))

    case 6:

        n1 = float(input("Enter Base number: "))
        n2 = float(input("Enter Pow number: "))

        print("Pow({},{}) = {}".format(n1,n2,n1**n2))

    case _:
        print("Invalid choice Try again...")

print("Program execution completed ")
print("="*40)



