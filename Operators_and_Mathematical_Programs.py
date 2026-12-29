#Q6 Write a Python program to swap the values of two variables using a third variable.
a = int(input("enter first number :- "))
b = int(input("enter second number :- "))
print(f"before swap first number is {a} and second number is {b}")
temp = a
a = b
b = temp
print(f"after swap first number is {a} and second number is {b}")

#Q7 Write a Python program that accepts a number from the user and calculates its square and cube.
a = int(input("enter the number :-"))
print(f"the square of {a} is {a**2}")
print(f"the cube of {a} is {a**3}")

#Q8 Write a Python program to calculate simple interest by accepting principal amount, rate of interest, and time from the user.
a = float(input("enter the principal amount :-"))
b = float(input("enter the rate of interest :-"))
c = float(input("enter the time :-"))
SI = (a*b*c)/100
print(f"the simple interest SI is {SI}") 

#Q9 Write a Python program that accepts two integers from the user and displays their quotient and remainder
a = int(input("enter first number :- "))
b = int(input("enter second number :- "))
print(f"the remainder of {a}/{b} is {a%b} and {b}/{a} is {b%a}")
print(f"the quotient of {a}/{b} is {a//b} and {b}/{a} is {b//a}") 

#Q10 Write a Python program that accepts three numbers from the user and calculates their average.
a = float(input("enter first number :-"))
b = float(input("enter second number :-"))
c = float(input("enter third number :-"))
avg = (a+b+c)/3
print(f"the avg of {a},{b},{c} is {avg :.2f} ")