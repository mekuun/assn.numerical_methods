import numpy as np
import matplotlib.pyplot as plt

def lagrange_polynomial(x_val, y_val):
    basic_polynomials = []
    for i in range(len(x_val)):
        basic_polynomials.append(base_polynomial(x_val, i))

    def create_pol(x):
        res = 0
        for i in range(len(y_val)):
            res += y_val[i] * basic_polynomials[i](x)
        return res
    return create_pol

def base_polynomial(x_val, m):
    def create_pol(x):
        a = 1
        b = 1
        for k in range(len(x_val)):
            if k != m:
                a = a * (x_val[m] - x_val[k])
                b = b * (x - x_val[k])
        return b/a
    return create_pol

program_mode = int(input("Выберите функцию (1/2) "))
node_mode = int(input("Выберите метод выбора узлов интерполяции (1(равноменрые узлы)/2(узлы Чебышёва)) "))

n = int(input('Введите число узлов интерполяции '))
h = float(2 / (n - 1))

x_nodes = np.zeros(n)
y_nodes = np.zeros(n)
x_deviation_nodes = np.zeros(1001)
y_deviation_nodes = np.zeros(1001)

for i in range(1001):
    x_deviation_nodes[i] = round(float(0 + i * (2/1000)), 5)
    y_deviation_nodes[i] = round(float(x_deviation_nodes[i] ** 10 + 1), 5) if program_mode == 1 else round(float(abs(np.sin(5 * x_deviation_nodes[i])) * np.e ** x_deviation_nodes[i]), 5)


for i in range(n):
    x_nodes[i] = round(float(0 + i * h), 5) if node_mode == 1 else round(float(1 + np.cos((2 * (i) + 1) * np.pi/(2 * n))), 5)

x_nodes.sort()

for i in range(n):
    y_nodes[i] = round(float(x_nodes[i] ** 10 + 1), 5) if program_mode == 1 else round(float(abs(np.sin(5 * x_nodes[i])) * np.e ** x_nodes[i]), 5)

lag_pol = lagrange_polynomial(x_nodes, y_nodes)
for x in x_nodes:
    print("x = ", "{:.4f}".format(x), "y = ", "{:.4f}".format(lag_pol(x)))

#оценим погрешность
max_deviation = 0

for i in range(0, 1000):
    max_deviation =max(max_deviation, abs(y_deviation_nodes[i] - lag_pol(x_deviation_nodes[i])))

print("Максимальное отклонение:", "{:.4f}".format(max_deviation))


n = np.linspace(0,2)
m = lag_pol(n)

plt.title("Интерполяционный многочлен Лагранжа")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.plot(n, m)
plt.show()
