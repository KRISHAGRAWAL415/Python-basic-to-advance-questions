#Q11 Write a Python program to accept a number from the user and check whether it is positive, negative, or zero.
a = int(input("enter the number :- "))
if(a>0):
    print(f"{a} is positive number")
elif(a<0):
    print(f"{a} is negative number")
else:
    print(f"it is zero ")

#Q12 Write a Python program to accept an integer from the user and check whether it is even or odd.
a = int(input("enter the number :- "))
if(a%2==0):
    print("it is even")
else:
    print("it is odd") 

#Q13 Write a Python program to accept two numbers from the user and find the greatest number.
a = float(input("enter the first number :-"))
b = float(input("enter the second number :-"))
if(a>b):
    print(f"{a} is the greatest")
elif(a<b):
    print(f"{b} is the greatest")
else:
    print("both the number are equal")

#Q14 Write a Python program to accept three numbers from the user and find the greatest among them.
a = float(input("enter the first number :-"))
b = float(input("enter the second number :-"))
c = float(input("enter the third number :-"))
if a >= b and a >= c:
    print(f"{a} is greatest")
elif b >= a and b >= c:
    print(f"{b} is greatest")
else:
    print(f"{c} is greatest")

#Q15 Write a Python program to accept a person's age and check whether they are eligible to vote. Consider 18 years as the minimum voting age.
age = int(input("enter your age :-"))
if age>=18:
    print("you are eligible to vote")
else:
    print(f"you are not eligible to vote now but you can vote after {18-age} years")
