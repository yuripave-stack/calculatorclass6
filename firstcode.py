import numpy as np
import matplotlib.pyplot as plt

# Membuat datapip
x = np.linspace(0, 2 * np.pi, 400)   # rentang 0 sampai 2π
y = np.sin(x)                        # fungsi sinus

# Plot
plt.plot(x, y)
plt.title("Plot Fungsi Sinus")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid(True)

# Tampilkan grafik
plt.show()
