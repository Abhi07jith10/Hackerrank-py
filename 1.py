#check leap yr or not

year=int(input("enter the yr:"))
if (year%4==0 and year%100!=0) or (year%400==0):
    print("True")
else:
     print('false')
     