import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 设置全局字体配置
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# 生成模拟数据
np.random.seed(42)
data = pd.DataFrame({
    '年龄': np.random.normal(60, 15, 100),
    '康复评分': np.random.normal(70, 20, 100),
    '训练时长': np.random.normal(45, 15, 100),
    '训练类型': np.random.choice(['肌力', '平衡', '关节', '步态'], 100)
})

# 散点图与回归线
plt.figure(figsize=(10, 6))
sns.scatterplot(data=data, x='年龄', y='康复评分', hue='训练类型', size='训练时长')
sns.regplot(data=data, x='年龄', y='康复评分', scatter=False, color='black')
plt.title('年龄与康复评分关系')
plt.show()