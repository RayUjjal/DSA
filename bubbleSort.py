def bubbleSort(n:list)->list:
    for i in range(len(n)-1,0,-1):
        swap=False
        for j in range(i):
            if(n[j] > n[j+1]):
                temp=n[j]
                n[j]=n[j+1]
                n[j+1]=temp
                swap=True
        if not swap:
            break

    return n

print(bubbleSort([13, 33, 43, 16, 25, 19]))
           