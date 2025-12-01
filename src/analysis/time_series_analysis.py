"""
时间序列分析：提取时间趋势（整体 + 分组）
"""

from pathlib import Path
from src.utils import setup_logging
from src.visualization.time_plots import generate_time_plots
import pandas as pd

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


def prepare_time_series(df: pd.DataFrame, time_col: str = "date", granularity: str = "year"):
    """安全解析时间列，提取时间粒度"""
    import pandas as pd
    if time_col not in df.columns:
        raise ValueError(f"Time column '{time_col}' not found")

    df = df.copy()
    df["parsed_date"] = pd.to_datetime(df[time_col], format='mixed', errors='coerce')
    if granularity == "year":
        df["time_key"] = df["parsed_date"].dt.year
    elif granularity == "month":
        df["time_key"] = df["parsed_date"].dt.to_period("M").astype(str)
    elif granularity == "quarter":
        df["time_key"] = df["parsed_date"].dt.to_period("Q").astype(str)
    return df.dropna(subset=["parsed_date"])


def compute_time_trends(df, config, granularity="year"):
    """
    纯分析函数：根据配置计算时间趋势数据
    返回: {
        "price_trend_overall": {"time_index": ..., "values": ...},
        "price_trend_by_renovation": {"time_index": ..., "overall": ..., "groups": {...}}
    }
    """
    import pandas as pd
    df_time = prepare_time_series(df, granularity=granularity)
    time_col = "time_key"

    results = {}

    for name, settings in config.items():
        value_col = settings["value_col"]
        agg = settings.get("agg", "mean")
        plot_type = settings["plot_type"]

        if value_col not in df_time.columns:
            logger.warning(f"⚠️ 跳过 '{name}'：字段 '{value_col}' 不存在")
            continue

        if plot_type == "line_trend":
            trend = df_time.groupby(time_col)[value_col].agg(agg)
            results[name] = {
                "time_index": trend.index,
                "values": trend.values
            }

        elif plot_type == "line_trend_grouped":
            group_col = settings.get("group_col")
            if not group_col or group_col not in df_time.columns:
                logger.warning(f"⚠️ 跳过 '{name}'：分组列 '{group_col}' 不存在")
                continue

            overall = df_time.groupby(time_col)[value_col].agg(agg)
            grouped = df_time.groupby([time_col, group_col])[value_col].agg(agg).unstack(fill_value=None)

            if grouped.empty or grouped.columns.empty:
                logger.warning(f"⚠️ 跳过 '{name}'：分组数据为空")
                continue

            group_data = {}
            for group in grouped.columns:
                series = grouped[group].reindex(overall.index)
                group_data[str(group)] = series.values

            results[name] = {
                "time_index": overall.index,
                "overall": overall.values,
                "groups": group_data
            }

    return results


def analyze_time_series(
        df,
        time_granularity: str = "year",
        output_time_png: str = "reports/figure/time",
):
    """
    执行时间序列分析并生成图表
    """
    logger.info("Start🚀 : 时间序列分析执行开始")

    try:
        # 1. 分析
        trend_data = compute_time_trends(df, DEFAULT_TIME_PLOT_CONFIG, granularity=time_granularity)

        # 2. 可视化
        generate_time_plots(
            trend_data,
            config=DEFAULT_TIME_PLOT_CONFIG,
            output_time_png=output_time_png
        )

        logger.info("✅ 时间序列分析完成！图表已保存")
    except Exception as e:
        logger.error(f"❌ 时间序列分析失败: {e}")

    logger.info("End🆗 : 时间序列分析已执行完毕✅")
