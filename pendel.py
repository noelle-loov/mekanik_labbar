import numpy as np
import matplotlib.pyplot as plt
import math

from utils import set_pyplot_to_swedish, linReg

set_pyplot_to_swedish(plt)

gravity = 9.82

mass_ball = 0.066
radius_mass_center_ball = 0.3000

mass_pendulum = np.array([0.140 for i in range(8)])
radius_mass_center_pendulum_with_ball = np.array([0.2625 for i in range(8)])

combined_mass = mass_ball + mass_pendulum

period_time = np.array([1.084 for i in range(8)])
initial_angle = np.array([0.25, 0, 0, 0, 0.25, 0.25, 0.25, 0.25])
max_angle = np.array([64.75, 64.5, 64.75, 64.5, 57.75, 64.25, 64.5, 64.75])

delta_angle = max_angle - initial_angle
delta_angle = np.radians(delta_angle)

# Model 1
velocity_1 = (combined_mass / mass_ball) * np.sqrt(2 * gravity * radius_mass_center_pendulum_with_ball * (1 - np.cos(delta_angle)))

# Model 2
velocity_2 = gravity * period_time * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(delta_angle)) / (2 * np.pi ** 2))

print(velocity_1, np.average(velocity_1))
print(velocity_2, np.average(velocity_2))