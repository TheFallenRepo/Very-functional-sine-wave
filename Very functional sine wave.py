import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Create the figure and axis
fig, ax = plt.subplots()
x = np.linspace(0, 2*np.pi, 100)
line, = ax.plot(x, np.sin(x), lw=2)
ax.set_ylim(-1.2, 1.2)
ax.set_title("Real-Time Sine Wave Animation", fontsize=14)

# Update function for animation
def update(frame):
    line.set_ydata(np.sin(x + frame / 10))
    return line,

# Create the animation
ani = animation.FuncAnimation(fig, update, frames=200, interval=30, blit=True)

plt.show()