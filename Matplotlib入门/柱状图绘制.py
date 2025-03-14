import matplotlib.pyplot as plt

# 设置全局字体配置
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# 每周训练时长柱状图
categories = ["肌力训练", "平衡训练", "关节活动", "步态训练", "协调训练"]
durations = [120, 90, 75, 60, 45]

plt.figure(figsize=(10, 6))
bars = plt.bar(categories, durations, color='#2ecc71')
plt.title('本周训练时间分配')
plt.ylabel('分钟')
plt.xticks(rotation=15)

# 添加数值标签
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 3,
             f'{height}分钟', ha='center')
plt.show()