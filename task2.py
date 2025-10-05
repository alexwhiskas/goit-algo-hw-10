import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

def f(x):
    return x**2

a, b = 0.0, 2.0
true_value = (b**3 - a**3) / 3.0  # аналітичний інтеграл: ∫0^2 x² dx = 8/3

def monte_carlo_integral(f, a, b, n=1000000):
    xs = np.random.uniform(a, b, size=n)
    ys = f(xs)
    estimate = (b - a) * np.mean(ys)
    std_error = (b - a) * np.std(ys, ddof=1) / np.sqrt(n)
    return estimate, std_error

N = 1_000_000
mc_value, mc_error = monte_carlo_integral(f, a, b, N)

quad_value, quad_error = quad(f, a, b)

# === Вивід результатів ===
print("=== ІНТЕГРАЛ МЕТОДОМ МОНТЕ-КАРЛО ===")
print(f"Кількість вибірок: {N}")
print(f"Оцінка інтеграла: {mc_value:.6f}")
print(f"Стандартна похибка: {mc_error:.6f}")
print(f"95% довірчий інтервал: [{mc_value - 1.96*mc_error:.6f}, {mc_value + 1.96*mc_error:.6f}]")

print("\n=== АНАЛІТИЧНИЙ РЕЗУЛЬТАТ ===")
print(f"Точне значення: {true_value:.6f}")

print("\n=== РЕЗУЛЬТАТ QUAD ===")
print(f"quad() = {quad_value:.6f} ± {quad_error:.6e}")

print("\n=== ПОРІВНЯННЯ ===")
abs_err = abs(mc_value - true_value)
rel_err = abs_err / true_value * 100
print(f"Абсолютна похибка: {abs_err:.6f}")
print(f"Відносна похибка: {rel_err:.4f}%")

# === Висновок ===
if abs_err < 3 * mc_error:
    print("\n✅ Результат Монте-Карло лежить у межах очікуваної похибки — метод працює коректно.")
else:
    print("\n⚠️  Результат Монте-Карло виходить за межі очікуваної похибки — потрібно більше вибірок.")

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, y, 'r', linewidth=2, label='f(x) = x²')
ax.fill_between(np.linspace(a, b), f(np.linspace(a, b)), color='gray', alpha=0.3, label='Площа (інтеграл)')

ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.2])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title(f'Графік інтегрування f(x)=x² від {a} до {b}')
ax.legend()
ax.grid(True)
plt.show()