# Compares implementation performance of two data layout strategies in high-performance computing.
# Arrays of Structures (AoS) and Structure of Arrays (SoA) format are assessed with the exact same numerical operations operated on big sets of data.
# The execution time of the two layouts is taken to show the performance benefit of the cache efficient memory organization.

import numpy as np
import time

N = 10_000_000

# Array of Structures (AoS)
# Creating a 2D array representing an AoS layout
aos = np.zeros((N, 3), dtype=np.float64)

# Recording start time for AoS computation
start = time.time()

# Computing a weighted sum using column-wise access in AoS format
result_aos = np.sum(aos[:, 0] * 2.5 + aos[:, 1] * 3.5 + aos[:, 2] * 4.5)

# Measuring total execution time for AoS processing
aos_time = time.time() - start


# Structure of Arrays (SoA)
# Creating separate 1D arrays representing a SoA layout
x = np.zeros(N, dtype=np.float64)
y = np.zeros(N, dtype=np.float64)
z = np.zeros(N, dtype=np.float64)

# Recording start time for SoA computation
start = time.time()

# Computing a weighted sum using contiguous arrays in SoA format
result_soa = np.sum(x * 2.5 + y * 3.5 + z * 4.5)

# Measuring total execution time for SoA processing
soa_time = time.time() - start

# Printing the execution times for both AoS and SoA layouts
print("AoS Time:", aos_time)
print("SoA Time:", soa_time)
