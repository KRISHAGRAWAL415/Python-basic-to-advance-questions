#Q24 Create a function to print a message.
def hello():
    print("hello everyone it is a function")
hello()

#Q25 Write a function named add_numbers(a, b) that takes two numbers as parameters and prints their sum.
def add_numbers(a, b):
    print(a + b)
    return a + b
a = int(input("enter first number :- "))
b = int(input("enter second number :- "))
result1 = add_numbers(a, b)
 ##OR##
result2 = add_numbers(20, 30)

#Q26 Write a function named square(num) that returns the square of a given number.
def square(num):
    print(num**2)
    return num**2
num = int(input("enter the number :- "))
square(num)

#Q27 Write a function named check_even_odd(num) that checks whether a given number is even or odd and prints the result.
def check_even_odd(num):
    if num%2==0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
num = int(input("enter the number :- "))
check_even_odd(num)

#Q28 Write a function named find_greatest(a, b, c) that takes three numbers as parameters and returns the greatest number.
def find_greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
a= float(input("enter the first number :-"))
b= float(input("enter the second number :-"))
c= float(input("enter the third number :-"))
greatest = find_greatest(a, b, c)
print(f"The greatest number among {a}, {b}, and {c} is: {greatest}")   

#Q29 Write a function named count_vowels(text) that takes a string as a parameter and returns the total number of vowels (a, e, i, o, u) in it.
def count_vowels(text):
    count = 0
    for char in text:
        if char in "aeiouAEIOU":
            count += 1
    return count
text = input("enter the string :- ")
result = count_vowels(text)
print("Total vowels:", result)

#Q30 Write a function named factorial(num) that calculates and returns the factorial of a given number using a loop.
def factorial(num):
    fact = 1
    for i in range(1,num+1):
        fact *= i
    return fact
num = int(input("Enter a positive integer: "))
result = factorial(num)
print(f"The factorial of {num} is: {result}")
