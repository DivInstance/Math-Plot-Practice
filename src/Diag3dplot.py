import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  
import matplotlib

# Parameters
alpha = 0.7
phi_ext = np.pi  

# Potential function
def flux_qubit_potential(phi_m, phi_p):
    return (
        2 + alpha
        - 2 * np.cos(phi_p) * np.cos(phi_m)
        - alpha * np.cos(phi_ext - 2 * phi_p)
    )

# Meshgrid
n_points = 200  
phi_m = np.linspace(0, 2 * np.pi, n_points)
phi_p = np.linspace(0, 2 * np.pi, n_points)
X, Y = np.meshgrid(phi_p, phi_m)
Z = flux_qubit_potential(Y, X) 

# Plot
fig, axes = plt.subplots(1, 2, subplot_kw={"projection": "3d"}, figsize=(14, 6))

# Plain surface
axes[0].plot_surface(X, Y, Z, rstride=4, cstride=4, linewidth=0, alpha=0.9)

# Color-graded surface with colorbar
surf = axes[1].plot_surface(X, Y, Z, cmap="coolwarm", linewidth=0, antialiased=True)
fig.colorbar(surf, ax=axes[1], shrink=0.5, aspect=10)

for ax in axes:
    ax.set_xlabel(r"$\phi_p$")
    ax.set_ylabel(r"$\phi_m$")
    ax.set_zlabel("Potential")

plt.tight_layout()
plt.show()
