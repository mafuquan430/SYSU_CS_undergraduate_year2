"""
时域宽度关系 | lab4-1.py

作者：oyyp
时间：2025.4.1
学号：23336188

任务：
已知某 LTI 离散系统的单位脉冲响应ℎ[k] = 𝑢[k] − 𝑢[k − 3]，试编
程求解该系统在激励f[k] = 𝑢[k] − 𝑢[k − 4]时的零状态响应𝑦[k]，绘
出其时域波形图，并说明序列f[k]和ℎ[k]的时域宽度与𝑦[k]的时域宽
度的关系。
"""
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']  # 显示中文
import os

print("当前工作目录:", os.getcwd())  # 验证路径
output_dir = "results"
os.makedirs(output_dir, exist_ok=True)

# 定义单位脉冲响应h[k]
h = np.array([1, 1, 1])  # h[k] = u[k] - u[k-3]
k_h = np.arange(len(h))  # k的值为0,1,2

# 定义输入信号f[k]
f = np.array([1, 1, 1, 1])  # f[k] = u[k] - u[k-4]
k_f = np.arange(len(f))    # k的值为0,1,2,3

# 计算卷积得到零状态响应y[k]
y = np.convolve(f, h, mode='full')
k_y = np.arange(len(y))    # y的k值为0到5

# 画布
plt.figure(figsize=(10, 6))

# 绘制h[k]
plt.subplot(3, 1, 1)
plt.stem(k_h, h, linefmt='b-', markerfmt='bo', basefmt=' ')
plt.xticks(k_h)
plt.title('单位脉冲响应 h[k]')
plt.xlabel('k')
plt.ylabel('Amplitude')

# 绘制f[k]
plt.subplot(3, 1, 2)
plt.stem(k_f, f, linefmt='g-', markerfmt='go', basefmt=' ')
plt.xticks(k_f)
plt.title('输入信号 f[k]')
plt.xlabel('k')
plt.ylabel('Amplitude')

# 绘制y[k]
plt.subplot(3, 1, 3)
plt.stem(k_y, y, linefmt='r-', markerfmt='ro', basefmt=' ')
plt.xticks(k_y)
plt.title('零状态响应 y[k]')
plt.xlabel('k')
plt.ylabel('Amplitude')

plt.tight_layout()

output_dir = "results"
os.makedirs(output_dir, exist_ok=True)
plt.savefig(os.path.join(output_dir, 'lab4-1.png'))
plt.show()

# 时域宽度关系
print("h[k]的时域宽度为：", len(h))
print("f[k]的时域宽度为：", len(f))
print("y[k]的时域宽度为：", len(y))
print("结论：y[k]的时域宽度等于h[k]和f[k]的时域宽度之和减1，即3 + 4 - 1 = 6。")