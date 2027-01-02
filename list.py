#Q31 Print all positive and negative elements separately.
a = [21,34,-87,54,-32,-26]
positive = []
negative = []
for i in a :
    if i >= 0:
        positive.append(i)
    else:
        negative.append(i)
print("Positive elements:", positive)
print("Negative elements:", negative)

#Q32 Find the mean (average) of all list elements.
a = [10, 20, 30, 40]
avg = sum(a)/len(a)
print(f"average = {avg} ")

#Q33 Find the greatest element and print its index.
a = [4, 8, 2, 9, 1]
greatest = max(a)
index = a.index(greatest)
print(f"The greatest element is {greatest} at index {index}")

#Q34 Check if the list is already sorted.
a = [1, 3, 5, 7]
if a == sorted(a):
    print("The list is sorted.")
else:
    print("The list is not sorted.")

#Q35 Find the second greatest element.
a = [4, 8, 2, 9, 1]
greatest = max(a)
a.remove(greatest)
second_greatest = max(a)
print(f"The second greatest element is {second_greatest}")
