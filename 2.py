#print an array of matrixes in which sum does not exceed or equal to 'n'

x = int(input('enter no'))
y = int(input('enter no'))
z = int(input('enter no'))
n = int(input('enter no'))


list=[]

for i in range(x+1):
    for j in range(y+1):
        for k in range(z+1):
            if i+j+k<n:
                list.append([i,j,k])

print(list)
                
                