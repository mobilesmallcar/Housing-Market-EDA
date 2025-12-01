# 统一分析入口：整合描述性统计、相关性分析、分组分析
# src/analysis/analysis_core.py
"""
统一分析入口：整合描述性统计、相关性分析、分组分析
"""

import pandas as pd
from pathlib import Path
from src.utils import setup_logging
from src.utils.config import get_report_data_path, get_analysis_config  # 读取配置
from .descriptive_stats import analyze_descriptive_stats
from .correlation_analysis import analyze_correlations
from .group_analysis import analysis_group
from .time_series_analysis import analyze_time_series
from ..visualization.base_plots import setup_plot_style

logger = setup_logging(__name__)


def run_analysis(df: pd.DataFrame):
    """
    执行全套分析流程
    """
    logger.info("Start🚀 : 开始执行全套数据分析...")

    reports_dir, figures_dir = get_report_data_path()

    output_config = {
        "descriptive_stats": reports_dir / "descriptive_stats.csv",
        "correlation_heatmap": figures_dir / "correlation_heatmap.png",
        "top_correlations": figures_dir / "top_correlations.csv",
        "group_zipcode": reports_dir / "group_by_zipcode.csv",
        "group_renovation": reports_dir / "group_by_renovation.csv",
        "group_age": reports_dir / "group_by_age.csv",
        "time_series": figures_dir / "price_trend_by_year.png",
        # 下方是图表类型的目录
        "dist_dir": figures_dir / "dist",
        "corr_dir": figures_dir / "corr",
        "group_dir": figures_dir / "group",
        "time_dir": figures_dir / "time",
        # 可继续扩展...
    }
    setup_plot_style()
    # 创建目录
    _my_mkdir(reports_dir, figures_dir)
    _my_mkdir(output_config['dist_dir'], output_config['corr_dir'], output_config['group_dir'])

    # 从配置读取参数
    corr_top_k, top_zip_k, corr_method, time_granularity = get_analysis_config()

    # 1. 描述性统计
    analyze_descriptive_stats(
        df,
        output_descriptive_csv=output_config['descriptive_stats'],
        output_descriptive_png=output_config['dist_dir']
    )
    # 2. 相关性分析
    analyze_correlations(
        df,
        corr_method=corr_method,
        top_k=corr_top_k,
        output_corr_png=output_config['corr_dir'],
    )
    # 3. 分组分析
    analysis_group(
        df,
        output_zipcode_csv=output_config["group_zipcode"],
        output_renovation_csv=output_config["group_renovation"],
        output_age_csv=output_config["group_age"],
        output_group_png=output_config['group_dir']
    )
    # 4.：时间序列分析
    analyze_time_series(
        df,
        time_granularity=time_granularity,
        output_time_png=output_config['time_dir'],
    )

    logger.info("End🆗 : 全套分析完成！结果已保存至 reports/ 目录")


def _my_mkdir(*args):
    for arg in args:
        if not arg.exists():
            arg.mkdir(parents=True, exist_ok=True)
