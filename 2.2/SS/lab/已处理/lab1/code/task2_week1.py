import numpy as np
import matplotlib.pyplot as plt

# 设置采样率
sampling_rate = 8000

# 定义时间范围，1秒内采样
t = np.linspace(0, 1, sampling_rate, endpoint=False)

# 定义信号
f1 = np.sin(2 * np.pi * 440 * t)
f2 = np.exp(10 * t) * np.sin(2 * np.pi * 440 * t)
f3 = np.exp(-10 * t) * np.sin(2 * np.pi * 440 * t)

# 创建一个 2x1 的子图矩阵
fig, axs = plt.subplots(2, 1, figsize=(10, 10))

# 在第一个子图中绘制 f1 和 f3
axs[0].plot(t, f1, label='f1(t) = sin(2π × 440t)')
axs[0].plot(t, f3, label='f3(t) = exp(-10t) sin(2π × 440t)')
axs[0].set_title('Signal Waveforms - f1 and f3    8000Hz')
axs[0].set_xlabel('Time (s)')
axs[0].set_ylabel('Amplitude')
axs[0].set_ylim([-1.5, 1.5])  # 设置y轴范围
axs[0].legend()
axs[0].grid(True)

# 在第二个子图中绘制所有三个信号
axs[1].plot(t, f1, label='f1(t) = sin(2π × 440t)')
axs[1].plot(t, f2, label='f2(t) = exp(10t) sin(2π × 440t)')
axs[1].plot(t, f3, label='f3(t) = exp(-10t) sin(2π × 440t)')

axs[1].set_xlabel('Time (s)')
axs[1].set_ylabel('Amplitude')
axs[1].legend()
axs[1].grid(True)

# 调整子图之间的间距
plt.tight_layout()

# 显示图表
plt.show()