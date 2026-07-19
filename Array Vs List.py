#array VS list

import numpy as np
import time
import sys

elements= 15000000
# List info
my_list= range(elements)
my_list2= range(elements)

# Array info
my_array= np.arange(elements)
my_array2= np.arange(elements)

list_time= time.time()
list_ruselt= [(item1 + item2) for item1, item2 in zip(my_list, my_list2)]
#print(f"List_Time: {time.time() - list_time}")

array_time= time.time()
array_ruselt= my_array + my_array2
#print(f"Array_Time: {time.time() - array_time}")

# SIZE
new_array= np.arange(100)
print(new_array)
print(new_array.itemsize)
print(new_array.size)
print("~" * 80)
new_list = range(100)
print(sys.getsizeof(1))
print(len(new_list))

# RUSELT
#print(list_ruselt)
#print("~" * 80)
#print(array_ruselt)