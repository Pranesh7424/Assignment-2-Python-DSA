def merge_dicts(d1,d2):
    return {**d1,**d2}
print(merge_dicts({"a": 1},{"b": 2}))

#another method
def merge_dicts(d1,d2):
    merged = {}
    for key,value in d1.items():
        merged[key] = value
    for key,value in d2.items():
        merged[key] = value
    return merged
print(merge_dicts({"a":1},{"b":2}))
