def rem_dup(lst):
    res=[]
    for i in lst:
        if i not in res:
            res.append(i)
    return res
print(rem_dup([1,2,3,4,5,2,1,3,5]))
