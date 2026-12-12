# How Do Functions Work in Python?

## What Are Functions?

Functions are reusable pieces of code that run when you call them. Python provides built-in functions, including `print()`, which you used in previous lessons.

Another helpful built-in function is `input()`, which lets you prompt the user for input:

```python
name = input('What is your name?') # User types "Kolade" and presses Enter
print('Hello', name) # Output: Hello Kolade
```

On the other hand, `int()` converts a number, a boolean, or a string representing an integer into an integer:

```python
print(int(3.14)) # 3
print(int('42')) # 42
print(int(True)) # 1
print(int(False)) # 0
```

## Defining and Calling Functions

You can also write your own custom functions. To do that, you use the `def` keyword, followed by the name you want to give your function, a pair of parentheses, and a colon. Then on a new line, you write the code your function should run. The code the function runs is also referred to as the function's body.

Here's an example of a custom function named `hello` that prints the string `Hello World` to the terminal:

```python
def hello():
    print('Hello World')
```

To run the function, you need to call it with its name followed by a pair of parentheses:

```python
hello() # Hello World
```

Notice the indentation before `print('Hello World')`. As you may recall from previous lessons, Python relies on indentation to determine which groups of statements belong together. These groups of statements are called code blocks.

## Using Parameters and Arguments

Here's another simple function that prints the sum of two numbers to the terminal:

```python
def calculate_sum(a, b):
    print(a + b)
```

You can see that our function, `calculate_sum`, has `a` and `b` in its parentheses, separated by a comma. Those are called **parameters**. Think of parameters as placeholder variables that act as "slots" for the values you pass into functions when you call them.

To use the parameters, you have to pass in **arguments**. Arguments are the values you pass to a function when you call it.

Here's how to call the `calculate_sum` function to sum together the numbers `3` and `1`:

```python
calculate_sum(3, 1) # 4
```

If you call the function without the correct number of arguments, you'll get a `TypeError`:

```python
calculate_sum()

# TypeError: calculate_sum() missing 2 required positional arguments: 'a' and 'b'
```

## Positional and Keyword Arguments

The arguments in `calculate_sum(3, 1)` are **positional arguments**. Python matches them to parameters by their position: `3` goes to `a`, and `1` goes to `b`.

Here's a function where the order of the arguments matters:

```python
def introduce(name, age):
    print(f'My name is {name} and I am {age} years old.')

introduce('Alice', 25)
# My name is Alice and I am 25 years old.
```

If you swap the positional arguments, `name` receives `25` and `age` receives `'Alice'`:

```python
introduce(25, 'Alice')
# My name is 25 and I am Alice years old.
```

You can also pass **keyword arguments** by writing the parameter name followed by `=` and a value. Python matches these arguments by name, so you can write them in a different order:

```python
introduce(age=25, name='Alice')
# My name is Alice and I am 25 years old.
```

Here, `name='Alice'` passes `'Alice'` to the `name` parameter. It does not assign a variable named `name` outside the function.

You can combine positional and keyword arguments, but the positional arguments must come first:

```python
introduce('Alice', age=25)
# My name is Alice and I am 25 years old.
```

Putting a positional argument after a keyword argument causes a `SyntaxError`:

```python
introduce(name='Alice', 25)
# SyntaxError: positional argument follows keyword argument
```

You also cannot supply a value for the same parameter more than once:

```python
introduce('Alice', name='Bob', age=25)
# TypeError: introduce() got multiple values for argument 'name'
```

In this call, the positional argument `'Alice'` already supplies the value for `name`. Passing `name='Bob'` supplies a second value for that same parameter.

## Returning Values From Functions

Functions also use a special `return` keyword to exit the function and return a value. If you don't explicitly use `return`, Python will return `None` by default.

As you learned in the lesson on identity operators, `None` represents the absence of a value. Here, it indicates that the function has not returned an explicit result.

Here's an example:

```python
def calculate_sum(a, b):
    print(a + b)

my_sum = calculate_sum(3, 1) # 4
print(my_sum) # None
```

You can see that the `calculate_sum` function prints the sum of `a` and `b`, but it doesn't return anything explicitly. So when we assign its result to `my_sum`, the value is actually `None`. To fix that, you can use the `return` keyword to send back the result:

```python
def calculate_sum(a, b):
    return a + b

my_sum = calculate_sum(3, 1)
print(my_sum) # 4
```

Now, `calculate_sum` returns the sum of `a` and `b`, which gets stored in `my_sum`.

---

# What Is Scope in Python and How Does It Work?

Scope determines where you can use a variable in your code.

Python has additional scope rules. For now, focus on **local** and **global** scope.

A variable created outside a function has **global scope**. You can use it both inside and outside functions.

A variable created inside a function has **local scope**. You can only use it inside that function. Function parameters are local variables too.

Here is an example of local and global scope:

```python
tax_rate = 0.1

def calculate_tax(price):
    tax = price * tax_rate
    return tax

print(calculate_tax(50)) # 5.0
print(tax_rate) # 0.1
print(tax) # NameError: name 'tax' is not defined
```

The `tax_rate` variable is global because it is created outside the function. The `calculate_tax` function can read it, and the second `print()` call can read it too.

The `price` parameter and the `tax` variable are local to `calculate_tax`. They are available while that function runs, but not outside it. The last `print()` call raises a `NameError` because `tax` is not defined in the global scope.

Python passes arguments **by assignment**. When you call a function, each parameter becomes a local name that initially refers to the object supplied as its argument. Python does not automatically copy that object.

Reassigning a parameter makes that local name refer to a different object. It does not change the variable you passed to the function:

```python
def double_number(number):
    number = number * 2
    print(number) # 20

original = 10
double_number(original)
print(original) # 10
```

When `double_number(original)` is called, both `number` and `original` initially refer to the integer `10`. The assignment `number = number * 2` makes the local parameter `number` refer to `20`. The variable `original` still refers to `10`, so printing it after the function call shows that its value has not changed.
