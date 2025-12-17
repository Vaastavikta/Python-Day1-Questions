#5. Given a list with duplicate values, convert it into a set and back to a list with unique elements.

lst = [1,2,2,3,4,4,5,6,7,7,8]
s = set(lst)
new_list = list(s)
print("Printing the new list: ",new_list)