from pyecharts.charts import Radar
from pyecharts import options as opts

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