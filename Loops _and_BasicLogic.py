#Q16 Write a Python program using a for loop to print all numbers from 1 to 10.
for i in range(1,11,1):
    print(i)

#Q17 Write a Python program to accept a number from the user and print its multiplication table from 1 to 10.
a = int(input("enter the number :- "))
for i in range(1,11,1):
    print(f"{a} x {i} = {a*i}")

#Q18 Write a Python program to accept a positive integer N from the user and calculate the sum of the first N natural numbers using a loop.
n = int(input("Enter a positive integer: "))
total = 0
for i in range(1, n + 1):
    total += i
print(f"The sum of the first {n} natural numbers is: {total}")

#Q19 Write a Python program to accept a non-negative integer from the user and calculate its factorial using a loop.
n = int(input("Enter a positive integer: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print(f"The sum of the first {n} natural numbers is: {fact}")

#Q20 Write a Python program to accept a positive integer from the user and reverse its digits using a loop.
n = input("Enter a positive integer: ")
rev = ""
for i in n:
    rev = i + rev
print(rev)

#Q21 write a python program to check the string is palindrome or not by using for loop.
n = input("Enter a string to check :- ")
rev = ""
for i in n:
    rev += i 
if n == rev:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")

#Q22 Print all even numbers between 1 and 20 by using while loop.
n = 2
while n <= 20:
    print(n)
    n += 2 
    
#Q23 Ask the user for a positive integer N and calculate the sum of all numbers from 1 to N.
n = int(input("Enter a positive integer: "))
total = 0
i = 1
while i <= n:
    total += i
    i += 1
print("The sum is:", total) 

