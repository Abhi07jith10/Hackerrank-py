#print traingle quest for integers upto N(1,22,333,4444)
N=int(input("enter the no:"))

for i in range(1,N+1):
    print(str(i)*i)

#or
for i in range(1,N):
     print(((10**i)//9)*i)