print("enter two numbers:")
a = float(input())
b = float(input())
print("enter operation (+, -, *, /):")
op = input()
if op == '+':
    result = a + b
elif op == '-':
    result = a - b
elif op == '*':
    result = a * b
elif op == '/':
    if b != 0:
        result = a / b
    else:
        result = "Error: Division by zero"
else:
    result = "Error: Invalid operation"
print("Result:", result)
# Simple calculator that performs basic arithmetic operations based on user input.