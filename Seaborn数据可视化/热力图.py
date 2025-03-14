import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# 设置全局字体配置
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题



# 创建模拟数据
np.random.seed(42)  # 设置随机种子以确保结果可重现
数据量 = 100

# 创建数据框
try:
    # 尝试加载已有数据
    df = pd.read_csv(r'D:\Downloads\rehabilitation_data.csv')
    
    # 创建所需的数据框，包含需要分析相关性的指标
    data = pd.DataFrame({
        '年龄': 40 + (df['patient_id'] % 1000) / 10,  # 基于病人ID生成年龄数据
        '训练时长': df['duration'],  # 训练时长
        '康复评分': df['score'],  # 康复评分
        '肌肉力量': df['muscle_strength'],  # 肌肉力量指标
        '关节活动度': df['joint_mobility'],  # 关节活动度指标
        '平衡能力': df['balance'],  # 平衡能力指标
        '协调性': df['coordination'],  # 协调性指标
        '耐力': df['endurance'],  # 耐力指标
        '痛感控制': df['pain_control'],  # 痛感控制指标
    })
    
except:
    print("无法加载文件，创建模拟数据...")
    # 创建基础数据
    data = pd.DataFrame({
        '年龄': np.random.normal(60, 15, 数据量),  # 年龄：均值60，标准差15
        '训练时长': np.random.randint(30, 90, 数据量),  # 训练时长（分钟）：30-90分钟
    })
    
    # 创建一个基础康复评分，受年龄和训练时长影响
    # 年轻人恢复更快，且训练时间越长效果越好
    data['康复评分'] = 100 - (data['年龄'] - 20) * 0.4 + data['训练时长'] * 0.2
    data['康复评分'] += np.random.normal(0, 10, 数据量)  # 添加随机变异
    data['康复评分'] = data['康复评分'].clip(0, 100)  # 限制在0-100范围内
    
    # 创建各项能力指标，与康复评分有不同程度的相关性
    # 肌肉力量与康复评分高度相关
    data['肌肉力量'] = data['康复评分'] * 0.8 + np.random.normal(10, 7, 数据量)
    # 关节活动度与康复评分和年龄相关（年龄大关节活动度降低）
    data['关节活动度'] = data['康复评分'] * 0.5 - data['年龄'] * 0.2 + np.random.normal(30, 10, 数据量)
    # 平衡能力与康复评分中度相关
    data['平衡能力'] = data['康复评分'] * 0.6 + np.random.normal(20, 15, 数据量)
    # 协调性与平衡能力和肌肉力量相关
    data['协调性'] = data['平衡能力'] * 0.4 + data['肌肉力量'] * 0.3 + np.random.normal(20, 10, 数据量)
    # 耐力与训练时长和年龄相关
    data['耐力'] = data['训练时长'] * 0.7 - data['年龄'] * 0.3 + np.random.normal(30, 12, 数据量)
    # 痛感控制与康复评分弱相关（痛感控制高表示疼痛少）
    data['痛感控制'] = data['康复评分'] * 0.3 + np.random.normal(40, 20, 数据量)
    
    # 确保所有指标都在0-100范围内
    for col in ['肌肉力量', '关节活动度', '平衡能力', '协调性', '耐力', '痛感控制']:
        data[col] = data[col].clip(0, 100)

# # 计算相关系数矩阵
# corr = data.corr()

# # 设置图表风格和大小
# plt.figure(figsize=(10, 8))
# sns.set(font_scale=1.2)  # 增加字体大小

# # 创建热力图
# heatmap = sns.heatmap(
#     corr, 
#     annot=True,  # 显示具体的相关系数值
#     fmt='.2f',   # 相关系数保留两位小数
#     cmap='coolwarm',  # 使用冷暖色调
#     vmin=-1, vmax=1,  # 设置颜色范围
#     square=True,  # 使每个单元格为正方形
#     linewidths=0.5,  # 添加单元格之间的分隔线
#     cbar_kws={'shrink': 0.8, 'label': '相关系数'}  # 自定义颜色条
# )

# # 添加标题和调整布局
# plt.title('康复指标相关性分析', fontsize=16, pad=20)
# plt.tight_layout()  # 自动调整子图参数

# # 显示图表
# plt.show()

# # 输出相关性解释
# print("\n显著相关性说明：")
# # 找出高相关性的指标对（绝对值大于0.5）
# high_corr = []
# for i in range(len(corr.columns)):
#     for j in range(i):
#         if abs(corr.iloc[i, j]) >= 0.5:
#             high_corr.append((corr.columns[i], corr.columns[j], corr.iloc[i, j]))

# # 按相关性强度排序
# high_corr.sort(key=lambda x: abs(x[2]), reverse=True)

# # 打印相关性解释
# for item in high_corr:
#     if item[2] > 0:
#         relation = "正相关"
#         explanation = f"{item[0]}增加，{item[1]}也倾向于增加"
#     else:
#         relation = "负相关"
#         explanation = f"{item[0]}增加，{item[1]}倾向于减少"
    
#     strength = "强" if abs(item[2]) > 0.7 else "中等"
#     print(f"{item[0]}与{item[1]}存在{strength}{relation}(r={item[2]:.2f})：{explanation}")

import plotly.express as px
# 计算相关系数矩阵
corr = data.corr()

# 使用Plotly创建热力图
fig = px.imshow(
    corr,
    text_auto='.2f',  # 显示相关系数值，保留两位小数
    color_continuous_scale='RdBu_r',  # 相当于coolwarm
    zmin=-1, zmax=1,  # 相当于vmin和vmax
    aspect='equal',  # 使单元格成为正方形
    labels=dict(x='指标', y='指标', color='相关系数'),
    x=corr.columns,
    y=corr.columns
)

fig.update_layout(
    title='康复指标相关性分析',
    title_font_size=20,
    width=800,
    height=700,
)

# 显示图表
fig.show()