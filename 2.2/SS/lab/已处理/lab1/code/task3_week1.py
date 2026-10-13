#我们将使用Python来生成这段6秒长的声音信号，并分别使用给定的频率值。我们将使用numpy来生成信号数据，并使用sounddevice库来播放生成的声音信号。如果你没有安装sounddevice库，可以通过运行pip install sounddevice来安装它。
import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt

sampling_rate = 8000

t = np.linspace(0, 6, sampling_rate * 6, endpoint=False)


Frequencies = [494, 440, 392, 440, 494, 494]


def generate_signal(F):
    return np.exp(10 * t) * np.sin(2 * np.pi * F * t)

# 生成并播放信号
def play_signal(signal):
    sd.play(signal, sampling_rate)
    sd.wait()

# 绘制信号波形
def plot_signal(signal, title):
    plt.figure(figsize=(12, 4))
    plt.plot(t, signal)
    plt.title(title)
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid(True)
    plt.show()

# 生成并播放每个频率的信号
for i, F in enumerate(Frequencies):
    signal = generate_signal(F)
    plot_signal(signal, f'Signal with Frequency {F} Hz')
    play_signal(signal)
    if i < len(Frequencies) - 1:
        sd.sleep(1000)  # 等待1秒后播放下一个频率的信号


sd.wait()