arr = (map(int, input("enter the no:").split()))
arr = sorted(arr, reverse=True)

for i in arr:
    if i<arr[0]:
        print(i)
        break
else:
    print('')