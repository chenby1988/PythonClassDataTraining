import matplotlib.pyplot as plt
import numpy as np

# 设置全局字体配置
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# 生成模拟训练前后数据
categories = ['肌肉力量', '关节活动度', '平衡能力', '协调性', '耐力', '痛感控制']
before = [30, 25, 20, 35, 30, 40]
after = [70, 65, 60, 75, 55, 80]

# 创建雷达图
angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
angles += angles[:1]  # 闭合图形

before += before[:1]  # 闭合数据
after += after[:1]

fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
ax.plot(angles, before, 'o-', linewidth=2, label='训练前')
ax.fill(angles, before, alpha=0.25)
ax.plot(angles, after, 'o-', linewidth=2, label='训练后')
ax.fill(angles, after, alpha=0.25)

ax.set_thetagrids(np.degrees(angles[:-1]), categories)
ax.set_ylim(0, 100)
ax.set_title('康复训练效果对比', fontsize=15)
ax.legend(loc='upper right')
plt.show()