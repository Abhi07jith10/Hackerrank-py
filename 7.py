#swapcase(lower to upper and upper to lower)
word=input("enter the word:")

for i in word:
    if i.isupper():
        print(i.lower(),end="")

    if i.islower():
        print(i.upper(),end='')