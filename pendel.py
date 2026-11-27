import numpy as np
import matplotlib.pyplot as plt

from utils import set_pyplot_to_swedish, linReg

set_pyplot_to_swedish(plt)

gravity = 9.82

mass_ball = 0.066
radius_mass_center_ball = 0.3000

mass_pendulum = np.array([0.1405, 0.19575, 0.24675])
mass_pendulum = np.repeat(mass_pendulum, [8, 8, 8])
radius_mass_center_pendulum_with_ball = np.array([0.2625, 0.2725, 0.282])
radius_mass_center_pendulum_with_ball = np.repeat(radius_mass_center_pendulum_with_ball, [8, 8, 8])

combined_mass = mass_ball + mass_pendulum

period_time = np.array([1.084, 1.101, 1.107])
period_time = np.repeat(period_time, [8, 8, 8])

initial_angle = np.array([
  0.25, 0.00, 0.00, 0.00, 0.25, 0.25, 0.25, 0.25,
  0.25, 0.25, 0.25, 0.25, 0.25, 0.00, 0.25, 0.25,
  0.00, 0.25, 0.25, 0.25, 0.00, 0.00, 0.00, 0.00
])
max_angle = np.array([
  64.75, 64.50, 64.75, 64.50, 57.75, 64.25, 64.50, 64.75,
  46.75, 46.75, 47.00, 46.75, 46.75, 46.75, 46.75, 46.75,
  37.25, 37.25, 37.25, 37.25, 37.50, 37.25, 37.00, 37.25
])

delta_angle = max_angle - initial_angle
delta_angle = np.radians(delta_angle)

# Model 1
velocity_1 = (combined_mass / mass_ball) * np.sqrt(2 * gravity * radius_mass_center_pendulum_with_ball * (1 - np.cos(delta_angle)))

# Model 2
velocity_2 = gravity * period_time * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(delta_angle)) / (2 * np.pi ** 2))

print(velocity_1, np.average(velocity_1[:7]), np.average(velocity_1[8:15]), np.average(velocity_1[16:]))
print(velocity_2, np.average(velocity_2[:7]), np.average(velocity_2[8:15]), np.average(velocity_2[16:]))

# Maybe add plots for 0:7, 8:15 and 16:23 respectively? And linreg?