def duplicate(arr:list):
    arr_set=set()
    dupls=[]
    for n in arr:
        if n in arr_set:
            dupls.append(n)
        else:
            arr_set.add(n)
    return(dupls)

print(duplicate([1,2,3,4,2,4]))