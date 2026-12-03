def minmax(arr:list)->list:
    min = max = arr[0]
    for i in arr:
        if i< min:
            min=i
        elif i> max:
            max=i
    return [min,max]

print(minmax([100,-1,3,10]))