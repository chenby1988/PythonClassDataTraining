from pyecharts.charts import Line, Radar, Page
from pyecharts import options as opts
import os

# 创建一个页面对象，用于组合多个图表
page = Page(layout=Page.SimplePageLayout)

# 康复训练进度折线图
def create_line_chart():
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
        yaxis_opts=opts.AxisOpts(
            min_=60, 
            max_=90,
            name="康复评分",
            name_location="middle",
            name_gap=40,
            splitline_opts=opts.SplitLineOpts(is_show=True)
        ),
        xaxis_opts=opts.AxisOpts(
            name="训练天数",
            name_location="middle",
            name_gap=30
        ),
        legend_opts=opts.LegendOpts(pos_right="10%"),
        datazoom_opts=[
            opts.DataZoomOpts(range_start=0, range_end=100)
        ],
        toolbox_opts=opts.ToolboxOpts(
            feature=opts.ToolBoxFeatureOpts(
                save_as_image=opts.ToolBoxFeatureSaveAsImageOpts(title="保存为图片"),
                restore=opts.ToolBoxFeatureRestoreOpts(title="还原"),
                data_view=opts.ToolBoxFeatureDataViewOpts(title="数据视图", lang=["数据视图", "关闭", "刷新"]),
                data_zoom=opts.ToolBoxFeatureDataZoomOpts(zoom_title="缩放", back_title="还原"),
            )
        )
        
    )
    
    return line

# 康复能力雷达图
def create_radar_chart():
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
    radar.add_schema(
        schema=schema, 
        shape="circle",
        center=["50%", "50%"],
        radius="80%",
        splitarea_opt=opts.SplitAreaOpts(
            is_show=True, areastyle_opts=opts.AreaStyleOpts(opacity=0.1)
        ),
    )
    
    radar.add(
        "初始评估", 
        [data[0]], 
        color="#3498db",
        linestyle_opts=opts.LineStyleOpts(width=2)
    )
    
    radar.add(
        "当前评估", 
        [data[1]], 
        color="#e74c3c", 
        areastyle_opts=opts.AreaStyleOpts(opacity=0.2),
        linestyle_opts=opts.LineStyleOpts(width=2)
    )

    radar.set_global_opts(
        title_opts=opts.TitleOpts(
            title="康复能力评估对比",
            subtitle="初始评估 vs 当前评估",
            pos_left="center"
        ),
        legend_opts=opts.LegendOpts(
            type_="scroll", 
            pos_left="10%", 
            pos_top="5%",
            orient="vertical"
        ),
        tooltip_opts=opts.TooltipOpts(trigger="item"),
        toolbox_opts=opts.ToolboxOpts(
            feature=opts.ToolBoxFeatureOpts(
                save_as_image=opts.ToolBoxFeatureSaveAsImageOpts(title="保存为图片"),
                restore=opts.ToolBoxFeatureRestoreOpts(title="还原"),
                data_view=opts.ToolBoxFeatureDataViewOpts(title="数据视图", lang=["数据视图", "关闭", "刷新"]),
            )
        )
    )
    
    return radar

# # 创建更复杂的训练曲线图（添加多个数据系列）
# def create_advanced_line_chart():
    days = list(range(1, 21))
    
    # 多个训练指标数据
    muscle_strength = [40, 41, 43, 46, 48, 52, 55, 58, 60, 63, 65, 68, 70, 72, 74, 76, 78, 80, 81, 83]
    joint_mobility = [35, 36, 38, 39, 42, 44, 47, 50, 53, 55, 57, 60, 62, 64, 65, 67, 69, 70, 72, 73]
    balance = [30, 31, 33, 35, 38, 41, 44, 47, 50, 52, 55, 58, 61, 63, 65, 68, 70, 72, 74, 75]
    
    line = Line()
    line.add_xaxis(days)
    line.add_yaxis(
        "肌肉力量", 
        muscle_strength, 
        is_smooth=True,
        symbol="circle",
        symbol_size=8,
        linestyle_opts=opts.LineStyleOpts(width=3),
        label_opts=opts.LabelOpts(is_show=False),
        markpoint_opts=opts.MarkPointOpts(
            data=[
                opts.MarkPointItem(type_="max", name="最大值"),
                opts.MarkPointItem(name="阶段目标", coord=[10, 63], value=63)
            ]
        ),
        markline_opts=opts.MarkLineOpts(
            data=[
                opts.MarkLineItem(type_="average", name="平均值"),
                opts.MarkLineItem(y=70, name="康复目标", linestyle_opts=opts.LineStyleOpts(
                    type_="dashed", color="green"
                ))
            ]
        )
    )
    
    line.add_yaxis(
        "关节活动度", 
        joint_mobility, 
        is_smooth=True,
        symbol="rect",
        symbol_size=8,
        linestyle_opts=opts.LineStyleOpts(width=3),
        label_opts=opts.LabelOpts(is_show=False),
        markpoint_opts=opts.MarkPointOpts(
            data=[opts.MarkPointItem(type_="max", name="最大值")]
        )
    )
    
    line.add_yaxis(
        "平衡能力", 
        balance, 
        is_smooth=True,
        symbol="triangle",
        symbol_size=8,
        linestyle_opts=opts.LineStyleOpts(width=3),
        label_opts=opts.LabelOpts(is_show=False),
        markpoint_opts=opts.MarkPointOpts(
            data=[opts.MarkPointItem(type_="max", name="最大值")]
        )
    )

    line.set_global_opts(
        title_opts=opts.TitleOpts(
            title="康复训练进度详细曲线",
            subtitle="多项指标三周训练成果"
        ),
        tooltip_opts=opts.TooltipOpts(
            trigger="axis",
            axis_pointer_type="cross",
            background_color="rgba(50,50,50,0.8)",
            border_color="#ccc",
            border_width=1,
            textstyle_opts=opts.TextStyleOpts(color="#fff")
        ),
        legend_opts=opts.LegendOpts(
            pos_top="5%",
            selected_mode="multiple"
        ),
        xaxis_opts=opts.AxisOpts(
            type_="category",
            name="训练天数",
            boundary_gap=False,
            axisline_opts=opts.AxisLineOpts(is_on_zero=False),
            name_location="middle",
            name_gap=30,
            splitline_opts=opts.SplitLineOpts(is_show=True),
        ),
        yaxis_opts=opts.AxisOpts(
            type_="value",
            name="指标评分 (0-100)",
            min_=20,
            max_=100,
            name_location="middle",
            name_gap=40,
            splitline_opts=opts.SplitLineOpts(is_show=True),
            axistick_opts=opts.AxisTickOpts(is_show=True),
        ),
        datazoom_opts=[
            opts.DataZoomOpts(
                range_start=0,
                range_end=100,
                is_zoom_lock=False
            ),
            opts.DataZoomOpts(
                type_="inside"
            )
        ],
        toolbox_opts=opts.ToolboxOpts(
            feature=opts.ToolBoxFeatureOpts(
                save_as_image=opts.ToolBoxFeatureSaveAsImageOpts(title="保存为图片"),
                restore=opts.ToolBoxFeatureRestoreOpts(title="还原"),
                data_view=opts.ToolBoxFeatureDataViewOpts(title="数据视图", lang=["数据视图", "关闭", "刷新"]),
                data_zoom=opts.ToolBoxFeatureDataZoomOpts(zoom_title="缩放", back_title="还原"),
                magic_type=opts.ToolBoxFeatureMagicTypeOpts(
                    type_=["line", "bar", "stack"], title=["切换为折线图", "切换为柱状图", "切换为堆叠"]
                ),
            )
        ),
        visualmap_opts=opts.VisualMapOpts(
            type_="color",
            is_show=False,
            min_=20,
            max_=100,
            range_color=["#1e6091", "#2a9df4", "#d04a35"]
        )
    )
    
    return line
def create_advanced_line_chart():
    days = list(range(1, 21))
    
    # 多个训练指标数据
    muscle_strength = [40, 41, 43, 46, 48, 52, 55, 58, 60, 63, 65, 68, 70, 72, 74, 76, 78, 80, 81, 83]
    joint_mobility = [35, 36, 38, 39, 42, 44, 47, 50, 53, 55, 57, 60, 62, 64, 65, 67, 69, 70, 72, 73]
    balance = [30, 31, 33, 35, 38, 41, 44, 47, 50, 52, 55, 58, 61, 63, 65, 68, 70, 72, 74, 75]
    
    line = Line()
    line.add_xaxis(days)
    line.add_yaxis(
        "肌肉力量", 
        muscle_strength, 
        is_smooth=True,
        symbol="circle",
        symbol_size=8,
        linestyle_opts=opts.LineStyleOpts(width=3),
        label_opts=opts.LabelOpts(is_show=False),
        markpoint_opts=opts.MarkPointOpts(
            data=[
                opts.MarkPointItem(type_="max", name="最大值"),
                opts.MarkPointItem(name="阶段目标", coord=[10, 63], value=63)
            ]
        ),
        markline_opts=opts.MarkLineOpts(
            data=[
                opts.MarkLineItem(type_="average", name="平均值"),
                opts.MarkLineItem(y=70, name="康复目标", linestyle_opts=opts.LineStyleOpts(
                    type_="dashed", color="green"
                ))
            ]
        )
    )
    
    line.add_yaxis(
        "关节活动度", 
        joint_mobility, 
        is_smooth=True,
        symbol="rect",
        symbol_size=8,
        linestyle_opts=opts.LineStyleOpts(width=3),
        label_opts=opts.LabelOpts(is_show=False),
        markpoint_opts=opts.MarkPointOpts(
            data=[opts.MarkPointItem(type_="max", name="最大值")]
        )
    )
    
    line.add_yaxis(
        "平衡能力", 
        balance, 
        is_smooth=True,
        symbol="triangle",
        symbol_size=8,
        linestyle_opts=opts.LineStyleOpts(width=3),
        label_opts=opts.LabelOpts(is_show=False),
        markpoint_opts=opts.MarkPointOpts(
            data=[opts.MarkPointItem(type_="max", name="最大值")]
        )
    )

    line.set_global_opts(
        title_opts=opts.TitleOpts(
            title="康复训练进度详细曲线",
            subtitle="多项指标三周训练成果"
        ),
        tooltip_opts=opts.TooltipOpts(
            trigger="axis",
            axis_pointer_type="cross",
            background_color="rgba(50,50,50,0.8)",
            border_color="#ccc",
            border_width=1,
            textstyle_opts=opts.TextStyleOpts(color="#fff")
        ),
        legend_opts=opts.LegendOpts(
            pos_top="5%",
            selected_mode="multiple"
        ),
        xaxis_opts=opts.AxisOpts(
            type_="category",
            name="训练天数",
            boundary_gap=False,
            axisline_opts=opts.AxisLineOpts(is_on_zero=False),
            name_location="middle",
            name_gap=30,
            splitline_opts=opts.SplitLineOpts(is_show=True),
        ),
        yaxis_opts=opts.AxisOpts(
            type_="value",
            name="指标评分 (0-100)",
            min_=20,
            max_=100,
            name_location="middle",
            name_gap=40,
            splitline_opts=opts.SplitLineOpts(is_show=True),
            axistick_opts=opts.AxisTickOpts(is_show=True),
        ),
        datazoom_opts=[
            opts.DataZoomOpts(
                range_start=0,
                range_end=100,
                is_zoom_lock=False
            ),
            opts.DataZoomOpts(
                type_="inside"
            )
        ],
        # 完全重写工具箱配置
        toolbox_opts=opts.ToolboxOpts(
            is_show=True,
            feature={
                "saveAsImage": {"title": "保存为图片"},
                "restore": {"title": "还原"},
                "dataView": {"title": "数据视图", "lang": ["数据视图", "关闭", "刷新"]},
                "dataZoom": {"title": {"zoom": "缩放", "back": "还原"}},
                "magicType": {"type": ["line", "bar", "stack"]}
            }
        ),
        visualmap_opts=opts.VisualMapOpts(
            type_="color",
            is_show=False,
            min_=20,
            max_=100,
            range_color=["#1e6091", "#2a9df4", "#d04a35"]
        )
    )
    
    return line
# 将所有图表添加到页面
page.add(
    create_line_chart(),
    create_radar_chart(),
    create_advanced_line_chart()
)

# 生成HTML文件
output_file = "康复评估报告.html"
page.render(output_file)
print(f"报告已生成: {os.path.abspath(output_file)}")

# 自动在浏览器中打开生成的HTML文件
try:
    import webbrowser
    webbrowser.open('file://' + os.path.abspath(output_file))
    print("已在浏览器中打开报告")
except:
    print("无法自动打开浏览器，请手动打开生成的HTML文件")