# 竹简缀合识别系统技术文档

## 📋 目录
- [系统概述](#系统概述)
- [文件结构](#文件结构)
- [核心模块详解](#核心模块详解)
- [数据读取流程](#数据读取流程)
- [图像处理流程](#图像处理流程)
- [模型架构详解](#模型架构详解)
- [训练流程](#训练流程)
- [模型评估](#模型评估)
- [正确率计算](#正确率计算)
- [使用指南](#使用指南)

---

## 🔍 系统概述

竹简缀合识别系统是一个基于深度学习的智能识别系统，专门用于判断竹简残片是否可以缀合。系统采用孪生神经网络架构，结合ResNet50特征提取器、注意力机制和多特征融合技术，实现高精度的缀合识别。

### 核心功能
- **数据处理**: 从Excel文件读取缀合关系，匹配对应图片
- **图像预处理**: 关键区域提取、边缘增强、数据增强
- **模型训练**: 孪生神经网络训练，支持GPU加速
- **模型评估**: 准确率、F1分数等多维度评估
- **可视化**: 训练过程的四张独立折线图

---

## 📁 文件结构

```
code/
├── main.py                    # 🎯 主入口脚本
├── bamboo_slip_matcher.py     # 🧠 核心深度学习模块
├── completeness_detector.py   # 🔍 完整性检测模块
├── config.json                # ⚙️ 配置文件
├── requirements.txt           # 📦 依赖包列表
├── run.bat                    # 💻 Windows启动脚本
└── README.md                  # 📖 使用说明
```

---

## 🧠 核心模块详解

### 1. `bamboo_slip_matcher.py` - 深度学习核心模块

#### 1.1 `BambooSlipImageProcessor` 类 - 图像处理专家

```python
class BambooSlipImageProcessor:
    """竹简图像处理器 - 负责所有图像预处理操作"""
```

**核心方法：**

| 方法名 | 功能 | 技术要点 |
|--------|------|----------|
| `preprocess_bamboo_image()` | 主预处理管道 | BGR→RGB转换、尺寸标准化、关键区域提取、边缘增强 |
| `_enhance_edge_features()` | Sobel边缘增强 | X/Y方向梯度计算、幅值融合、加权混合 |
| `detect_completeness()` | 完整性初判 | Canny边缘检测、轮廓分析、断口位置判断 |
| `extract_edge_features()` | 边缘特征提取 | 512维特征向量、轮廓几何特征 |
| `extract_texture_features()` | 纹理特征提取 | LBP局部二值模式、256维直方图特征 |

#### 1.2 `BambooSlipDataProcessor` 类 - 数据集构建专家

```python
class BambooSlipDataProcessor:
    """竹简数据处理器 - 负责数据读取和配对生成"""
```

**核心方法：**

| 方法名 | 功能 | 技术要点 |
|--------|------|----------|
| `load_excel_data()` | Excel数据读取 | 专门读取"上下拼"sheet，处理缀合组信息 |
| `extract_image_pairs()` | 图片对提取 | 相邻两两配对策略，避免全排列组合 |
| `find_image_files()` | 图片文件匹配 | 正则表达式匹配，支持前缀后缀处理 |
| `create_negative_samples()` | 负样本生成 | 随机配对生成，确保样本平衡 |

#### 1.3 `BambooSlipDataset` 类 - PyTorch数据集

```python
class BambooSlipDataset(Dataset):
    """竹简数据集 - 支持数据增强的PyTorch数据集"""
```

**数据增强策略：**
- 随机水平翻转 (50%概率)
- 随机旋转 (±10°)
- 亮度/对比度抖动 (±20%)
- 仿射剪切变换 (10°)

#### 1.4 `SiameseNetwork` 类 - 孪生神经网络

```python
class SiameseNetwork(nn.Module):
    """优化的孪生网络 - ResNet50 + 注意力机制 + 特征融合"""
```

**网络架构：**
1. **特征提取器**: 预训练ResNet50 (去除最后分类层)
2. **特征映射**: 2048维 → 256维 (含BatchNorm+Dropout)
3. **注意力机制**: 学习特征重要性权重
4. **特征融合**: feat1+feat2+diff+mul → 相似度分数

#### 1.5 `BambooSlipMatcher` 类 - 训练和推理引擎

```python
class BambooSlipMatcher:
    """竹简缀合匹配器 - 完整的训练和推理系统"""
```

**核心功能：**
- AdamW优化器 + 权重衰减正则化
- ReduceLROnPlateau学习率调度
- 早停机制防止过拟合
- 动态batch_size调整

### 2. `main.py` - 系统集成模块

#### 2.1 `BambooSlipAnalysisSystem` 类 - 系统主控制器

```python
class BambooSlipAnalysisSystem:
    """竹简分析系统主类 - 整合所有功能模块"""
```

**核心方法：**

| 方法名 | 功能 | 输入/输出 |
|--------|------|-----------|
| `prepare_training_data()` | 准备训练数据 | Excel+图片 → 配对数据 |
| `train_matching_model()` | 训练缀合模型 | 配对数据 → 训练好的模型 |
| `predict_matching()` | 预测缀合关系 | 两张图片 → 相似度分数 |
| `analyze_completeness()` | 完整性分析 | 图片目录 → 完整性报告 |

### 3. `completeness_detector.py` - 完整性检测模块

#### 3.1 `CompletenessDetector` 类 - 完整性分析专家

```python
class CompletenessDetector:
    """竹简完整性检测器 - 传统图像分析方法"""
```

**分析指标：**
- 轮廓规律性分析
- 边缘平滑度检测  
- 长宽比评估
- 断口位置识别

---

## 📊 数据读取流程

### 步骤1：Excel数据读取

```python
def load_excel_data(self):
    # 只读取"上下拼"sheet（主要训练数据集）
    df = pd.read_excel(self.excel_path, sheet_name='上下拼')
```

**Excel数据结构：**
- **A列**: 缀合组号 (如: ZH1, ZH2, ZH3...)
- **B-F列**: 简号序列 (如: 9-282, 9-283, 9-284...)

### 步骤2：图片对提取

```python
def extract_image_pairs(self, df):
    # 相邻两两配对策略
    for i in range(len(slip_ids) - 1):
        pairs.append({
            'slip1': slip_ids[i],      # 上面的简
            'slip2': slip_ids[i + 1],  # 下面的简
            'label': 1,                # 正样本标签
            'position': 'vertical'     # 上下拼接
        })
```

**配对策略说明：**
- 采用**相邻两两配对**而非全排列
- 更好地体现断口特征的连续性
- 避免组合爆炸，提高训练效率

### 步骤3：图片文件匹配

```python
def find_image_files(self, bamboo_id):
    # 提取数字ID（"9-282" → "282"）
    numeric_id = bamboo_id.split('-')[-1]
    
    # 正则匹配：支持后缀（如 "282_a.jpg", "282_b.jpg"）
    pattern = re.compile(f"^{numeric_id}(?:_[a-zA-Z0-9]+)?$")
```

**文件匹配特点：**
- 支持前缀处理 ("9-282" → "282")
- 支持后缀匹配 ("282_a.jpg", "282_b.jpg")
- 递归搜索子目录
- 支持多种图片格式 (.jpg, .jpeg, .png)

### 步骤4：负样本生成

```python
def create_negative_samples(self, positive_pairs, ratio=1.0):
    # 随机配对生成负样本
    while len(negative_pairs) < num_negative:
        slip1 = random.choice(all_slips)
        slip2 = random.choice(all_slips)
        
        # 确保不是正样本且两简不同
        if slip1 != slip2 and not is_positive_pair:
            negative_pairs.append({
                'slip1': slip1,
                'slip2': slip2,
                'label': 0,  # 负样本标签
            })
```

---

## 🖼️ 图像处理流程

### 处理管道概览

```
原始图片 → 色彩转换 → 尺寸调整 → 关键区域提取 → 边缘增强 → 归一化 → 数据增强
```

### 步骤1：基础预处理

```python
def preprocess_bamboo_image(self, image_path, target_size=(256, 512)):
    # 1. 色彩空间转换：BGR → RGB
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # 2. 尺寸标准化：调整为256x512
    image = cv2.resize(image, target_size)
```

### 步骤2：关键区域提取

```python
if extract_key_regions:
    height = image.shape[0]
    crop_height = height // 3
    
    # 只保留上下1/3区域（断口位置）
    top_region = image[:crop_height, :]      # 上断口
    bottom_region = image[-crop_height:, :] # 下断口
    image = np.vstack([top_region, bottom_region])  # 重新拼接
```

**关键区域提取原理：**
- 竹简的断口主要位于上下两端
- 提取上下各1/3区域，忽略中间完整部分
- 大幅减少无关信息，聚焦断口特征

### 步骤3：Sobel边缘增强

```python
def _enhance_edge_features(self, image):
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    
    # Sobel算子：X和Y方向梯度
    sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    
    # 计算梯度幅值：√(Gx² + Gy²)
    edge_magnitude = np.sqrt(sobel_x**2 + sobel_y**2)
    
    # 与原图加权融合：70%原图 + 30%边缘
    enhanced_image = cv2.addWeighted(image, 0.7, edge_magnitude_3ch, 0.3, 0)
```

**边缘增强效果：**
- 突出断口边缘纹理
- 保留原始色彩信息
- 提高特征判别性

### 步骤4：数据增强（训练时）

```python
if augment:
    self.augment_transform = transforms.Compose([
        transforms.RandomHorizontalFlip(p=0.5),      # 50%概率水平翻转
        transforms.RandomRotation(degrees=10),       # ±10°随机旋转
        transforms.ColorJitter(brightness=0.2, contrast=0.2),  # 亮度/对比度抖动
        transforms.RandomAffine(degrees=0, shear=10),  # 仿射剪切变换
    ])
```

---

## 🏗️ 模型架构详解

### 网络结构图

```
Input Images (Pair)
        ↓
┌─────────────────┐    ┌─────────────────┐
│  Image 1        │    │  Image 2        │
│  [3,512,256]    │    │  [3,512,256]    │
└─────────────────┘    └─────────────────┘
        ↓                       ↓
┌─────────────────────────────────────────┐
│       ResNet50 Feature Extractor        │
│           (Pretrained)                  │
└─────────────────────────────────────────┘
        ↓                       ↓
┌─────────────────┐    ┌─────────────────┐
│   feat1         │    │   feat2         │
│   [2048]        │    │   [2048]        │
└─────────────────┘    └─────────────────┘
        ↓                       ↓
┌─────────────────────────────────────────┐
│         Embedding Layer                 │
│      2048 → 512 → 256                  │
└─────────────────────────────────────────┘
        ↓                       ↓
┌─────────────────┐    ┌─────────────────┐
│   embed1        │    │   embed2        │
│   [256]         │    │   [256]         │
└─────────────────┘    └─────────────────┘
        ↓                       ↓
┌─────────────────────────────────────────┐
│         Attention Mechanism             │
│          256 → 128 → 1                 │
└─────────────────────────────────────────┘
        ↓                       ↓
┌─────────────────┐    ┌─────────────────┐
│  weighted1      │    │  weighted2      │
│   [256]         │    │   [256]         │
└─────────────────┘    └─────────────────┘
        ↓                       ↓
┌─────────────────────────────────────────┐
│         Feature Fusion                  │
│   [feat1, feat2, diff, mul]            │
│           [1024]                        │
└─────────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────┐
│       Similarity Prediction            │
│      1024 → 256 → 128 → 1             │
└─────────────────────────────────────────┘
        ↓
   Similarity Score [0,1]
```

### 关键组件详解

#### 1. 特征提取器 (ResNet50)

```python
# 使用预训练的ResNet50，移除最后的分类层
resnet = models.resnet50(pretrained=True)
self.feature_extractor = nn.Sequential(*list(resnet.children())[:-1])
```

**优势：**
- 预训练权重提供强大的特征表示能力
- 2048维高级语义特征
- 适合图像相似度任务

#### 2. 特征映射层

```python
self.embedding = nn.Sequential(
    nn.Linear(2048, 512),    # 降维
    nn.BatchNorm1d(512),     # 归一化
    nn.ReLU(),               # 激活
    nn.Dropout(0.5),         # 正则化
    nn.Linear(512, 256)      # 进一步压缩
)
```

**作用：**
- 降维减少计算量
- BatchNorm稳定训练
- Dropout防止过拟合

#### 3. 注意力机制

```python
self.attention = nn.Sequential(
    nn.Linear(256, 128),
    nn.ReLU(),
    nn.Linear(128, 1),
    nn.Sigmoid()  # 输出0-1权重
)
```

**原理：**
- 学习特征的重要性权重
- 突出关键特征，抑制噪声
- 提高模型的判别能力

#### 4. 特征融合

```python
# 连接特征向量和它们的差异/乘积
diff = torch.abs(feat1_weighted - feat2_weighted)  # 特征差异
mul = feat1_weighted * feat2_weighted              # 特征相似性

# 融合所有特征信息
fused = torch.cat([feat1_weighted, feat2_weighted, diff, mul], dim=1)
```

**融合策略：**
- **feat1, feat2**: 原始特征
- **diff**: 特征差异 (不相似度)
- **mul**: 特征乘积 (相似度)
- 四种特征组合提供丰富的关系信息

---

## 🎓 训练流程

### 训练配置

| 参数 | 值 | 说明 |
|------|-----|------|
| **epochs** | 10 | 训练轮数 |
| **batch_size** | 10 | 批次大小 |
| **learning_rate** | 0.0001 | 学习率 |
| **optimizer** | AdamW | 优化器 |
| **weight_decay** | 1e-4 | 权重衰减 |
| **validation_split** | 0.2 | 验证集比例 |

### 训练循环详解

```python
def train(self, train_loader, val_loader, epochs=10, lr=0.0001):
    # 优化器：AdamW（权重衰减正则化）
    optimizer = optim.AdamW(
        self.model.parameters(), 
        lr=lr, 
        weight_decay=1e-4
    )
    
    # 学习率调度：验证损失不降时减半
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode='min', factor=0.5, patience=3
    )
    
    for epoch in range(epochs):
        # 训练阶段
        self.model.train()
        total_loss = 0
        correct = 0
        total = 0
        
        for img1, img2, labels in train_loader:
            optimizer.zero_grad()
            
            # 前向传播
            outputs, feat1, feat2 = self.model(img1, img2)
            
            # 损失计算：二元交叉熵
            loss = nn.functional.binary_cross_entropy(outputs, labels.float())
            
            # 反向传播
            loss.backward()
            optimizer.step()
            
            # 统计准确率
            predicted = (outputs > 0.5).float()
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
        
        # 验证阶段
        val_acc, val_f1 = self.evaluate(val_loader)
        scheduler.step(loss)  # 根据损失调整学习率
```

### 损失函数

```python
class ContrastiveLoss(nn.Module):
    def forward(self, output, feat1, feat2, target):
        # 二元交叉熵损失（BCE）
        loss_bce = nn.functional.binary_cross_entropy(
            output.view_as(target), 
            target.float()
        )
        return loss_bce
```

**BCE损失公式：**
```
L = -[y*log(p) + (1-y)*log(1-p)]
```
- y: 真实标签 (0或1)
- p: 模型预测概率

### 训练优化策略

#### 1. 动态batch_size调整

```python
def _adjust_batch_size(self, dataloader, min_batch_size=2):
    if len(dataloader.dataset) == 1:
        # 创建新的DataLoader避免单样本批次
        new_dataloader = DataLoader(
            dataloader.dataset, 
            batch_size=min_batch_size,
            drop_last=True
        )
        return new_dataloader
    return dataloader
```

#### 2. 早停机制

```python
# 保存最佳模型
if val_acc > best_val_acc:
    best_val_acc = val_acc
    if save_path:
        self.save_model(save_path)
```

#### 3. 学习率调度

```python
scheduler = optim.lr_scheduler.ReduceLROnPlateau(
    optimizer, mode='min', factor=0.5, patience=3, verbose=True
)
```

---

## 📈 模型评估

### 评估指标

| 指标 | 计算方式 | 意义 |
|------|----------|------|
| **Accuracy** | (TP+TN)/(TP+TN+FP+FN) | 总体准确率 |
| **F1 Score** | 2×(Precision×Recall)/(Precision+Recall) | 精确度和召回率的调和平均 |
| **Precision** | TP/(TP+FP) | 预测为正的样本中实际为正的比例 |
| **Recall** | TP/(TP+FN) | 实际为正的样本中被正确预测的比例 |

### 评估函数实现

```python
def evaluate(self, data_loader):
    self.model.eval()
    all_predictions = []
    all_labels = []
    
    with torch.no_grad():
        for img1, img2, labels in data_loader:
            # 前向传播
            outputs, _, _ = self.model(img1, img2)
            
            # 预测：概率>0.5为正类
            predicted = (outputs > 0.5).float()
            
            all_predictions.extend(predicted.cpu().numpy())
            all_labels.extend(labels.cpu().numpy())
    
    # 计算指标
    accuracy = accuracy_score(all_labels, all_predictions)
    f1 = f1_score(all_labels, all_predictions)
    
    return accuracy * 100, f1  # 返回百分比准确率和F1分数
```

### 混淆矩阵分析

```
              预测结果
              正类   负类
真实  正类    TP    FN
结果  负类    FP    TN
```

- **TP (True Positive)**: 正确预测为可缀合
- **TN (True Negative)**: 正确预测为不可缀合  
- **FP (False Positive)**: 错误预测为可缀合
- **FN (False Negative)**: 错误预测为不可缀合

---

## 🧮 正确率计算

### 1. 训练过程中的准确率

```python
# 批次准确率计算
for batch_idx, (img1, img2, labels) in enumerate(train_loader):
    outputs, _, _ = self.model(img1, img2)
    
    # 二值化预测：sigmoid输出>0.5判为正类(1)，否则负类(0)
    predicted = (outputs > 0.5).float()
    
    # 批次统计
    total += labels.size(0)                      # 累计样本数
    correct += (predicted == labels).sum().item()  # 累计正确数
    
    # 当前准确率
    current_acc = 100 * correct / total
```

### 2. 验证准确率计算

```python
from sklearn.metrics import accuracy_score, f1_score

# 收集所有预测和标签
all_predictions = []
all_labels = []

for img1, img2, labels in val_loader:
    outputs, _, _ = self.model(img1, img2)
    predicted = (outputs > 0.5).float()
    
    all_predictions.extend(predicted.cpu().numpy())
    all_labels.extend(labels.cpu().numpy())

# 计算总体指标
accuracy = accuracy_score(all_labels, all_predictions)  # 总体准确率
f1 = f1_score(all_labels, all_predictions)              # F1分数
```

### 3. 预测置信度

```python
def predict(self, img1_path, img2_path, processor):
    # 预处理图像
    img1 = processor.preprocess_image(img1_path)
    img2 = processor.preprocess_image(img2_path)
    
    # 模型推理
    with torch.no_grad():
        similarity, _, _ = self.model(img1, img2)
        confidence = similarity.item()  # 获取置信度分数 [0,1]
    
    # 判断结果
    result = "可以缀合" if confidence > 0.5 else "不可缀合"
    
    return confidence, result
```

**置信度解释：**
- **0.0-0.5**: 不可缀合（越接近0越确定）
- **0.5-1.0**: 可以缀合（越接近1越确定）
- **阈值0.5**: 分类边界

---

## 📊 训练可视化

### 四张独立图表

系统会自动生成四张高质量的训练可视化图表：

```python
def plot_training_history(train_losses, train_accuracies, val_accuracies, val_f1_scores):
    # 1. 训练损失图
    plt.figure(figsize=(8, 6))
    plt.plot(epochs, train_losses, 'b-', linewidth=3, marker='o')
    plt.title('Training Loss')
    plt.savefig(f"{base_path}_train_loss.png", dpi=300)
    
    # 2. 训练准确率图
    plt.figure(figsize=(8, 6))
    plt.plot(epochs, train_accuracies, 'g-', linewidth=3, marker='s')
    plt.title('Training Accuracy')
    plt.savefig(f"{base_path}_train_accuracy.png", dpi=300)
    
    # 3. 验证准确率图
    plt.figure(figsize=(8, 6))
    plt.plot(epochs, val_accuracies, 'r-', linewidth=3, marker='^')
    plt.title('Validation Accuracy')
    plt.savefig(f"{base_path}_val_accuracy.png", dpi=300)
    
    # 4. F1分数图
    plt.figure(figsize=(8, 6))
    plt.plot(epochs, val_f1_scores, 'm-', linewidth=3, marker='d')
    plt.title('F1 Score')
    plt.savefig(f"{base_path}_f1_score.png", dpi=300)
```

**输出文件：**
- `training_history_optimized_train_loss.png` - 训练损失曲线
- `training_history_optimized_train_accuracy.png` - 训练准确率曲线
- `training_history_optimized_val_accuracy.png` - 验证准确率曲线
- `training_history_optimized_f1_score.png` - F1分数曲线

---

## 🚀 使用指南

### 快速开始

#### 1. 环境准备

```bash
# 安装依赖
pip install -r requirements.txt

# 检查数据结构
ai_final/
├── yizhuihe/              # 已缀合竹简图片
├── zhuihetongji.xlsx      # 缀合统计表
├── code/                  # 代码目录
└── results/               # 输出结果（自动创建）
```

#### 2. 训练模型

```bash
# 方式1：直接训练（推荐）
cd e:\ai_final\code
python main.py

# 方式2：使用启动脚本
run.bat

# 方式3：直接运行核心模块
python bamboo_slip_matcher.py
```

#### 3. 自定义参数

```bash
# 调整训练参数
python main.py --epochs 20 --batch_size 16 --lr 0.001

# 使用配置文件
python main.py --config custom_config.json
```

### 输出结果

#### 训练完成后会生成：

1. **模型文件**：
   - `results/bamboo_slip_model_optimized.pth` - 训练好的模型

2. **可视化图表**：
   - `results/training_history_optimized_train_loss.png`
   - `results/training_history_optimized_train_accuracy.png`
   - `results/training_history_optimized_val_accuracy.png`
   - `results/training_history_optimized_f1_score.png`

3. **训练结果**：
   - `results/training_results_optimized.json` - 详细训练统计

### 运行模式

| 模式 | 命令 | 功能 |
|------|------|------|
| **训练模式** (默认) | `python main.py` | 只训练模型，生成可视化图表 |
| **分析模式** | `python main.py --mode analyze` | 分析指定目录的完整性 |
| **预测模式** | `python main.py --mode predict --img1 a.jpg --img2 b.jpg` | 预测两张图片是否可缀合 |
| **综合模式** | `python main.py --mode comprehensive` | 完整性分析+缀合分析 |

---

## 🔧 技术特点

### 创新点

1. **相邻两两配对策略**: 避免全排列组合爆炸，更好体现断口连续性
2. **关键区域提取**: 聚焦上下1/3断口区域，减少无关信息干扰
3. **多特征融合**: feat1+feat2+diff+mul四种特征组合
4. **注意力机制**: 自适应学习特征重要性权重
5. **Sobel边缘增强**: 突出断口纹理特征

### 优化策略

1. **数据增强**: 翻转、旋转、亮度调整、仿射变换
2. **动态batch_size**: 自动调整避免单样本批次
3. **学习率调度**: 验证损失停滞时自动降低学习率
4. **早停机制**: 防止过拟合，保存最佳模型
5. **权重衰减**: L2正则化防止参数过大

### 技术栈

- **深度学习**: PyTorch + torchvision
- **图像处理**: OpenCV (边缘检测、轮廓分析)
- **特征提取**: ResNet50预训练 + LBP纹理 + Sobel边缘
- **数据处理**: pandas + scikit-learn
- **可视化**: matplotlib (高质量图表输出)

---

## 📝 结语

本系统采用现代深度学习技术，结合传统图像处理方法，实现了高精度的竹简缀合识别。通过合理的数据处理流程、优化的神经网络架构和完善的训练策略，为古文献数字化研究提供了强有力的技术支持。

系统具有良好的可扩展性和实用性，可以应用于其他类似的文物拼接和修复任务。未来可以进一步扩展支持更多的文物类型和更复杂的缀合关系识别。
