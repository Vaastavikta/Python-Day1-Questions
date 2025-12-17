#2. Given a list of numbers, create a new list containing only even numbers using list comprehension.

lst = [1,2,3,4,5,6,7]
even_list = []
odd_list = []
for i in lst:
    if i % 2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)
print("Printing even list: ",even_list)
print("Printing odd list: ",odd_list)