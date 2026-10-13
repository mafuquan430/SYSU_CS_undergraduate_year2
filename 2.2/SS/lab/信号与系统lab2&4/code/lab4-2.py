"""
单位脉冲响应波形 | lab4-2.py

作者：oyyp
时间：2025.4.1
学号：23336188

任务：
已知某 LTI 离散系统的差分方程如下：
2𝑦[k] − 𝑦[k − 1] + 3𝑦[k − 2] = f[k] + 2f[k − 2]，
试编程绘制该系统 0~60 时间范围内的单位脉冲响应波形。
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import lfilter
plt.rcParams['font.sans-serif'] = ['SimHei']  # 显示中文
import os

print("当前工作目录:", os.getcwd())  # 验证路径
output_dir = "results"
os.makedirs(output_dir, exist_ok=True)

# 定义系统参数
b = [1, 0, 2]  # 分子系数 (f[k]侧)
a = [2, -1, 3] # 分母系数 (y[k]侧)

# 生成单位脉冲信号δ[k]
k = np.arange(0, 61)  # 时间范围0~60
delta = np.zeros_like(k, dtype=float)
delta[0] = 1.0  # δ[0]=1，其余为0

# 计算单位脉冲响应h[k]
h = lfilter(b, a, delta)

# 绘制波形
plt.figure(figsize=(10, 4))
plt.stem(k, h, linefmt='b-', markerfmt='bo', basefmt=' ')
plt.xticks(np.arange(0, 61, 5))  # 横坐标间隔为5
plt.xlabel('时间 k')
plt.ylabel('幅度 h[k]')
plt.title('LTI离散系统的单位脉冲响应 (0 ≤ k ≤ 60)')
plt.grid(True)

output_dir = "results"
os.makedirs(output_dir, exist_ok=True)
plt.savefig(os.path.join(output_dir, 'lab4-2.png'))
plt.show()