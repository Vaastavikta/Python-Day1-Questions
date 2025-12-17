#3. Count the occurrence of an element in a tuple without using built-in methods.
t = (1,2,3,4,5,4,6,2,1)
x = 2
count = 0
for i in t:
    if i == x:
        count = count + 1
print("counting the occurence of a number: ",count)