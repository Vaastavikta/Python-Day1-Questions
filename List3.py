#3. Write a program to find the second largest element in a list.

lst = [10,3,11,21,4]
largest = second = 0
for i in lst:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i
print("Second largest element in list is: ", second)