from mpl_toolkits import mplot3d
import matplotlib.pyplot as plt
import numpy as np

ax = plt.axes(projection='3d')

z_range = np.arange(0, 1000, 1)

theta = np.linspace(0, 2 * np.pi, 360)
x = np.cos(theta)
y = np.sin(theta)

for z in z_range:
    ax.plot3D(x, y, z, 'gray')

plt.show()
