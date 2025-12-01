# 时间趋势图
# src/visualization/time_plots_impl.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


"""
时间序列可视化功能汇总

- time_trend_line:         单条时间趋势线（如房价中位数随年份变化）
- time_trend_line_grouped: 分组时间趋势对比（如翻新 vs 未翻新房屋价格趋势）

特点：
- 支持自定义时间索引（如年份、月份）
- 自动添加图例、网格、标记点
- 适合分析房价长期趋势与政策/事件影响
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
    plt.figure(figsize=figsize)

    # ✅ 强制绘制 Overall 线（即使 group_data 为空）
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
# def plot_time_trend_line_grouped(
#     time_index,
#     overall_values,
#     group_data: dict,
#     save_path: str = "time_trend_grouped.png",
#     figsize=(12, 6),
#     title: str = "Average House Price Trend by Year (Renovation Comparison)",
#     xlabel: str = "Year",
#     ylabel: str = "Average Price (USD)"
# ):
#     """
#     绘制分组时间趋势线（整体 + 多个分组）
#     group_data: {"Group1": [val1, val2, ...], "Group2": [...]}
#     """
#     plt.figure(figsize=figsize)
#     plt.plot(time_index, overall_values, marker='o', linewidth=2, label='Overall')
#
#     markers = ['s', '^', 'D', 'v', '*']
#     for i, (group_name, values) in enumerate(group_data.items()):
#         marker = markers[i % len(markers)]
#         plt.plot(time_index, values, marker=marker, label=group_name, alpha=0.8)
#
#     plt.title(title, fontsize=14)
#     plt.xlabel(xlabel)
#     plt.ylabel(ylabel)
#     plt.legend()
#     plt.grid(True, linestyle='--', alpha=0.6)
#     plt.tight_layout()
#     plt.savefig(save_path, dpi=300, bbox_inches="tight")
#     plt.close()