#wrap the given string into n numbers (divide the string into n numbers)

string=input("enter the string:")
max_width=int(input("enter the width:"))

import textwrap

res=textwrap.fill(string,max_width)
print(res)