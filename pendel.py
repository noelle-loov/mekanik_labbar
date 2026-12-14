import numpy as np
import matplotlib.pyplot as plt

from utils import set_pyplot_to_swedish, linReg

set_pyplot_to_swedish(plt)

gravity = 9.82

mass_ball = 0.0660
radius_mass_center_ball = 0.3000

mass_pendulum = np.array([0.1405, 0.19575, 0.24675])
radius_mass_center_pendulum_with_ball = np.array([0.2625, 0.2725, 0.282])

combined_mass = mass_ball + mass_pendulum

period_time = np.array([
  1.089, 1.084, 1.080, 1.085, 1.078, 1.091, 1.083,
  1.108, 1.106, 1.098, 1.110, 1.098, 1.096, 1.088,
  1.110, 1.111, 1.099, 1.106, 1.108, 1.115, 1.101
])
period_time_1 = np.average(period_time[:7])
period_time_2 = np.average(period_time[7:14])
period_time_3 = np.average(period_time[14:])
print("average period times (per series):", [period_time_1, period_time_2, period_time_3])
period_times = np.array([period_time_1, period_time_2, period_time_3])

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
print("average angles (per series, degrees):", np.degrees([average_angle_1, average_angle_2, average_angle_3]))
average_angles = np.array([average_angle_1, average_angle_2, average_angle_3])

# Uncertainties
# Gravity in Sweden is between 9.81 and 9.83; 9.82 +/- 0.01
u_gravity = 0.010

# Uncertainty of masses; scale has uncertainty of 1g
u_mass_ball = 0.0010
alt_u_ball = 0.0010 / np.sqrt(3)
u_mass_pendulum = 0.0010
alt_u_pendulum = 0.0010 / np.sqrt(3)
print("alternative uncertainties: ", alt_u_ball)

# Measured with a ruler, assumed 1mm uncertainty
u_radius_mass_center_ball = 0.0010
alt_u_radius_mass_center_ball = 0.0010 / np.sqrt(3)
u_radius_mass_center_pendulum_with_ball = 0.0010
alt_u_radius_mass_center_pendulum_with_ball = 0.0010 / np.sqrt(3)

# Calculate using standard deviation
u_period_time_1 = np.std(period_time[:7], ddof=1) / np.sqrt(7)
u_period_time_2 = np.std(period_time[7:14], ddof=1) / np.sqrt(7)
u_period_time_3 = np.std(period_time[14:], ddof=1) / np.sqrt(7)
u_period_time = np.array([u_period_time_1, u_period_time_2, u_period_time_3])
print("period time uncertainties (per series):", u_period_time)

u_delta_angle_1 = np.std(delta_angle[:8], ddof=1) / np.sqrt(8)
u_delta_angle_2 = np.std(delta_angle[8:16], ddof=1) / np.sqrt(8)
u_delta_angle_3 = np.std(delta_angle[16:], ddof=1) / np.sqrt(8)
u_delta_angle = np.array([u_delta_angle_1, u_delta_angle_2, u_delta_angle_3])
alt_u_delta_angle = np.array([u_delta_angle_1, np.radians(0.25 / np.sqrt(3)), np.radians(0.25 / np.sqrt(3))]) # resolution of .25 degrees
print("delta angle uncertainties (per series, degrees):", np.degrees(u_delta_angle))
print("Angles but fixed (using resolution for series 2 and 3, radians): ", alt_u_delta_angle)

# Model 1
velocity_1 = (combined_mass / mass_ball) * np.sqrt(2 * gravity * radius_mass_center_pendulum_with_ball * (1 - np.cos(average_angles)))

# Model 2
velocity_2 = gravity * period_times * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))

print("Calculated velocity using method 1 (per series): ", velocity_1)
print("Calculated velocity using method 2 (per series): ", velocity_2)

# Combined uncertainties for model 2
# partial derivatives for velocity_2 derived over its component variables
vd_gravity = period_times * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_period_time = gravity * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_mass_ball = gravity * period_times * (mass_pendulum / (mass_ball ** 2)) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_mass_pendulum = gravity * period_times * (1 / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_radius_mass_center_pendulum_with_ball = gravity * period_times * (combined_mass / mass_ball) * (1 / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_radius_mass_center_ball = gravity * period_times * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / (radius_mass_center_ball ** 2)) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
vd_delta_angle = gravity * period_times * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * (np.sin(average_angles) / (2 * np.sqrt((1 - np.cos(average_angles)) * 2 * np.pi**2)))

u_velocity_2 = np.sqrt(
  ((vd_gravity * u_gravity) ** 2) +
  ((vd_period_time * u_period_time) ** 2) +
  ((vd_mass_ball * u_mass_ball) ** 2) +
  ((vd_mass_pendulum * u_mass_pendulum) ** 2) +
  ((vd_radius_mass_center_pendulum_with_ball * u_radius_mass_center_pendulum_with_ball) ** 2) +
  ((vd_radius_mass_center_ball * u_radius_mass_center_ball) ** 2) +
  ((vd_delta_angle * u_delta_angle) ** 2)
)

print("Combined uncertainties for model 2 (per series): ", u_velocity_2)
print("Adjusted uncertainty 68.27% with dof = 6 (7-1): ", u_velocity_2 * 1.09)
print("Adjusted uncertainty 95.45% with dof = 6 (7-1): ", u_velocity_2 * 2.45)

# Alternative uncertainty calculation using resolution for delta angle, and using the alternative uncertainty for mass and radius measurements
alt_vd_mass_ball = gravity * period_times * (mass_pendulum / (mass_ball ** 2)) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
alt_vd_mass_pendulum = gravity * period_times * (1 / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
alt_vd_radius_mass_center_pendulum_with_ball = gravity * period_times * (combined_mass / mass_ball) * (1 / radius_mass_center_ball) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
alt_vd_radius_mass_center_ball = gravity * period_times * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / (radius_mass_center_ball ** 2)) * np.sqrt((1 - np.cos(average_angles)) / (2 * np.pi ** 2))
alt_vd_delta_angle = gravity * period_times * (combined_mass / mass_ball) * (radius_mass_center_pendulum_with_ball / radius_mass_center_ball) * (np.sin(average_angles) / (2 * np.sqrt((1 - np.cos(average_angles)) * 2 * np.pi**2)))

alt_u_velocity_2 = np.sqrt(
  ((vd_gravity * u_gravity) ** 2) +
  ((vd_period_time * u_period_time) ** 2) +
  ((alt_vd_mass_ball * alt_u_ball) ** 2) +
  ((alt_vd_mass_pendulum * alt_u_pendulum) ** 2) +
  ((alt_vd_radius_mass_center_pendulum_with_ball * alt_u_radius_mass_center_pendulum_with_ball) ** 2) +
  ((alt_vd_radius_mass_center_ball * alt_u_radius_mass_center_ball) ** 2) +
  ((alt_vd_delta_angle * alt_u_delta_angle) ** 2)
)
print("Alternative combined uncertainties for model 2 (per series): ", alt_u_velocity_2)
print("Adjusted alternative uncertainty 68.27% with dof = 6 (7-1): ", alt_u_velocity_2 * 1.09)
print("Adjusted alternative uncertainty 95.45% with dof = 6 (7-1): ", alt_u_velocity_2 * 2.45)