#4. Write a program to find the frequency of each character in a string.

s = input("Enter a string: ")
for i in range(len(s)):
    count = 0
    for j in range(len(s)):
        if s[i] == s[j]:
            count = count + 1
    print(s[i], ":", count)