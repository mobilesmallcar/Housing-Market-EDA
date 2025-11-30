# src/analysis/analysis_core.py
"""
统一分析入口：整合描述性统计、相关性分析、分组分析
"""

import pandas as pd
from pathlib import Path
from src.utils import setup_logging
from src.utils.config import get_report_data_path, get_analysis_config  # 读取配置
from .descriptive_stats import generate_descriptive_stats
from .correlation_analysis import analyze_correlations
from .group_analysis import group_analysis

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
        # 可继续扩展...
    }

    # 创建 reports/ 目录
    reports_dir.mkdir(parents=True, exist_ok=True)

    # 创建 reports/figures/ 目录
    figures_dir.mkdir(parents=True, exist_ok=True)

    # 从配置读取参数
    corr_top_k, top_zip_k, corr_method = get_analysis_config()

    # 1. 描述性统计
    generate_descriptive_stats(
        df,
        output_descriptive_csv=output_config['descriptive_stats']
    )

    # 2. 相关性分析
    analyze_correlations(
        df,
        corr_method=corr_method,
        top_k=corr_top_k,
        output_heat_png=output_config["correlation_heatmap"],
        output_top_correlations_csv=output_config["top_correlations"]
    )

    group_analysis(
        df,
        output_zipcode_csv=output_config["group_zipcode"],
        output_renovation_csv=output_config["group_renovation"],
        output_age_csv=output_config["group_age"]
    )
    # 3. 分组分析

    logger.info("End🆗 : 全套分析完成！结果已保存至 reports/ 目录")
