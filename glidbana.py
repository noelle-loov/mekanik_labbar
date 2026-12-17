import numpy as np
import matplotlib.pyplot as plt

from utils import set_pyplot_to_swedish, linReg

set_pyplot_to_swedish(plt)

# Static value
# length of the slide in m
length: float = 1

# First series
# Measured times in seconds
# 5 time and distance measurements per series, 4 series in total
timestamp_1 = np.array([
  19.160, 111.852, 217.687, 310.832, # 476.988,
  6.175, 116.337, 203.229, 294.663, 384.308,
  4.587, 111.774, 179.442, 267.936, 356.072,
  4.302, 137.849, 272.636, 375.050 # 464.924
])
timestamp_2 = np.array([
  19.593, 112.221, 218.098, 311.306, # 477.381,
  6.590, 116.701, 203.655, 295.040, 384.769,
  4.960, 112.095, 179.770, 268.303, 356.459,
  4.674, 138.264, 273.004, 375.416 # 465.272
])
timestamp_3 = np.array([
  19.905, 112.602, 218.422, 311.619, # 477.746,
  6.919, 117.087, 203.983, 295.405, 385.053,
  5.256, 112.445, 180.081, 268.589, 356.797,
  4.967, 138.515, 273.297, 375.686 # 465.572
])
time_1 = timestamp_2 - timestamp_1
time_2 = timestamp_3 - timestamp_2
print("time_1:", time_1)
print("time_2:", time_2)
# Measured distances in m
distance_1 = np.array([
  0.365, 0.311, 0.346, 0.411, # 0.371,
  0.383, 0.325, 0.400, 0.369, 0.453,
  0.372, 0.318, 0.315, 0.359, 0.379,
  0.377, 0.425, 0.368, 0.381 #, 0.344
])
distance_2 = np.array([
  0.337, 0.403, 0.340, 0.333, # 0.396,
  0.381, 0.440, 0.385, 0.433, 0.343,
  0.361, 0.423, 0.374, 0.347, 0.411,
  0.364, 0.317, 0.369, 0.341 #, 0.383
])
# Measured height in m
# 1 height measurement per series, 4 series in total
height = np.array([0.060, 0.065, 0.070, 0.074])
# height = []
# height.append([0.060 for i in range(4)])
# height.append([0.065 for i in range(5)])
# height.append([0.070 for i in range(5)])
# height.append([0.074 for i in range(4)])
height = np.repeat(height, [4, 5, 5, 4])
print("height:", height)

# Calculate acceleration for the first series
# The initial velocity is unknown and greater than 0
speed_1 = distance_1 / time_1
speed_2 = distance_2 / time_2

acceleration = (speed_2 - speed_1) / (0.5 * (time_2 + time_1))
print(acceleration)

# find average acceleration

# repeat for more series

# set up slope with height over lengths as x and each average acceleration as y.
slope, intercept, slope_uncertainty, intercept_uncertainty = linReg((height / length), acceleration)

plt.plot((height / length), acceleration, 'bo', label='Uppmätt acceleration mot höjd över längd')
plt.plot((height / length), slope*(height / length) + intercept, 'r-', label='Anpassad linje')
plt.title('Acceleration mot höjd över längd')
plt.show()

print(f'slope: {slope} ± {slope_uncertainty:.2g}')
print(f'intercept: {intercept} ± {intercept_uncertainty:.2g}')