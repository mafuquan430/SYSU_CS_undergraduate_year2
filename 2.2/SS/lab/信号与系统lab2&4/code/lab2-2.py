"""
贷款利率分析 | lab2-2.py | 15年还清

作者：oyyp
时间：2025.3.26
学号：23336188

任务：
2、假定你想要一笔与 1 中相同的贷款额，若打算在 15 年内还清贷
款，年利率为 8％，每月应该还贷多少？总共付给银行的金额是多少？
"""

# ! 基础函数
def calculate_loan(total_loan, annual_rate, n_months):
    """
    计算等额本息还款方案
    total_loan: 贷款总额
    annual_rate: 年利率（百分比）
    n_months: 贷款月数
    返回：(月供, 总还款额)
    """
    r = annual_rate / 100 / 12  # 月利率
    factor = (1 + r) ** n_months
    x = total_loan * r * factor / (factor - 1)
    return x, x * n_months


# ! 数据准备
P0 = 500000             # 基础50万元
n_15y = 15 * 12         # 180个月
rate_8pct = 8           # 年利率8%


# ! 计算结果
X_monthly, total_pay = calculate_loan(P0, rate_8pct, n_15y)


# ! 输出结果
print(f"\n15年期贷款（利率8%）结果：")
print(f"月供金额：{X_monthly:.2f} 元")
print(f"总还款额：{total_pay/10000:.2f} 万元")