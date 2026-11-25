import numpy as np
import matplotlib.pyplot as plt

from utils import set_pyplot_to_swedish, linReg

set_pyplot_to_swedish(plt)

# Static value
# length of the slide in m
length: float = 1

# First series
# Measured times in seconds
time_1 = np.array([1])
time_2 = np.array([1])
# Measured distances in m
distance_1 = np.array([1])
distance_2 = np.array([1])
# Measured height in m
height: float = 0.1

# Calculate acceleration for the first series
# The initial velocity is unknown and greater than 0
speed_1 = distance_1 / time_1
speed_2 = distance_2 / time_2

acceleration = (speed_2 - speed_1) / (0.5 * (time_2 + time_1))

# find average acceleration

# repeat for more series

# set up slope with height over lengths as x and each average acceleration as y.
slope, intercept, slope_uncertainty, intercept_uncertainty = linReg((height / length), acceleration)