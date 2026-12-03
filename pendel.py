import numpy as np
import matplotlib.pyplot as plt

from utils import set_pyplot_to_swedish, linReg

set_pyplot_to_swedish(plt)

gravity = 9.82

mass_ball = 0.066
radius_mass_center_ball = 0.3000

mass_pendulum = np.array([0.1405, 0.19575, 0.24675])
# mass_pendulum = np.repeat(mass_pendulum, [8, 8, 8])
radius_mass_center_pendulum_with_ball = np.array([0.2625, 0.2725, 0.282])
# radius_mass_center_pendulum_with_ball = np.repeat(radius_mass_center_pendulum_with_ball, [8, 8, 8])

combined_mass = mass_ball + mass_pendulum

period_time = np.array([1.084, 1.101, 1.107])
# period_time = np.repeat(period_time, [8, 8, 8])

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
average_angle_1 = np.average(delta_angle[:8])
average_angle_2 = np.average(delta_angle[8:16])
average_angle_3 = np.average(delta_angle[16:])
average_angles = np.array([average_angle_1, average_angle_2, average_angle_3])

# Uncertainties
# Gravity in Sweden is between 9.81 and 9.83; 9.82 +/- 0.01
u_gravity = 0.01

# Uncertainty of masses; scale has uncertainty of 1g
u_mass_ball = 0.001
u_mass_pendulum = 0.001

# Measured with a ruler, assumed 1mm uncertainty
u_radius_mass_center_ball = 0.001
u_radius_mass_center_pendulum_with_ball = 0.001

# Calculate using standard deviation
u_period_time = np.std(period_time, ddof=1) / np.sqrt(len(period_time))
u_delta_angle_1 = np.std(delta_angle[:8], ddof=1) / np.sqrt(8)
u_delta_angle_2 = np.std(delta_angle[8:16], ddof=1) / np.sqrt(8)
u_delta_angle_3 = np.std(delta_angle[16:], ddof=1) / np.sqrt(8)
u_delta_angle = np.array([u_delta_angle_1, u_delta_angle_2, u_delta_angle_3])

# Model 1
velocity_1 = (combined_mass / mass_ball) * np.sqrt(2 * gravity * radius_mass_center_pendulum_with_ball * (1 - np.cos(average_angles)))

# Model 2
velocity_2 = gravity * period_time * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))

print(velocity_1)
print(velocity_2)

# Combined uncertainties for model 2
# partial derivatives for velocity_2 derived over its component variables
vd_gravity = period_time * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_period_time = gravity * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_mass_ball = gravity * period_time * (mass_pendulum / (mass_ball ** 2)) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_mass_pendulum = gravity * period_time * (1 / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_radius_mass_center_pendulum_with_ball = gravity * period_time * (combined_mass / mass_ball) * (1 / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_radius_mass_center_ball = gravity * period_time * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / (radius_mass_center_ball ** 2)) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_delta_angle = gravity * period_time * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * (np.sin(average_angles) / (2 * np.sqrt((1 - np.cos(average_angles)) * 2 * np.pi**2)))

u_velocity_2 = np.sqrt(
  vd_gravity * u_gravity +
  vd_period_time * u_period_time +
  vd_mass_ball * u_mass_ball +
  vd_mass_pendulum * u_mass_pendulum +
  vd_radius_mass_center_pendulum_with_ball * u_radius_mass_center_pendulum_with_ball +
  vd_radius_mass_center_ball * u_radius_mass_center_ball +
  vd_delta_angle * u_delta_angle
)

print(u_velocity_2)