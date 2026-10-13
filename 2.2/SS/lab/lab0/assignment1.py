import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sg

# 忽略常规警告
import warnings
warnings.filterwarnings("ignore")

# 设置 Matplotlib 支持中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置字体为黑体，支持中文
plt.rcParams['axes.unicode_minus'] = False  # 正确显示负号

# 创建一个大图，增加图形的大小
plt.figure(figsize=(20, 30))

# 1. 连续阶跃信号
plt.subplot(6, 2, 1)
t = np.linspace(-1, 1, 500, endpoint=False)
plt.plot(t, np.array(t > 0, dtype=np.int), label='连续阶跃信号')
plt.title('连续阶跃信号')
plt.grid()
plt.ylim(-0.5, 1.5)
plt.legend()

# 2. 连续指数信号
plt.subplot(6, 2, 2)
t = np.linspace(0, 5, 5000, endpoint=False)
plt.plot(t, 2 * np.exp(-1 * t), label='连续指数信号')
plt.title('连续指数信号')
plt.grid()
plt.legend()

# 3. 连续正弦信号
plt.subplot(6, 2, 3)
t = np.linspace(0, 1, 500, endpoint=False)
A = 1
phi = np.pi / 6
fre = 10
plt.plot(t, A * np.sin(t * 2 * np.pi * fre + phi), label='连续正弦信号')
plt.title('连续正弦信号')
plt.grid()
plt.legend()

# 4. 连续矩形脉冲信号
plt.subplot(6, 2, 4)
def rect_wave(t, c, c0):
    if t >= (c + c0):
        r = 0.0
    elif t < c0:
        r = 0.0
    else:
        r = 1
    return r
x = np.linspace(-4, 8, 1000)
y = np.array([rect_wave(t, 4.0, -2.0) for t in x])
plt.plot(x, y, label='连续矩形脉冲信号')
plt.title('连续矩形脉冲信号')
plt.ylim(-0.2, 1.2)
plt.grid()
plt.legend()

# 5. 连续周期矩形波信号
plt.subplot(6, 2, 5)
t = np.linspace(0, 1, 500, endpoint=False)
plt.plot(t, sg.square(2 * np.pi * 5 * t), label='连续周期矩形波信号')
plt.title('连续周期矩形波信号')
plt.ylim(-2, 2)
plt.grid()
plt.legend()

# 6. 连续抽样信号
plt.subplot(6, 2, 6)
t = np.linspace(-10, 10, 500, endpoint=False)
plt.plot(t, np.sinc(t), label='连续抽样信号')
plt.title('连续抽样信号')
plt.grid()
plt.legend()

# 7. 单位脉冲序列
plt.subplot(6, 2, 7)
n = np.linspace(-4, 21, 25, endpoint=False)
x = np.append(np.zeros((1, 7)), np.ones((1, 1)))
x = np.append(x, np.zeros((1, 17)))
plt.stem(n, x, use_line_collection=True, label='单位脉冲序列')
plt.title('单位脉冲序列')
plt.grid()
plt.legend()

# 8. 单位阶跃序列
plt.subplot(6, 2, 8)
n = np.linspace(-4, 21, 25, endpoint=False)
x = np.append(np.zeros((1, 7)), np.ones((1, 18)))
plt.stem(n, x, use_line_collection=True, label='单位阶跃序列')
plt.title('单位阶跃序列')
plt.grid()
plt.legend()

# 9. 离散指数序列
plt.subplot(6, 2, 9)
n = np.linspace(-4, 21, 25, endpoint=False)
x = 0.3 * np.power(1 / 2, n)
plt.stem(n, x, use_line_collection=True, label='离散指数序列')
plt.title('离散指数序列')
plt.grid()
plt.legend()

# 10. 正弦序列
plt.subplot(6, 2, 10)
n = np.linspace(-50, 51, 101, endpoint=False)
omega = np.pi / 10
x = 0.3 * np.sin(omega * n + np.pi / 5)
plt.stem(n, x, use_line_collection=True, label='正弦序列')
plt.title('正弦序列')
plt.grid()
plt.legend()

# 11. 离散周期矩形波序列
plt.subplot(6, 2, 11)
n = np.linspace(-10, 11, 21, endpoint=False)
rad = np.pi / 4
plt.stem(n, sg.square(rad * n, 0.5), use_line_collection=True, label='离散周期矩形波序列')
plt.title('离散周期矩形波序列')
plt.xticks(np.arange(-10, 10, step=5.0))
plt.grid()
plt.legend()

# 调整布局，增加子图之间的间距
plt.tight_layout(pad=3.0)  # 增加子图之间的间距
plt.show()