# Print Hello World Using Function
def print_Sumit():
    print("Hello, World!")
    print_Sumit()

# Write a function that takes a name as input and prints "Hello, <name>".
def greet(name):
    print(f"Hello, {name}")

greet("Sumit")

# Write a function that takes two numbers and prints their sum.
def print_sum(a, b):
    print(a + b)

print_sum(5, 3)

# Write a function that returns the square of a number.
def square(num):
    return num * num

# Example usage
result = square(4)
print(result)

# Write a function to check if a number is even or odd.
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Example usage
print(check_even_odd(10))  # Even
print(check_even_odd(7))   # Odd


# Write a function that takes two numbers and returns their maximum.
def maximum(a, b):
    return a if a > b else b

# Example
print(maximum(10, 20))

# Write a function that takes a list of numbers and returns their average.
def average(numbers):
    return sum(numbers) / len(numbers)

# Example
print(average([10, 20, 30, 40]))


# Write a function that counts vowels in a string.
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# Example
print(count_vowels("Hello World"))

# Write a function that calculates factorial of a number (using loop).
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Example
print(factorial(5))

# Write a function to check if a string is a palindrome.
def is_palindrome(text):
    return text == text[::-1]

# Example
print(is_palindrome("madam"))
print(is_palindrome("hello"))
