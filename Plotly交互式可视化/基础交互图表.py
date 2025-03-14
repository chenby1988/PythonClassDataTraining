# import plotly.express as px
# import plotly.graph_objects as go
# import pandas as pd

# # 加载数据
# df = pd.read_csv(r'D:\Downloads\rehabilitation_data.csv')

# # 创建一个新的数据框，添加所需的列
# # 假设我们从现有数据生成一些模拟的年龄数据和分类
# df['年龄'] = 40 + (df['patient_id'] % 1000) / 10  # 基于病人ID生成年龄数据
# df['康复评分'] = df['score']  # 使用已有的分数作为康复评分
# df['训练类型'] = df['training_type']  # 使用已有的训练类型

# # 创建交互式折线图
# fig = px.line(df, x='年龄', y='康复评分', color='训练类型',
#              title='康复训练效果随年龄变化趋势')
# fig.update_layout(height=500, width=800)
# fig.show()


# #===================

# # 创建交互式仪表盘组件
# fig = go.Figure()

# # 添加多条折线
# for training_type in data['训练类型'].unique():
#     subset = data[data['训练类型'] == training_type]
#     fig.add_trace(go.Scatter(
#         x=subset['年龄'], y=subset['康复评分'],
#         mode='markers+lines', name=training_type
#     ))

# # 添加范围滑块
# fig.update_layout(
#     title='康复训练进度交互式仪表盘',
#     xaxis=dict(
#         rangeslider=dict(visible=True),
#         type='linear'
#     )
# )
# fig.show()



import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# 尝试加载数据，如果文件不存在则创建模拟数据
try:
    # 尝试加载已有数据
    df = pd.read_csv(r'D:\Downloads\rehabilitation_data.csv')
    
    # 创建一个新的数据框，添加所需的列
    df['年龄'] = 40 + (df['patient_id'] % 1000) / 10  # 基于病人ID生成年龄数据
    df['康复评分'] = df['score']  # 使用已有的分数作为康复评分
    df['训练类型'] = df['training_type']  # 使用已有的训练类型
    
    print("成功从文件加载数据")
    
except:
    print("文件不存在，创建模拟数据...")
    # 创建模拟数据
    np.random.seed(42)
    数据量 = 200
    
    # 训练类型
    训练类型列表 = ['肌力训练', '平衡训练', '关节活动', '步态训练']
    
    # 创建数据框
    df = pd.DataFrame({
        '年龄': np.random.normal(60, 15, 数据量),  # 生成年龄数据
        '训练类型': np.random.choice(训练类型列表, 数据量),  # 随机分配训练类型
    })
    
    # 根据训练类型添加康复评分
    df['康复评分'] = 50 + 0.5 * (df['年龄'] - 60)  # 基础分数随年龄增长
    
    # 根据训练类型添加一些相关性
    for i, 类型 in enumerate(df['训练类型']):
        if 类型 == '肌力训练':
            df.loc[i, '康复评分'] += 15 + np.random.normal(0, 5)
        elif 类型 == '平衡训练':
            df.loc[i, '康复评分'] += 10 + np.random.normal(0, 5)
        elif 类型 == '关节活动':
            df.loc[i, '康复评分'] += 5 + np.random.normal(0, 5)
        else:  # 步态训练
            df.loc[i, '康复评分'] += 0 + np.random.normal(0, 5)
    
    # 限制评分在0-100之间
    df['康复评分'] = df['康复评分'].clip(0, 100)

    # 这里我们将df赋值给一个名为patient_data的变量，以避免与下面的data混淆
    patient_data = df.copy()

# =================== 第一部分：折线图 ===================

# 创建交互式折线图
fig1 = px.line(df, x='年龄', y='康复评分', color='训练类型',
             title='康复训练效果随年龄变化趋势')

# 改进折线图布局和样式
fig1.update_layout(
    height=500, 
    width=800,
    xaxis_title='患者年龄（岁）',
    yaxis_title='康复评分（0-100）',
    legend_title='训练类型',
    hovermode='closest',
    template='plotly_white'
)

# 添加自定义悬停信息
fig1.update_traces(
    hovertemplate='年龄: %{x:.1f}岁<br>康复评分: %{y:.1f}<extra>%{fullData.name}</extra>'
)

# 显示第一个图表
fig1.show()

# =================== 第二部分：交互式仪表盘 ===================

# 这里我们使用df代替之前的data变量
fig2 = go.Figure()

# 添加多条折线
for training_type in df['训练类型'].unique():
    subset = df[df['训练类型'] == training_type]
    fig2.add_trace(go.Scatter(
        x=subset['年龄'], 
        y=subset['康复评分'],
        mode='markers+lines', 
        name=training_type,
        marker=dict(size=8),
        line=dict(width=2)
    ))

# 添加范围滑块和改进布局
fig2.update_layout(
    title='康复训练进度交互式仪表盘',
    xaxis=dict(
        title='患者年龄（岁）',
        rangeslider=dict(visible=True),
        type='linear'
    ),
    yaxis=dict(
        title='康复评分（0-100）',
        range=[0, 100]  # 固定Y轴范围
    ),
    height=600,
    width=800,
    legend=dict(
        title='训练类型',
        orientation='h',  # 水平图例
        yanchor='bottom',
        y=1.02,
        xanchor='center',
        x=0.5
    ),
    hovermode='closest',
    template='plotly_white'  # 使用白色主题
)

# 添加注释说明
fig2.add_annotation(
    text="拖动下方滑块可查看不同年龄段数据",
    showarrow=False,
    x=0.5,
    y=-0.15,
    xref="paper",
    yref="paper",
    font=dict(size=12)
)

# 显示第二个图表
fig2.show()

# =================== 添加额外的交互式散点图 ===================

# 创建一个散点图，展示年龄与康复评分的关系，按训练类型分组
fig3 = px.scatter(df, x='年龄', y='康复评分', 
               color='训练类型', 
               opacity=0.8,
               size_max=15,
               title='康复评分与年龄的关系 (按训练类型分组)')

# 添加趋势线
fig3.update_layout(
    height=500,
    width=800,
    xaxis_title='患者年龄（岁）',
    yaxis_title='康复评分（0-100）',
    legend_title='训练类型',
    hovermode='closest'
)

# 添加趋势线
fig3 = px.scatter(df, x='年龄', y='康复评分', 
                color='训练类型', 
                opacity=0.8,
                trendline='ols',  # 添加最小二乘回归线
                title='康复评分与年龄的关系 (带趋势线)')

# 显示第三个图表
fig3.show()