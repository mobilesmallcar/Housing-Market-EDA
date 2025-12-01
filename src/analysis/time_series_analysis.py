# 时间序列分析

# src/analysis/time_series_analysis.py
"""
时间序列分析：每年房价趋势（整体 + 翻新对比）
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from src.utils import setup_logging

logger = setup_logging(__name__)

# src/analysis/time_series_analysis.py
"""
时间序列分析：调用标准化绘图模块
"""

from pathlib import Path
from src.utils import setup_logging
from src.visualization.time_plots import generate_time_plots

logger = setup_logging(__name__)

# ========== 默认时间序列配置 ==========
DEFAULT_TIME_PLOT_CONFIG = {
    "price_trend_overall": {
        "value_col": "price",
        "agg": "mean",
        "plot_type": "line_trend"
    },
    "price_trend_by_renovation": {
        "value_col": "price",
        "group_col": "is_renovated",
        "agg": "mean",
        "plot_type": "line_trend_grouped"
    }
}


def analyze_time_series(
        df,
        time_granularity: str = "year",
        output_time_png: str = "report",
):
    """
    执行时间序列分析：
    1. 整体房价趋势
    2. 翻新 vs 未翻新对比
    """
    logger.info("Start🚀 : 时间序列分析执行开始")

    try:
        generate_time_plots(
            df,
            config=DEFAULT_TIME_PLOT_CONFIG,
            output_dir=output_time_png,
            granularity=time_granularity
        )
        logger.info("✅ 时间序列分析完成！图表已保存")
    except Exception as e:
        logger.error(f"❌ 时间序列分析失败: {e}")

    logger.info("End🆗 : 时间序列分析已执行完毕✅")
