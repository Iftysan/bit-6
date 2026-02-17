def printpowerset(set, setsize):
    powersetsize = 2**setsize
    
    
    for outer in range(powersetsize):
        for inner in range(setsize):
            if outer & (1 << inner):
                print(arr[inner], end = " ")
        print = ()
size  = int(input("Enter Array Size  :"))
arr = []
for _ in range(size):
    n = int(input("Enter element  :  "))
    arr.append(n)

printpowerset(arr, len(arr))