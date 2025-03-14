import matplotlib.pyplot as plt

# 设置全局字体配置
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# 重新运行绘图代码
days = list(range(1, 31))
progress = [40 + i*1.5 + (i//7)*(-2) for i in range(30)]

plt.figure(figsize=(10, 6))
plt.plot(days, progress, 'o-', color='#3498db', linewidth=2)
plt.title('患者康复进度跟踪')
plt.xlabel('训练天数')
plt.ylabel('康复评分')
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()