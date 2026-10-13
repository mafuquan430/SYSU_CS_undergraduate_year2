# 导入 需要的 library 库
import numpy as np # 科学计算
import matplotlib.pyplot as plt # 画图
import scipy.signal as sg # 导入 scipy 的 signal 库 命名为 sg
import warnings
warnings.filterwarnings("ignore") # 去掉常规警告
# 产生阶跃信号

# 定义单位阶跃函数
def u(t):
    return np.where(t >= 0, 1, 0)

# 定义x(t)
def x(t):
    return u(t) - u(t - 2) + u(t - 0.5) - u(t - 1.5)

# 时间范围
t = np.linspace(-3, 3, 1000)

# 计算x(t)
xt = x(t)

# 计算x(-2t)
xt_neg2t = x(-2 * t)

# 计算x(t/2 + 1)
xt_half_plus_1 = x(t / 2 + 1)

# 计算5x(t)
xt_5 = 5 * x(t)

# 绘图
plt.figure(figsize=(12, 8))

# 绘制x(t)
plt.subplot(2, 2, 1)
plt.plot(t, xt, label='x(t)')
plt.title('x(t)')
plt.xlabel('t')
plt.ylabel('x(t)')
plt.grid(True)
plt.legend()

# 绘制x(-2t)
plt.subplot(2, 2, 2)
plt.plot(t, xt_neg2t, label='x(-2t)')
plt.title('x(-2t)')
plt.xlabel('t')
plt.ylabel('x(-2t)')
plt.grid(True)
plt.legend()

# 绘制x(t/2 + 1)
plt.subplot(2, 2, 3)
plt.plot(t, xt_half_plus_1, label='x(t/2 + 1)')
plt.title('x(t/2 + 1)')
plt.xlabel('t')
plt.ylabel('x(t/2 + 1)')
plt.grid(True)
plt.legend()

# 绘制5x(t)
plt.subplot(2, 2, 4)
plt.plot(t, xt_5, label='5x(t)')
plt.title('5x(t)')
plt.xlabel('t')
plt.ylabel('5x(t)')
plt.grid(True)
plt.legend()

# 调整布局
plt.tight_layout()
plt.show()