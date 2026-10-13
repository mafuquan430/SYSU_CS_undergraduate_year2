import numpy as np
import matplotlib.pyplot as plt

# 设置图像大小
rows, cols = 200, 200

# 生成垂直方向按正弦信号规律变化的图像
img_vertical = np.zeros((rows, cols))
for i in range(rows):
    img_vertical[i, :] = 255 - (255 * (1 + np.sin(np.pi * i / rows))).astype(np.uint8)

# 生成水平方向按正弦信号规律变化的图像
img_horizontal = np.zeros((rows, cols))
for j in range(cols):
    img_horizontal[:, j] = 255 - (255 * (1 + np.sin(np.pi * j / cols))).astype(np.uint8)

# 生成水平和垂直方向都按正弦信号规律变化的图像
img_both = np.zeros((rows, cols))
for i in range(rows):
    for j in range(cols):
        img_both[i, j] = 255 - (255 * (1 + np.sin(np.pi * i / rows) * np.sin(np.pi * j / cols))).astype(np.uint8)

# 显示图像
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(img_vertical, cmap='gray')
plt.title('Vertical Sine Pattern')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(img_horizontal, cmap='gray')
plt.title('Horizontal Sine Pattern')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(img_both, cmap='gray')
plt.title('Both Directions Sine Pattern')
plt.axis('off')

plt.tight_layout()
plt.show()