#2. Convert a list of tuples into a dictionary.
lst = [(11, 'a'), (12, 'b'), (13, 'c'), (14, 'd')]
d = {}

for i in lst:
    d[i[0]] = i[1]

print("Converted list of tuples into dictionary: ",d)