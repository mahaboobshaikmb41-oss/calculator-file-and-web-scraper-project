# Simple Calculator

# Step 1: Take user input
num1 = input("Enter first number: ")
operator = input("Enter operator (+, -, *, /): ")
num2 = input("Enter second number: ")

# Step 2: Convert strings to numbers
num1 = float(num1)
num2 = float(num2)

# Step 3: Perform calculation based on operator
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        result = "Error: Cannot divide by zero"
    else:
        result = num1 / num2
else:
    result = "Error: Invalid operator"

# Step 4: Display result
print(f"Result: {result}")