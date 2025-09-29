import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

# Функція для інтегрування
def f(x):
    return x ** 2

a, b = 0, 2  # межі інтегрування
N = 100000   # кількість випадкових точок

# Метод Монте-Карло
x_rand = np.random.uniform(a, b, N)
y_rand = f(x_rand)
monte_carlo_result = (b - a) * np.mean(y_rand)

# Перевірка через SciPy (quad)
quad_result, error = spi.quad(f, a, b)

print("Метод Монте-Карло:", monte_carlo_result)
print("Quad:", quad_result, "Похибка:", abs(monte_carlo_result - quad_result))

# Побудова графіка
x = np.linspace(-0.5, 2.5, 400)
y = f(x)
fig, ax = plt.subplots()
ax.plot(x, y, 'r', linewidth=2)
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title(f"Графік інтегрування f(x) = x^2 від {a} до {b}")
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
plt.grid()
plt.show()
