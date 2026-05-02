# 基本架构示例(使用Dash)
import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd

# 加载数据 - 使用正确的路径格式
# df = pd.read_csv(r'D:\Downloads\rehabilitation_data.csv')

# 示例：若检测到编码为 GBK
df = pd.read_csv(r'D:\Downloads\rehabilitation_data.csv', encoding='gbk')

# 初始化Dash应用
app = dash.Dash(__name__)

# 定义布局
app.layout = html.Div([
    html.H1('康复训练管理系统'),
    
    html.Div([
        html.Div([
            html.H3('患者选择'),
            dcc.Dropdown(
                id='patient-dropdown',
                options=[{'label': f'患者{i}', 'value': i} for i in df['patient_id'].unique()],
                value=df['patient_id'].iloc[0]
            )
        ], style={'width': '30%', 'display': 'inline-block'}),
        
        html.Div([
            html.H3('时间范围'),
            dcc.DatePickerRange(
                id='date-range',
                start_date=df['date'].min(),
                end_date=df['date'].max()
            )
        ], style={'width': '70%', 'display': 'inline-block'})
    ]),
    
    html.Div([
        dcc.Graph(id='progress-chart')
    ]),
    
    html.Div([
        html.Div([
            dcc.Graph(id='training-distribution')
        ], style={'width': '50%', 'display': 'inline-block'}),
        
        html.Div([
            dcc.Graph(id='ability-radar')
        ], style={'width': '50%', 'display': 'inline-block'})
    ])
])

# 定义回调函数(简化版)
@app.callback(
    [Output('progress-chart', 'figure'),
     Output('training-distribution', 'figure'),
     Output('ability-radar', 'figure')],
    [Input('patient-dropdown', 'value'),
     Input('date-range', 'start_date'),
     Input('date-range', 'end_date')]
)
def update_graphs(patient_id, start_date, end_date):
    # 根据选择过滤数据
    filtered_df = df[(df['patient_id'] == patient_id) & 
                     (df['date'] >= start_date) & 
                     (df['date'] <= end_date)]
    
    # 创建进度图表
    progress_fig = px.line(filtered_df, x='date', y='score', 
                          title='康复进度')
    
    # 创建训练分布图
    distribution_fig = px.pie(filtered_df, values='duration', names='training_type',
                             title='训练时间分布')
    
    # 创建能力雷达图
    latest_data = filtered_df.sort_values('date').iloc[-1]
    radar_data = pd.DataFrame({
        '能力': ['肌肉力量', '关节活动度', '平衡能力', '协调性', '耐力', '痛感控制'],
        '评分': [
            latest_data['muscle_strength'], 
            latest_data['joint_mobility'], 
            latest_data['balance'], 
            latest_data['coordination'], 
            latest_data['endurance'], 
            latest_data['pain_control']
        ]
    })
    ability_fig = px.line_polar(
        radar_data, r='评分', theta='能力', 
        line_close=True, 
        title='康复能力雷达图'
    )
    ability_fig.update_traces(fill='toself')
    
    return progress_fig, distribution_fig, ability_fig

# 运行应用
if __name__ == '__main__':
    # app.run_server(debug=True)
    app.run(debug=True)