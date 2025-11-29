# src/analysis/analysis_core.py
"""
统一分析入口：整合描述性统计、相关性分析、分组分析
"""

import pandas as pd
from pathlib import Path
from src.utils import setup_logging
from src.utils.config import _RAW_CONFIG, get_report_data_path, get_analysis_config  # 读取配置
from .descriptive_stats import generate_descriptive_stats
from .correlation_analysis import analyze_correlations
from .group_analysis import group_analysis

logger = setup_logging(__name__)


def run_analysis(df: pd.DataFrame):
    """
    执行全套分析流程
    """
    logger.info("🔍 开始执行全套数据分析...")

    reports_dir, figures_dir = get_report_data_path()

    # 从配置读取参数
    corr_top_k, top_zip_k = get_analysis_config()

    # 1. 描述性统计
    generate_descriptive_stats(df, reports_dir / "descriptive_stats.csv")

    # 2. 相关性分析
    analyze_correlations(df, figures_dir, top_k=corr_top_k)

    # 3. 分组分析
    group_analysis(df, reports_dir / "group_analysis")

    logger.info("✅ 全套分析完成！结果已保存至 reports/ 目录")
