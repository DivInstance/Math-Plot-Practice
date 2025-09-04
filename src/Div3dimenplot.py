import matplotlib.pyplot as plt
import numpy as np

ax = plt.axes(projection='3d')

z = np.linspace(0, 15, 150)
x = np.cos(z)
y = np.sin(z)

ax.plot3D(x, y, z, 'gray')
plt.show()
