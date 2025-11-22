num1 = float(input("Please enter the first number: "))
sign = input("Please enter the operator: ")
num2 = float(input("Please enter the second number: "))


def calc():
    if sign == "+":
        return num1 + num2
    elif sign == "-":
        return num1 - num2
    elif sign == "*":
        return num1 * num2
    elif sign == "/":
        return num1 / num2
    else:
        return "Invalid operation"


print(calc())
