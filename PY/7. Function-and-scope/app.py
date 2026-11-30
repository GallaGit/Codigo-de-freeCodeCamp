# Built-in function: int()
print(int(3.14)) # 3
print(int('42')) # 42
print(int(True)) # 1
print(int(False)) # 0

# Defining and calling a custom function
def hello():
    print('Hello World')

hello() # Hello World

# Parameters and arguments
def calculate_sum(a, b):
    print(a + b)

calculate_sum(3, 1) # 4

# TypeError if missing required arguments
# calculate_sum()
# TypeError: calculate_sum() missing 2 required positional arguments: 'a' and 'b'

# Positional arguments
def introduce(name, age):
    print(f'My name is {name} and I am {age} years old.')

introduce('Alice', 25)
# My name is Alice and I am 25 years old.

# Swapped positional arguments
introduce(25, 'Alice')
# My name is 25 and I am Alice years old.

# Keyword arguments
introduce(age=25, name='Alice')
# My name is Alice and I am 25 years old.

# Positional + keyword (positional first)
introduce('Alice', age=25)
# My name is Alice and I am 25 years old.

# SyntaxError: positional argument after keyword argument
# introduce(name='Alice', 25)
# SyntaxError: positional argument follows keyword argument

# TypeError: multiple values for the same parameter
# introduce('Alice', name='Bob', age=25)
# TypeError: introduce() got multiple values for argument 'name'

# Returning None by default (print only)
def calculate_sum_print(a, b):
    print(a + b)

my_sum = calculate_sum_print(3, 1) # 4
print(my_sum) # None

# Returning a value with return
def calculate_sum_return(a, b):
    return a + b

my_sum = calculate_sum_return(3, 1)
print(my_sum) # 4

# Built-in function: input()
# Uncomment to try interactively:
# name = input('What is your name?')
# print('Hello', name)

# Local and global scope
tax_rate = 0.1

def calculate_tax(price):
    tax = price * tax_rate
    return tax

print(calculate_tax(50)) # 5.0
print(tax_rate) # 0.1
# print(tax) # NameError: name 'tax' is not defined

# Passing arguments by assignment (reassigning a parameter)
def double_number(number):
    number = number * 2
    print(number) # 20

original = 10
double_number(original)
print(original) # 10
