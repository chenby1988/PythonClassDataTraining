from pyecharts.charts import Line
from pyecharts import options as opts

# 康复训练进度折线图
days = list(range(1, 11))
scores = [65, 68, 67, 72, 74, 76, 79, 82, 85, 88]

line = Line()
line.add_xaxis(days)
line.add_yaxis("康复评分", scores, is_smooth=True, markpoint_opts=opts.MarkPointOpts(
    data=[
        opts.MarkPointItem(type_="max", name="最大值"),
        opts.MarkPointItem(type_="min", name="最小值")
    ]
))

line.set_global_opts(
    title_opts=opts.TitleOpts(title="患者康复训练进度"),
    tooltip_opts=opts.TooltipOpts(trigger="axis"),
    yaxis_opts=opts.AxisOpts(min_=60, max_=90),
    xaxis_opts=opts.AxisOpts(name="训练天数")
)

line.render_notebook()


#============================
from pyecharts.charts import Radar

# 康复能力雷达图
schema = [
    opts.RadarIndicatorItem(name="肌肉力量", max_=100),
    opts.RadarIndicatorItem(name="关节活动度", max_=100),
    opts.RadarIndicatorItem(name="平衡能力", max_=100),
    opts.RadarIndicatorItem(name="协调性", max_=100),
    opts.RadarIndicatorItem(name="耐力", max_=100),
    opts.RadarIndicatorItem(name="痛感控制", max_=100)
]

data = [
    [40, 35, 30, 25, 45, 50],  # 初始评估
    [75, 65, 70, 60, 80, 85]   # 当前评估
]

radar = Radar()
radar.add_schema(schema=schema, shape="circle")
radar.add("初始评估", [data[0]], color="#3498db")
radar.add("当前评估", [data[1]], color="#e74c3c", 
         areastyle_opts=opts.AreaStyleOpts(opacity=0.2))

radar.set_global_opts(title_opts=opts.TitleOpts(title="康复能力评估对比"))
radar.render_notebook()