# src/visualization/time_plots_impl.py
"""
时间序列可视化统一入口
"""

import pandas as pd
from pathlib import Path
from src.utils import setup_logging
from src.visualization.impl.time_plots_impl import (
    plot_time_trend_line,
    plot_time_trend_line_grouped
)

logger = setup_logging(__name__)


def prepare_time_series(df: pd.DataFrame, time_col: str = "date", granularity: str = "year"):
    """
    安全解析时间列，提取年份
    返回: (df_with_year, year_col_name)
    """
    if time_col not in df.columns:
        raise ValueError(f"Time column '{time_col}' not found")

    df = df.copy()
    try:
        df["parsed_date"] = pd.to_datetime(df[time_col], format='mixed', errors='coerce')
        if granularity == "year":
            df["year"] = df["parsed_date"].dt.year
        elif granularity == "month":
            df["year_month"] = df["parsed_date"].dt.to_period("M").astype(str)
        elif granularity == "quarter":
            df["quarter"] = df["parsed_date"].dt.to_period("Q").astype(str)
        df = df.dropna(subset=["parsed_date"])
    except Exception as e:
        logger.error(f"❌ 时间解析失败: {e}")
        raise e
    return df


def generate_time_plots(
        df: pd.DataFrame,
        config: dict,
        output_dir: str = "report/figure/time",
        granularity: str = "year"
):
    """
    根据配置生成时间序列图

    配置示例:
    {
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
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # 预处理时间
    df_time = prepare_time_series(df, granularity=granularity)
    time_col = "year" if granularity == "year" else granularity

    for name, settings in config.items():
        value_col = settings["value_col"]
        agg = settings.get("agg", "mean")
        plot_type = settings["plot_type"]

        # 字段校验
        if value_col not in df_time.columns:
            logger.warning(f"❌ '{value_col}' 不存在，跳过 '{name}'")
            continue

        if plot_type == "line_trend":
            # 整体趋势
            trend = df_time.groupby(time_col)[value_col].agg(agg)
            save_path = output_path / f"{name}.png"
            plot_time_trend_line(
                time_index=trend.index,
                overall_values=trend.values,
                save_path=str(save_path)
            )
            logger.info(f"✅ 保存时间趋势图: {save_path}")

        elif plot_type == "line_trend_grouped":
            group_col = settings.get("group_col")
            if group_col not in df_time.columns:
                logger.warning(f"❌ 分组列 '{group_col}' 不存在，跳过 '{name}'")
                continue

            # 整体
            overall = df_time.groupby(time_col)[value_col].agg(agg)
            # 分组
            grouped = df_time.groupby([time_col, group_col])[value_col].agg(agg).unstack()

            # 重命名分组（假设是布尔值）
            if grouped.columns.dtype == bool:
                grouped.columns = ["Not Renovated", "Renovated"]
            else:
                grouped.columns = grouped.columns.astype(str)

            save_path = output_path / f"{name}.png"
            plot_time_trend_line_grouped(
                time_index=overall.index,
                overall_values=overall.values,
                group_data={col: grouped[col].reindex(overall.index).values for col in grouped.columns},
                save_path=str(save_path)
            )
            logger.info(f"✅ 保存分组时间趋势图: {save_path}")