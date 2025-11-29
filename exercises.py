# Exercise 1: Calculate Area of a Triangle
#
# Write a function named `calculate_area_triangle` that takes the base and height of a triangle and returns the area.
# The area formula is (base * height) / 2.
#
# Examples:
# calculate_area_triangle(10, 5) should return 25.0.
# calculate_area_triangle(7, 3) should return 10.5.
#
# Define your function and call it below.

from ast import Return


def calculate_area_triangle(base, height):

#statement
    return (base * height) / 2
print(calculate_area_triangle(10, 5))

print(calculate_area_triangle(7, 3))  




# Exercise 2: Calculate Simple Interest
#
# Write a function named `simple_interest` that takes principal, rate of interest (as a percentage), and time (years).
# Calculate and return the simple interest using the formula (principal * rate * time) / 100.
#
# Examples:
# simple_interest(1000, 5, 2) should return 100.
# simple_interest(1500, 3.5, 5) should return 262.5.
#
# Define your function and call it to see the result.

def simple_interest(principal, rate, time):
    # Calculate and return simple interest
    return (principal * rate * time) / 100

# The following lines print the calculated simple interest values
print(simple_interest(1000, 5, 2))     # should return 100
print(simple_interest(1500, 3.5, 5))   # should return 262.5

# Exercise 3: Apply a Discount
# The following function calculates the new price of a product after applying a discount percentage.
# Parameters:
# - price: the original price of the product.
# - discount: the discount percentage to be applied (from 0 to 100).
# The function computes the discount amount by multiplying the price by the discount percentage divided by 100.
# Then, it subtracts this discount amount from the original price to get the new price.

def apply_discount(price, discount):
    # Calculate the discount amount
    discount_amount = (price * discount) / 100
    # Subtract the discount amount from the original price to get the new price
    new_price = price - discount_amount
    return new_price


print(apply_discount(100, 25))  # Expected output: 75.0
print(apply_discount(80, 10))   # Expected output: 72.0

# Exercise 4: Convert Temperature
#
# Write a function called `convert_temperature` that takes a
# temperature and a unit ('C' for Celsius, 'F' for Fahrenheit)
# and converts the temperature to the other unit.
# The formula for converting Celsius to Fahrenheit is (Celsius * 9/5) + 32.
# The formula for converting Fahrenheit to Celsius is (Fahrenheit - 32) * 5/9.
#
# Examples:
# convert_temperature(0, 'C') should return 32.0.
# convert_temperature(32, 'F') should return 0.0.
#
# Define the function and then call it below.

# It is important to use parameters like `temp` and `unit` to make the function reusable and flexible.
# - `temp` is the temperature value that we want to convert.
# - `unit` tells us which type of temperature is being given:
#    * If it's 'C', the input is Celsius, so we convert to Fahrenheit.
#    * If it's 'F', the input is Fahrenheit, so we convert to Celsius.
# By having both parameters, the function can do both conversions based on user input, making it more versatile.

def convert_temperature(temp, unit):


        if unit == "C": #if we didn't add the param we should add : but in the case we have used temp and unit because it's more flexible 
            return (temp * 9 / 5) + 32
        elif unit == "F":
            return (temp - 32) * 5 / 9
        else:
            return "The value you entered is not valid "


print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))


# Exercise 5: Sum to N
#
# The following function, `sum_to`, takes a single integer `n` and returns the sum of all integers from 1 up to `n`.
# For example, if n is 6, the sum is 1 + 2 + 3 + 4 + 5 + 6 = 21.
# We use the built-in `sum()` function along with `range()` to do this:
# - `range(1, n+1)` creates a sequence of numbers starting from 1 up to and including n.
# - `sum(...)` adds up all the numbers in that sequence.



#
# Examples:
# sum_to(6) should return 21.
# sum_to(10) should return 55.

def sum_to(n):
    # To get the sum from 1 up to n, we use the range() function to create numbers from 1 to n (including n),
    # and the sum() function to add them up. For example, if n = 4, range(1, 5) is [1, 2, 3, 4], and sum([1,2,3,4]) is 10.
    # So this line returns the sum of numbers from 1 to n.
    return sum(range(1, n + 1))


print('Exercise 5:', sum_to(6))
print('Exercise 5:', sum_to(10))

# Exercise 6: Find the Largest Number
#
# Write a function named `largest` that takes three integers as arguments and returns the largest of them.
#
# Examples:
# largest(1, 2, 3) should return 3.
# largest(10, 4, 2) should return 10.
#
# Define your function and test it with different inputs.

def largest(argument1,argument2,argumnet3):

    largest=max(argument1,argument2,argumnet3)
    return largest


print('Exercise 6:', largest(1, 2, 3))
print('Exercise 6:', largest(10, 2, 4))


# Exercise 7: Calculate a Tip
#
# Create a function called `calculate_tip`. It should take the bill amount and the tip percentage (as a whole number).
# The function should return the amount of the tip.
#
# Examples:
# calculate_tip(50, 20) should return 10.
#
# Write your function and test its output below.

def calculate_tip(bill, tip_percent):
    # To calculate the tip, multiply the bill amount by the tip percentage (as a whole number), 
    # and divide by 100 to convert the percentage to a decimal.
    # For example, if the bill is 50 and the tip is 20 (percent), then tip = 50 * 20 / 100 = 10.
    tip_amount = bill * tip_percent / 100
    return tip_amount

print('Exercise 7:', calculate_tip(50, 20))

# Exercise 8: Calculate Product of Numbers
#
# Let's write a function called `product` which can take any number of arguments, and then return the product after multiplying all of them together.
# We can use *args in the function definition to allow for any amount of input numbers. Inside the function, we loop through all the numbers and multiply them one by one.
# If no numbers are passed, we can return 1 (since that's the multiplicative identity).
#
# Examples:
# product(-1, 4) should return -4.
# product(2, 5, 5) should return 50.

def product(*args):
    # Initialize the result variable to 1 because multiplying by 1 doesn't change the value.
    result = 1
    # Loop through all the arguments provided and multiply each with the result:
    for num in args:
        result *= num
    return result


print('Exercise 8:', product(-1, 4))    # Output should be -4
print('Exercise 8:', product(2, 5, 5))  # Output should be 50



def basic_calculator(a,b,operation):

    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b
    else:
        return "The equation can't be solved"

   


print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
# basic_calculator(10, 5, 'add') should return 15.
print('Exercise 9 Result:', basic_calculator(10, 5, "add"))
# basic_calculator(10, 5, 'multiply') should return 50.
print('Exercise 9 Result:', basic_calculator(10, 5, "multiply"))
# basic_calculator(10, 5, 'divide') should return 2.
print('Exercise 9 Result:', basic_calculator(10, 5, "divide"))


