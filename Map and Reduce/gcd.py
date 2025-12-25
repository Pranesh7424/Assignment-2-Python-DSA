from functools import reduce
def find_gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return a
nums=[24,36,60]
result=reduce(find_gcd,nums)
print(result)
