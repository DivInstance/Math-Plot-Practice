import numpy as np
import matplotlib.pyplot as plt

# Generating an explicit function y = sqrt(9 - x^2)
Y = lambda x: np.sqrt(9 - x**2)

x_range = np.arange(0, 3, 0.01)

x_list = []
y_list = []

for i in x_range:
    val_x = i
    val_y = Y(i)
    x_list.append(val_x)
    y_list.append(val_y)

x = np.array(x_list)
y = np.array(y_list)

print("\nAbscissas are =", x_list, "\n\nOrdinates are =", y_list)

plt.plot(x, y)
plt.xlabel("X (abscissas)")
plt.ylabel("Y (ordinates)")
plt.title("y = sqrt(9 - x²)")
plt.grid(True)
plt.show()
