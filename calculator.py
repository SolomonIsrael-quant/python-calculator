choose = ('+', '-', '*', '/')
while True:

    num1 = int(input('enter the first number '))
    operation = input('+,-,*,/ ')
    if operation not in choose:
        print('Invalid Syntax')
        continue

    num2 = int(input('enter second number '))
    if operation == '+':
        add = num1 + num2
        print(add)

    elif operation == '-':
        minus = num1 - num2
        print(minus)

    elif operation == '*':
        multi = num1 * num2
        print(multi)

    elif operation == '/':
        if num2 == 0:
            print('Error: Cannot divide by zero')
        else:
            divide = num1 / num2
            print(divide)

    while True:
            choice = input('enter C to continue or Q to quit ').upper()
            if choice == 'C':
                break
            elif choice == 'Q':
                exit()
            else:
                print('invalid choice choose again')