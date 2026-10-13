"""
差分方程 | lab4-3.py

作者：oyyp
时间：2025.4.1
学号：23336188

任务：
已知某离散系统的差分方程为
𝑦[k] + 0.5𝑦[k − 1] + 𝑦[k − 2] = f[k] − f[k − 1]，
若输入信号为f[k] = 𝑒^(−2k)𝑢[k]，试编程绘制该系统在0 < k < 20时间
间隔内的零状态响应。
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import lfilter
plt.rcParams['font.sans-serif'] = ['SimHei']  # 显示中文
import os

print("当前工作目录:", os.getcwd())  # 验证路径
output_dir = "results"
os.makedirs(output_dir, exist_ok=True)

# 修复字体和符号显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']    # 使用中文字体
plt.rcParams['axes.unicode_minus'] = False      # 正常显示负号

# 定义系统参数
b = [1, -1]      # 分子系数 (输入侧 f[k] 的系数)
a = [1, 0.5, 1]  # 分母系数 (输出侧 y[k] 的系数)

# 生成时间范围 k=0 到 k=20
k = np.arange(0, 21)  # 包含 0 和 20，共21个点

# 计算输入信号 f[k] = e^(-2k)u[k]
f = np.exp(-2 * k)

# 计算零状态响应 y[k]
y = lfilter(b, a, f)

# 绘制波形
plt.figure(figsize=(10, 5))
plt.stem(k, y, linefmt='b-', markerfmt='bo', basefmt=' ', label='零状态响应')
plt.xticks(np.arange(0, 21, 2))  # 横坐标间隔为2
plt.xlabel('离散时间 k')
plt.ylabel('幅度 y[k]')
plt.title('离散系统的零状态响应 (0 ≤ k ≤ 20)')
plt.grid(True)
plt.legend()

output_dir = "results"
os.makedirs(output_dir, exist_ok=True)
plt.savefig(os.path.join(output_dir, 'lab4-3.png'))
plt.show()