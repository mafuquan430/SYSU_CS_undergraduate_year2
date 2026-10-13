import numpy as np
import matplotlib.pyplot as plt

# 定义函数 x[n]
def x_n(n):
    if n < -2:
        return -1
    elif -2 <= n <= 1:
        return n
    elif n > 1:
        return 1 / n
    else:
        return 0  # 对于不满足条件的n，返回0

# 生成n的范围
n = np.arange(-20, 21)

# 计算 x[n], x[-n], x[2n+2], x[n/2]
x_n_values = np.array([x_n(ni) for ni in n])
x_minus_n = np.array([x_n(-ni) for ni in n])
x_2n_plus_2 = np.array([x_n(2 * ni + 2) for ni in n])
x_n_div_2 = np.array([x_n(ni / 2) for ni in n])

# 绘制图形
plt.figure(figsize=(10, 16))

plt.subplot(4, 1, 1)
plt.stem(n, x_n_values, use_line_collection=True)
plt.title('x[n]')
plt.xlabel('n')
plt.ylabel('x[n]')
plt.ylim(-2, 1)  # 设置y轴范围

plt.subplot(4, 1, 2)
plt.stem(n, x_minus_n, use_line_collection=True)
plt.title('x[-n]')
plt.xlabel('n')
plt.ylabel('x[-n]')
plt.ylim(-2, 1)  # 设置y轴范围

plt.subplot(4, 1, 3)
plt.stem(n, x_2n_plus_2, use_line_collection=True)
plt.title('x[2n+2]')
plt.xlabel('n')
plt.ylabel('x[2n+2]')
plt.ylim(-2, 1)  # 设置y轴范围

plt.subplot(4, 1, 4)
plt.stem(n, x_n_div_2, use_line_collection=True)
plt.title('x[n/2]')
plt.xlabel('n')
plt.ylabel('x[n/2]')
plt.ylim(-2, 1)  # 设置y轴范围

plt.tight_layout(pad=3.0)  # 增加子图之间的垂直间隔
plt.show()