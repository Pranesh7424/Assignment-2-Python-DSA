from functools import reduce
from math import gcd
nums=[24,36,60]
result=reduce(gcd,nums)
print(result)
