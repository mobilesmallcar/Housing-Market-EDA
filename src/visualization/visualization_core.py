# src/visualization/visualization_core.py
"""
统一可视化入口：整合分布图、关系图、地理图、时间趋势图
"""

import pandas as pd
from src.utils import setup_logging
from src.utils.config import get_report_data_path
from src.visualization.base_plots import setup_plot_style
# from src.visualization.dist_plot import generate_univariate_plots

# 子模块绘图函数
# from src.visualization.impl.relation_plots_impl import generate_relation_plots
from src.visualization.impl.geo_plots_impl import generate_geo_visualizations
from src.visualization.impl.time_plots import generate_time_trend_plots

logger = setup_logging(__name__)


def run_visualization(df: pd.DataFrame):
    """
    执行全套可视化流程
    """
    logger.info("Start🚀 : 开始生成全套可视化图表...")
    #初始化plot
    setup_plot_style()
    # 获取输出路径（与 analysis 保持一致）
    reports_dir, figures_dir = get_report_data_path()
    figures_dir.mkdir(parents=True, exist_ok=True)

    try:
        # # 1. 基础分布图（直方图、箱线图）
        # generate_univariate_plots(df, figures_dir)

        # 2. 关系图（散点图、热力图等）
        # generate_relation_plots(df, figures_dir)

        # 3. 地理可视化（需检查地理字段是否存在）
        geo_columns = {"lat", "long", "zipcode"}
        if geo_columns & set(df.columns):
            generate_geo_visualizations(df, figures_dir)
        else:
            logger.warning("❌跳过地理可视化：缺少必要字段（lat/long/zipcode）")

        # 4. 时间趋势图（需检查时间字段）
        time_columns = {"yr_built", "date"}  # 根据你数据实际字段调整
        if time_columns & set(df.columns):
            generate_time_trend_plots(df, figures_dir)
        else:
            logger.warning("❌跳过时间趋势图：缺少时间字段")

        logger.info("End🆗 : 可视化完成！图表已保存至 %s", figures_dir)

    except Exception as e:
        logger.error("❌可视化过程中出错: %s", e)
        raise