# 时间趋势图
# src/visualization/time_plots_impl.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


"""
时间序列分析图表

# line_ts       单时间序列    连续变量随时间变化趋势（如年均价）
# line_ts_group 双时间序列    分组对比时间趋势（如翻新 vs 未翻新）
# area_ts       单时间序列    面积图（强调累积/占比变化）
# bar_ts        单时间序列    时间分组条形图（如月成交量）
"""
"""
时间序列可视化底层实现

# line_trend          单时间序列    整体均价/中位数趋势
# line_trend_grouped  双时间序列    分组对比趋势（如翻新 vs 未翻新）
"""

import matplotlib.pyplot as plt


def plot_time_trend_line(
    time_index,
    overall_values,
    save_path: str = "time_trend.png",
    figsize=(12, 6),
    title: str = "Average Price Trend Over Time",
    xlabel: str = "Year",
    ylabel: str = "Average Price (USD)"
):
    """
    绘制单条时间趋势线（整体）
    """
    plt.figure(figsize=figsize)
    plt.plot(time_index, overall_values, marker='o', linewidth=2, label='Overall')
    plt.title(title, fontsize=14)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_time_trend_line_grouped(
    time_index,
    overall_values,
    group_data: dict,
    save_path: str = "time_trend_grouped.png",
    figsize=(12, 6),
    title: str = "Average House Price Trend by Year (Renovation Comparison)",
    xlabel: str = "Year",
    ylabel: str = "Average Price (USD)"
):
    """
    绘制分组时间趋势线（整体 + 多个分组）
    group_data: {"Group1": [val1, val2, ...], "Group2": [...]}
    """
    plt.figure(figsize=figsize)
    plt.plot(time_index, overall_values, marker='o', linewidth=2, label='Overall')

    markers = ['s', '^', 'D', 'v', '*']
    for i, (group_name, values) in enumerate(group_data.items()):
        marker = markers[i % len(markers)]
        plt.plot(time_index, values, marker=marker, label=group_name, alpha=0.8)

    plt.title(title, fontsize=14)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()