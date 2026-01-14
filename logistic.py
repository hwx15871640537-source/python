import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
# 固定随机种子，保证每次运行结果一致（教学 / 复现实验非常重要）
np.random.seed(42)

# 样本数量
n_samples = 500

# 生成年龄特征（Age）
# 假设年龄服从正态分布：均值 35 岁，标准差 10
age = np.random.normal(loc=35, scale=10, size=n_samples)

# 生成年收入特征（Income）
# 假设年收入服从正态分布：均值 50,000，标准差 15,000
income = np.random.normal(loc=50000, scale=15000, size=n_samples)

# 人为定义一个规则：
# 年龄 < 45 且 收入 > 45000 → 更可能购买
purchase = np.where(
    (age < 45) & (income > 45000),
    1,  # 购买
    0   # 不购买
)

# 将特征和标签整理成一个 DataFrame
data = pd.DataFrame({
    "Age": age,
    "Income": income,
    "Purchase": purchase
})

# 查看前几行数据
data.head()

#可视化
plt.figure(figsize=(8, 6))  # 定义画布大小

# 绘制散点图
# x 轴：年龄
# y 轴：收入
# 颜色：是否购买（0 / 1）
plt.scatter(
    data["Age"],
    data["Income"],
    c=data["Purchase"],
    cmap="bwr",
    alpha=0.6,
    edgecolor="k"
)

plt.title("Binary Classification: Will Purchase?", fontsize=16)
plt.xlabel("Age", fontsize=14)
plt.ylabel("Income", fontsize=14)
plt.colorbar(label="Purchase (1 = Yes, 0 = No)")
plt.grid(alpha=0.5)
plt.show()


