import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# 设置全局字体配置
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# 加载数据
# 方式1：如果你已经下载了前面的rehabilitation_data.csv文件
# df = pd.read_csv(r'D:\Downloads\rehabilitation_data.csv')
# 示例：若检测到编码为 GBK
df = pd.read_csv(r'D:\Downloads\rehabilitation_data.csv', encoding='gbk')

# 创建一个新的数据框，添加所需的列
data = pd.DataFrame({
    '年龄': 40 + (df['patient_id'] % 1000) / 10,  # 基于病人ID生成年龄数据
    '康复评分': df['score'],  # 使用已有的分数作为康复评分
    '训练类型': df['training_type'],  # 使用已有的训练类型
    '训练时长': df['duration'],  # 训练时长
    '肌肉力量': df['muscle_strength'],  # 肌肉力量
    '平衡能力': df['balance']  # 平衡能力
})

# 多变量关系可视化 - 选择部分变量进行pairplot以避免图表过于复杂
selected_data = data[['年龄', '康复评分', '训练时长', '肌肉力量', '平衡能力', '训练类型']]
sns.pairplot(data=selected_data, hue='训练类型')
plt.suptitle('康复训练数据多变量关系', y=1.02)
plt.show()

# 箱线图
plt.figure(figsize=(10, 6))
sns.boxplot(data=data, x='训练类型', y='康复评分')
plt.title('不同训练类型的康复效果对比')
plt.xticks(rotation=45)  # 旋转x轴标签以防止重叠
plt.tight_layout()  # 自动调整子图参数，使之填充整个图像区域
plt.show()