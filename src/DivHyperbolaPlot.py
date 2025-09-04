import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, 2 * np.pi, 150)

major_axis = 3
minor_axis = 6

x = major_axis * np.arccos(theta)
y = minor_axis * np.tan(theta)

fig, ax = plt.subplots(1)
ax.plot(x, y)
ax.set_aspect(1)

plt.show()
