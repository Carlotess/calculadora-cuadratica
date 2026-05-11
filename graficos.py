import numpy as np
import matplotlib.pyplot as plt
    

def dibujar_parabola(A, B, C):

    x = np.linspace(-10, 10, 400)

    y = A*x**2 + B*x + C

    plt.figure()

    plt.plot(x, y)

    plt.axhline(0)
    plt.axvline(0)

    plt.grid(True)

    plt.title("Parabola")

    plt.xlabel("x")
    plt.ylabel("y")

    plt.show()