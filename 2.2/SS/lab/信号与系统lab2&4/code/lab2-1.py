"""
贷款利率分析-30年金额 | lab2-1.py

作者：oyyp
时间：2025.3.26
学号：23336188

任务：
考虑差分方程p[n] = p[n-1] + r * p[n-1] - X，其中𝑝[𝑛]是在
时间𝑛的还贷本金，𝑟是还贷周期的利率，𝑋是周期贷款还款额。
1、假定你想要买一幢房子，需要向银行贷款 50 万人民币，在𝑛 = 
60, 72, . . . , 360个月，年利率分别为 5％，6％，……, 30％，
试编程绘制𝑋对𝑛的趋势图形，并计算在 30 年内总共付给银行的金额
是多少？
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']  # 显示中文
import os

print("当前工作目录:", os.getcwd())  # 验证路径
output_dir = "results"
os.makedirs(output_dir, exist_ok=True)

# ! 基础函数
def calculate_loan(total_loan, annual_rate, n_months):
    """
    # 计算等额本息还款方案

    ## 参数
    - total_loan: 贷款总额
    - annual_rate: 年利率（百分比）
    - n_months: 贷款月数
    
    ## 返回
    - 月供, 总还款额
    """
    r = annual_rate / 100 / 12  # 月利率
    factor = (1 + r) ** n_months
    x = total_loan * r * factor / (factor - 1)
    return x, x * n_months

# ! 数据准备
loan_total = 500000  # 贷款总额50万
loan_terms = np.arange(60, 360 + 12, 12)  # 60,72,...,360个月（共26个）
interest_rates = np.arange(5, 31)    # 5%到30%增长的年利率

# 创建结果矩阵
results = []
for n, rate in zip(loan_terms, interest_rates):
    X, total = calculate_loan(loan_total, rate, n)
    results.append({
        '期限(月)': n,
        '年利率(%)': rate,
        '月供(元)': round(X, 2),
        '总还款(万元)': round(total / 10000, 2)
    })
df = pd.DataFrame(results)


# ! 可视化
# 创建画布
plt.figure(figsize=(10, 6)) # 设置画布大小，宽10高6，单位英寸

# 绘制月供随期限变化的趋势（利率同步递增）
plt.figure(figsize=(10, 6))
plt.plot(df['期限(月)'], df['月供(元)'], 'b-', marker='o', markersize=4)
plt.title('月供随贷款期限及递增利率的变化趋势', fontsize=14)
plt.xlabel('贷款期限（月）', fontsize=12)
plt.ylabel('月供金额（元）', fontsize=12)
plt.xticks(np.arange(60, 361, 60), ['5年','10年','15年','20年','25年','30年'])
plt.grid(True, alpha=0.3)
plt.tight_layout()

# 保存图表
output_dir = "results"
os.makedirs(output_dir, exist_ok=True)
plt.savefig(os.path.join(output_dir, 'loan_analysis_corrected.png'))
plt.show()


# ! 输出结果
# 输出30年期限总还款额
print("\n30年贷款总还款金额分析：")
print(df[df['期限(月)'] == 360][['年利率(%)', '总还款(万元)']]
      .set_index('年利率(%)').T.to_markdown())