import numpy as np
import matplotlib.pyplot as plt

def y_function(x):
    return x**2 + 2*x + 1

def y_derivative(x):
    return 2*x + 2

x = np.arange(-100, 100, 0.1)
y= y_function(x)

curreent_pos = (80, y_function(80))
learning_rate = 0.01


 

for n in range(1000):
    new_x = curreent_pos[0] - learning_rate * y_derivative(curreent_pos[0])
    curreent_pos = (new_x, y_function(new_x))

    plt.plot(x, y)
    plt.scatter(curreent_pos[0], curreent_pos[1], color='red', label='Current Position')
    plt.pause(0.001)
    plt.clf()