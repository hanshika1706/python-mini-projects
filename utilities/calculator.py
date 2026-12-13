def calculate(numbers, operation):
    if not numbers:
        raise ValueError("Enter at least one number.")

    result = numbers[0]
    for number in numbers[1:]:
        if operation == "1":
            result += number
        elif operation == "2":
            result -= number
        elif operation == "3":
            result *= number
        elif operation == "4":
            if number == 0:
                raise ZeroDivisionError("Division by zero is not allowed.")
            result /= number
        else:
            raise ValueError("Choose a valid operation.")
    return result


count = int(input("How many numbers? "))
values = [float(input("Enter number: ")) for _ in range(count)]
print("1. Add  2. Subtract  3. Multiply  4. Divide")
choice = input("Choose operation: ")
try:
    print("Result:", calculate(values, choice))
except (ValueError, ZeroDivisionError) as error:
    print(error)
