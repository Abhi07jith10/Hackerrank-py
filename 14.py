#Print according to N integers

N=int(input("enter the no:"))

for i in range(1,N+1):
    left=''.join(str(x) for x in range (1,i+1))
    right=''.join(str(x) for x in range(i-1,0,-1))

    print(left+right)

#or using complete maths

for i in range(1,N+1):
    print(((10**i)//9)**2)


       

    