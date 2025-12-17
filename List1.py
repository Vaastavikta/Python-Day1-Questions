#1. Write a program to remove duplicate elements from a list without using set.

l = [1,2,3,2,4,2,5,6,7,7,6]
print("original list: ",l)
new_l = []
for i in l:
    if i not in new_l:
        new_l.append(i)
print("New list without duplicates: ",new_l)