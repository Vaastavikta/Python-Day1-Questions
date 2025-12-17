#1.Write a program to find the maximum and minimum elements in a tuple.
t = (10,7,45,8,2,15,3)

max_val = t[0]
min_val = t[0]
for i in t:
    if i > max_val:
        max_val = i
    if i < min_val:
        min_val = i
print("Maximum value: ",max_val)
print("Minimum Value: ",min_val)