# Import is the process of loading a code from the Python module to the current script.
# You can import any modules in three ways,

import math
result = math.sqrt(9)
print(result)

from math import sqrt
res = sqrt(16)
print(res)

from math import *
out = sqrt(25)
print(out) 

# You can rename the module name using 'as' keyword

import pandas as pd
print(pd.__version__)

# Dir command gives that what are all the functions that are available in that module

print(dir(pd))

from Functions import add
print(add(1,3))

# print(math.sqrt)
# print(type(math.sqrt))