num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter an operator(+ / * -)")
if operator == "+":
    result = (num1 + num2)
elif operator == "-":
    result = (num1 - num2)
elif operator == "*":
    result = (num1 * num2)
elif operator == "/":
    if num1 != 0:
     result = (num1 / num2)
    else:
       print("Cannot divide by 0!")

print(result)