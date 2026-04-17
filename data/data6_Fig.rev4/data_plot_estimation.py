import numpy as np
import matplotlib.pyplot as plt

# Load data using genfromtxt with skip_header=1
object_parameter = np.genfromtxt('object_parameter.csv', delimiter=',', skip_header=1)
object_velocity = np.genfromtxt('object_velocity.csv', delimiter=',', skip_header=1)
object_acceleration = np.genfromtxt('object_acceleration.csv', delimiter=',', skip_header=1)
joint_states = np.genfromtxt('joint_states.csv', delimiter=',', skip_header=1)
joint_set = np.genfromtxt('joint_set.csv', delimiter=',', skip_header=1)
Fext_local_forObjectEstimation = np.genfromtxt('Fext_local_forObjectEstimation.csv', delimiter=',', skip_header=1)
Fext_global = np.genfromtxt('Fext_global.csv', delimiter=',', skip_header=1)
eigenvalues = np.genfromtxt('eigenvalues.csv', delimiter=',', skip_header=1)
robot_g_local = np.genfromtxt('robot_g_local.csv', delimiter=',', skip_header=1)

# Parameters
duration = 10
dt = 0.001
start_point = 547
end_point = start_point + int(duration / dt) + 1
t = np.arange(0, duration + dt, dt)
isplot = 1  # 1: plot, 0: no plot

# Object parameter
mass = object_parameter[start_point:end_point, 1]
comx = object_parameter[start_point:end_point, 2]
comy = object_parameter[start_point:end_point, 3]
comz = object_parameter[start_point:end_point, 4]

result_mass = mass[-1]
result_comx = comx[-1]
result_comy = comy[-1]
result_comz = comz[-1]
results = [result_mass, result_comx, result_comy, result_comz]

# Robot velocity
vx = object_velocity[start_point:end_point, 1]
vy = object_velocity[start_point:end_point, 2]
vz = object_velocity[start_point:end_point, 3]
wx = object_velocity[start_point:end_point, 4]
wy = object_velocity[start_point:end_point, 5]
wz = object_velocity[start_point:end_point, 6]

# Robot acceleration
ax = object_acceleration[start_point:end_point, 1]
ay = object_acceleration[start_point:end_point, 2]
az = object_acceleration[start_point:end_point, 3]
alphax = object_acceleration[start_point:end_point, 4]
alphay = object_acceleration[start_point:end_point, 5]
alphaz = object_acceleration[start_point:end_point, 6]

# External force in local coordinates
fx = Fext_local_forObjectEstimation[start_point:end_point, 1]
fy = Fext_local_forObjectEstimation[start_point:end_point, 2]
fz = Fext_local_forObjectEstimation[start_point:end_point, 3]
tx = Fext_local_forObjectEstimation[start_point:end_point, 4]
ty = Fext_local_forObjectEstimation[start_point:end_point, 5]
tz = Fext_local_forObjectEstimation[start_point:end_point, 6]

# g
g1 = robot_g_local[start_point:end_point, 2]
g2 = robot_g_local[start_point:end_point, 3]
g3 = robot_g_local[start_point:end_point, 4]

# Eigenvalues
eig1 = eigenvalues[start_point:end_point, 2]
eig2 = eigenvalues[start_point:end_point, 3]
eig3 = eigenvalues[start_point:end_point, 4]
eig4 = eigenvalues[start_point:end_point, 5]
eig5 = eigenvalues[start_point:end_point, 6]
eig6 = eigenvalues[start_point:end_point, 7]

# Hand velocity
v1 = -1.5
Px = -1*np.array([[0, 0, 0], [0, 0, -v1], [0, v1, 0]])
vh = np.stack([vx, vy, vz], axis=-1) + np.dot(Px, np.stack([wx, wy, wz], axis=-1).T).T

# Plotting
if isplot == 1:
    fig, axs = plt.subplots(4, 2, figsize=(20, 14), constrained_layout=True)
    
    # Mass
    axs[0, 0].plot(t, mass, 'b', linewidth=2)
    axs[0, 0].axhline(y=1.28, color='r', linestyle='--', linewidth=2)
    axs[0, 0].set(xlabel='(a) mass', ylabel='mass (kg)', xlim=(0, duration), ylim=(0, 2))
    axs[0, 0].legend(['estimated', 'effective'], loc='lower right', ncol=2)
    axs[0, 0].grid()

    # COM
    axs[0, 1].plot(t, comx, 'k', linewidth=2)
    axs[0, 1].plot(t, comy, 'r', linewidth=2)
    axs[0, 1].plot(t, comz, 'b', linewidth=2)
    axs[0, 1].axhline(0, color='k', linestyle='--', linewidth=2)
    axs[0, 1].axhline(-0.1, color='r', linestyle='--', linewidth=2)
    axs[0, 1].axhline(0.15, color='b', linestyle='--', linewidth=2)
    axs[0, 1].set(xlabel='(b) COM', ylabel='COM (m)', xlim=(0, duration), ylim=(-0.5, 0.5))
    axs[0, 1].legend(['comx', 'comy', 'comz'], loc='lower right', ncol=3)
    axs[0, 1].grid()

    # Translational motion
    axs[1, 0].plot(t, vx, 'k', linewidth=2)
    axs[1, 0].plot(t, vy, 'r', linewidth=2)
    axs[1, 0].plot(t, vz, 'b', linewidth=2)
    axs[1, 0].set(xlabel='(c) Translational motion', ylabel='Velocity (m/s)', xlim=(0, duration), ylim=(-0.3, 0.3))
    axs[1, 0].legend(['vx', 'vy', 'vz'], loc='lower right', ncol=3)
    axs[1, 0].grid()

    # Rotational motion
    axs[1, 1].plot(t, wx, 'k', linewidth=2)
    axs[1, 1].plot(t, wy, 'r', linewidth=2)
    axs[1, 1].plot(t, wz, 'b', linewidth=2)
    axs[1, 1].set(xlabel='(d) Rotational motion', ylabel='Angular velocity (rad/s)', xlim=(0, duration), ylim=(-0.5, 0.5))
    axs[1, 1].legend(['wx', 'wy', 'wz'], loc='lower right', ncol=3)
    axs[1, 1].grid()

    # Translational human motion
    axs[2, 0].plot(t, vh[:, 0], 'k', linewidth=2)
    axs[2, 0].plot(t, vh[:, 1], 'r', linewidth=2)
    axs[2, 0].plot(t, vh[:, 2], 'b', linewidth=2)
    axs[2, 0].set(xlabel='(e) Human motion', ylabel='Velocity (m/s)', xlim=(0, duration), ylim=(-0.3, 0.3))
    axs[2, 0].legend(['vx', 'vy', 'vz'], loc='lower right', ncol=3)
    axs[2, 0].grid()

    # Rotational human motion
    axs[2, 1].plot(t, wx, 'k', linewidth=2)
    axs[2, 1].plot(t, wy, 'r', linewidth=2)
    axs[2, 1].plot(t, wz, 'b', linewidth=2)
    axs[2, 1].set(xlabel='(f) Rotational human motion', ylabel='Angular velocity (rad/s)', xlim=(0, duration), ylim=(-0.5, 0.5))
    axs[2, 1].legend(['wx', 'wy', 'wz'], loc='lower right', ncol=3)
    axs[2, 1].grid()

    # External forces
    axs[3, 0].plot(t, fx, 'k', linewidth=2)
    axs[3, 0].plot(t, fy, 'r', linewidth=2)
    axs[3, 0].plot(t, fz, 'b', linewidth=2)
    axs[3, 0].set(xlabel='(g) External force', ylabel='Force (N)', xlim=(0, duration), ylim=(-20, 20))
    axs[3, 0].legend(['fx', 'fy', 'fz'], loc='lower right', ncol=3)
    axs[3, 0].grid()

    # External torques
    axs[3, 1].plot(t, tx, 'k', linewidth=2)
    axs[3, 1].plot(t, ty, 'r', linewidth=2)
    axs[3, 1].plot(t, tz, 'b', linewidth=2)
    axs[3, 1].set(xlabel='(h) External torque', ylabel='Torque (Nm)', xlim=(0, duration), ylim=(-3, 3))
    axs[3, 1].legend(['tx', 'ty', 'tz'], loc='lower right', ncol=3)
    axs[3, 1].grid()

    plt.show()
