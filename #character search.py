#character search

s = str(input("Enter a word: "))
c = str(input("Enter a letter: "))

i = 0
n = 0

while (i < len(s)):

    if (s[i] == c):
        n += 1
    
    i += 1

print("Number of character instances =", n)