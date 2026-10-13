import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import Rectangle
import matplotlib.font_manager as fm

# 基本参数
T = 2
omega0 = np.pi
t = np.linspace(-1.5, 1.5, 1000)  # 一个周期范围

def F(n):
    """矩形脉冲信号的傅里叶系数"""
    if n == 0:
        return 0.5
    else:
        return np.sin(n * np.pi / 2) / (n * np.pi)

def G(n):
    """三角波信号的傅里叶系数"""
    if n % 2 == 0:
        return 0
    else:
        return 8 / (np.pi**2 * n**2)

def f_M(t, M):
    result = np.zeros_like(t, dtype=complex)
    for n in range(-M, M + 1):
        result += F(n) * np.exp(1j * n * omega0 * t)
    return result.real  # 取实部

def g_M(t, M):
    result = np.zeros_like(t, dtype=complex)
    for n in range(-M, M + 1):
        result += G(n) * np.exp(1j * n * omega0 * t)
    return result.real  # 取实部

# 取不同 M 值绘图
M_values = [1, 7, 29, 99]

plt.figure(figsize=(12, 8))
for i, M in enumerate(M_values, 1):
    plt.subplot(4, 2, 2*i - 1)
    plt.plot(t, f_M(t, M), label=f"$f_{{{M}}}(t)$")
    plt.title(f" M={M}")
    plt.grid(True)
    plt.ylim(-0.5, 1.5)
    plt.legend()

    plt.subplot(4, 2, 2*i)
    plt.plot(t, g_M(t, M), color='orange', label=f"$g_{{{M}}}(t)$")
    plt.title(f" M={M}")
    plt.grid(True)
    plt.ylim(-4, 4)
    plt.legend()

plt.tight_layout()
# 保存结果图像
plt.savefig('../figures/ques2_result.png', dpi=300, bbox_inches='tight')
plt.show()

# 将代码保存为图像
# 读取当前文件
with open(__file__, 'r', encoding='utf-8') as file:
    code_content = file.read()

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  
plt.rcParams['axes.unicode_minus'] = False

fig = plt.figure(figsize=(10, 14))
ax = fig.add_subplot(111)
ax.axis('off')

# 添加代码文本
font_prop = fm.FontProperties(family='monospace', size=9)
ax.text(0.05, 0.95, code_content, transform=ax.transAxes, 
        fontproperties=font_prop,
        verticalalignment='top', wrap=True)

# 保存代码图像
plt.savefig('../figures/ques2-code.png', dpi=300, bbox_inches='tight', 
            pad_inches=0.1, facecolor='white')
plt.close()
