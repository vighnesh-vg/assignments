"""
Assignment copied from: 20_Feb.pdf

20/02/2026
Assignment Name: NumPy Speed Test
Description: Compare Python lists vs NumPy arrays with 1M numbers,
measure execution time, and write 3 observations.

import time
import numpy as np
start = time.time()

list1 = list(range(1000000))
list2 = list(range(1000000))
result_list = []

for i in range(1000000):
    result_list.append(list1[i] + list2[i])

end = time.time()
list_time = end - start

start = time.time()
arr1 = np.arange(1000000)
arr2 = np.arange(1000000)
result_array = arr1 + arr2

end = time.time()
numpy_time = end - start

print("Python List Time:", list_time)
print("NumPy Array Time:", numpy_time)

Observations
1. NumPy arrays execute operations much faster than Python lists because they are
implemented in optimized C code.
2. Python lists require loops for element-wise operations, which increases execution
time for large datasets.
3. NumPy performs vectorized operations, allowing calculations on entire arrays at
once, improving performance and efficiency.
"""


# Extracted Python code from the assignment PDF.
import time
