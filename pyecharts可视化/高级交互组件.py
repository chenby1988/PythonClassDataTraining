from pyecharts.charts import Radar, Page, Timeline
from pyecharts import options as opts
import os

# 创建一个页面对象
page = Page(layout=Page.SimplePageLayout)

# 创建时间轴组件
timeline = Timeline(
    init_opts=opts.InitOpts(width="800px", height="600px")
)

# 定义雷达图基础数据
schema = [
    opts.RadarIndicatorItem(name="肌肉力量", max_=100),
    opts.RadarIndicatorItem(name="关节活动度", max_=100),
    opts.RadarIndicatorItem(name="平衡能力", max_=100),
    opts.RadarIndicatorItem(name="协调性", max_=100),
    opts.RadarIndicatorItem(name="耐力", max_=100),
    opts.RadarIndicatorItem(name="痛感控制", max_=100)
]

# 初始数据
initial_data = [40, 35, 30, 25, 45, 50]  # 初始评估

# 生成不同时期的数据
month_data = {
    "初始评估": [initial_data],
    "1个月": [[55, 48, 45, 40, 58, 62]],
    "2个月": [[65, 55, 58, 50, 68, 72]],
    "3个月": [[75, 65, 70, 60, 80, 85]]  # 当前评估
}

def create_radar_with_slider(data_key, data_value):
    radar = Radar()
    radar.add_schema(
        schema=schema, 
        shape="circle",
        center=["50%", "50%"],
        radius="70%",
        splitarea_opt=opts.SplitAreaOpts(
            is_show=True, areastyle_opts=opts.AreaStyleOpts(opacity=0.1)
        ),
        textstyle_opts=opts.TextStyleOpts(color="black", font_size=14),
    )
    
    # 添加初始评估数据，作为比较基准
    radar.add(
        "初始评估", 
        [initial_data], 
        color="#3498db",
        linestyle_opts=opts.LineStyleOpts(width=2, type_="dashed"),
        areastyle_opts=opts.AreaStyleOpts(opacity=0.1)
    )
    
    # 添加当前时期数据
    radar.add(
        data_key, 
        data_value, 
        color="#e74c3c", 
        linestyle_opts=opts.LineStyleOpts(width=3),
        areastyle_opts=opts.AreaStyleOpts(opacity=0.4)
    )

    # 设置图表选项
    radar.set_global_opts(
        title_opts=opts.TitleOpts(
            title=f"康复能力评估对比 - {data_key}",
            subtitle="初始评估与当前状态对比",
            pos_left="center",
            padding=[30, 0]
        ),
        legend_opts=opts.LegendOpts(
            type_="scroll", 
            pos_left="center", 
            pos_top="5%",
            selected_mode="multiple",
            textstyle_opts=opts.TextStyleOpts(font_size=12)
        ),
        # 修改 tooltip_opts 参数，使用正确的参数名称
        tooltip_opts=opts.TooltipOpts(
            trigger="item",
            # 去掉可能不支持的参数
        ),
        toolbox_opts=opts.ToolboxOpts(
            is_show=True,
            pos_left="right",
            pos_top="top",
            feature={
                "saveAsImage": {"title": "保存为图片"},
                "restore": {"title": "还原"},
                "dataView": {"title": "数据视图", "lang": ["数据视图", "关闭", "刷新"]},
            }
        ),
    )
    
    return radar

# 为每个时间点创建雷达图并添加到时间轴
for month, data in month_data.items():
    radar = create_radar_with_slider(month, data)
    timeline.add(radar, month)

# 设置时间轴选项
timeline.add_schema(
    play_interval=2000,
    is_auto_play=True,
    is_loop_play=True,
    is_timeline_show=True,
    label_opts=opts.LabelOpts(is_show=True, color="#000"),
    pos_left="center",
    pos_bottom="5%",
)

# 将时间轴添加到页面
page.add(timeline)

# 创建一个互动式雷达图，带有更多高级选项
def create_interactive_radar():
    radar = Radar(init_opts=opts.InitOpts(width="800px", height="500px"))
    radar.add_schema(
        schema=schema, 
        shape="circle",
        center=["50%", "50%"],
        radius="70%",
        splitarea_opt=opts.SplitAreaOpts(
            is_show=True, areastyle_opts=opts.AreaStyleOpts(opacity=0.1)
        ),
        splitline_opt=opts.SplitLineOpts(
            is_show=True, linestyle_opts=opts.LineStyleOpts(width=1, color="rgba(0,0,0,0.2)")
        ),
    )
    
    # 添加多个患者的数据进行对比
    patients = {
        "患者A": [40, 35, 30, 25, 45, 50], 
        "患者B": [65, 50, 45, 40, 60, 55],
        "患者C": [75, 65, 70, 60, 80, 85],
        "患者D": [55, 70, 50, 75, 65, 60]
    }
    
    colors = ["#3498db", "#e74c3c", "#27ae60", "#f39c12", "#9b59b6"]
    
    for i, (name, data) in enumerate(patients.items()):
        radar.add(
            name,
            [data],
            color=colors[i % len(colors)],
            linestyle_opts=opts.LineStyleOpts(width=2),
            areastyle_opts=opts.AreaStyleOpts(opacity=0.2)
        )
    
    # 添加视觉映射组件，简化tooltip配置
    radar.set_global_opts(
        title_opts=opts.TitleOpts(
            title="多患者康复能力对比分析",
            subtitle="可选择不同患者进行对比",
            pos_left="center",
        ),
        legend_opts=opts.LegendOpts(
            type_="scroll",
            pos_left="center",
            pos_top="5%",
            selected_mode="multiple",
            textstyle_opts=opts.TextStyleOpts(font_size=12)
        ),
        tooltip_opts=opts.TooltipOpts(trigger="item"),
        toolbox_opts=opts.ToolboxOpts(
            is_show=True,
            pos_left="right",
            pos_top="top",
            feature={
                "saveAsImage": {},
                "restore": {},
                "dataView": {"lang": ["数据视图", "关闭", "刷新"]},
            }
        ),
    )
    
    return radar

# 将交互式雷达图添加到页面
page.add(create_interactive_radar())

# 输出HTML文件
output_file = "高级交互组件演示.html"
page.render(output_file)
print(f"演示文件已生成: {output_file}")

# 尝试自动打开浏览器
try:
    import webbrowser
    webbrowser.open('file://' + os.path.abspath(output_file))
    print("已在浏览器中打开演示")
except:
    print("无法自动打开浏览器，请手动打开生成的HTML文件")