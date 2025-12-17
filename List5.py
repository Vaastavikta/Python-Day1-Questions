#5. Demonstrate shallow copy and deep copy of a list with mutable elements.
import copy
lst = [[1,2,4], [6,4]]

shallow = lst.copy()
deep = copy.deepcopy(lst)

lst[0][0] = 100

print("Original list: ",lst)
print("Shallow list: ",shallow)
print("Deep list: ",deep)