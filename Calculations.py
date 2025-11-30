def add_numbers(num1, num2):
    return num1 + num2

def sub_numbers(num1, num2):
    return num1 - num2

def multi_numbers(num1, num2):
    return num1 * num2

def div_numbers(num1, num2):
    return num1 / num2

# Get the first number from the user
num1_str = input("Enter the first number: ")

# Get the second number from the user
num2_str = input("Enter the second number: ")

# Convert the string inputs to integers
n1 = int(num1_str)
n2 = int(num2_str)

# Call add_numbers Fn
result = add_numbers(n1,n2)

# Display the sum
print("The sum of", n1, "and", n2, "is", result)

# Call sub_numbers Fn
result = sub_numbers(n1,n2)

# Display the subtraction (assuming n1 > n2)
print("The subtraction of", n1, "and", n2, "is", result)

# Call multi_numbers Fn
result = multi_numbers(n1,n2)

# Display the multiplication
print("The multiplication of", n1, "and", n2, "is", result)

# Call div_numbers Fn
result = div_numbers(n1,n2)

# Display the division
print("The division of", n1, "and", n2, "is", result)