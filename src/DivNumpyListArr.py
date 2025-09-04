import numpy as np

x_list = []
y_list = []
n = int(input("Enter the number of values of abscissa/ordinate you need: "))

for i in range(n):
    val_x = int(input("Enter value of abscissa: "))
    val_y = int(input("Enter value of ordinate: "))
    x_list.append(val_x)
    y_list.append(val_y)

x = np.array(x_list)
y = np.array(y_list)

print("Abscissas are =", x_list, "and the ordinates are =", y_list)
