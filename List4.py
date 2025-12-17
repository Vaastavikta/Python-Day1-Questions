#4. Create a nested list and calculate the sum of each inner list.

lst = [[10,3,5,11,21], [12,3,9], [1,9,4]]

for i in lst:
    s = 0
    for j in i:
        s = s + j
    print("sum of inner list: ",s)