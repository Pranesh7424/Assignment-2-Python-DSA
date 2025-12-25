def keys_gt_50(d):
    result = []        
    for k,v in d.items(): 
        if v > 50:           
            result.append([k,v]) 
    return result   
print(keys_gt_50({"a": 30, "b": 60, "c": 80}))
