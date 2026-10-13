import numpy as np
import matplotlib.pyplot as plt

def u(t):
    return np.where(t >= 0, 1, 0)


def f(t):
    return (1 + t/3) * (u(t + 3) - u(t - 1))

# 定义变换后的信号
def f_t_plus_2(t):
    return f(t + 2)

def f_t_minus_2(t):
    return f(t - 2)

def f_minus_t(t):
    return f(-t)

def f_2t(t):
    return f(2 * t)

def negative_f(t):
    return -f(t)

def f_t_times_sin(omega, t):
    return f(t) * np.sin(omega * t)

# 绘图函数
def plot_signals(signals, labels, title, x_label, y_label, t_range):
    plt.figure(figsize=(10, 6))
    for signal, label in zip(signals, labels):
        plt.plot(t_range, signal(t_range), label=label)
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.legend()
    plt.grid(True)
    plt.show()

# 定义时间范围
t_range = np.linspace(-5, 5, 400)

# 绘制原始信号和变换后的信号
plot_signals([f, f_t_plus_2, f_t_minus_2, f_minus_t, f_2t, negative_f, lambda t: f_t_times_sin(2 * np.pi, t)],
            ['f(t)', 'f(t+2)', 'f(t-2)', 'f(-t)', 'f(2t)', '-f(t)', 'f(t)sin(2πt)'],
            'Signal Transformations', 'Time (t)', 'Amplitude', t_range)