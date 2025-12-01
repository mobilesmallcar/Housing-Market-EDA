# 分组可视化功能
# src/visualization/impl/group_plots_impl.py
"""
分组可视化功能汇总（用于分类 vs 数值分析）

- grouped_boxplot:  分组箱线图（展示数值在各分类下的分布）
- grouped_violin:   分组小提琴图（更精细的分布密度）
- grouped_bar:      分组聚合条形图（支持 mean / median / count）

适用场景：
- 对比不同房型、区域、翻新状态等分组的房价分布
- 报告中展示分组统计摘要
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def plot_grouped_boxplot(
    data: pd.DataFrame,
    x: str,
    y: str,
    hue: str = None,
    save_path: str = "grouped_boxplot.png",
    figsize=(10, 6),
    title: str = None
):
    """分组箱线图（展示 y 在 x 各类别下的分布）"""
    plt.figure(figsize=figsize)
    sns.boxplot(data=data, x=x, y=y, hue=hue, width=0.6)
    if title is None:
        title = f"{y} 按 {x} 分组箱线图"
    plt.title(title, fontsize=12, fontweight='bold')
    plt.xlabel(x, fontsize=10)
    plt.ylabel(y, fontsize=10)
    plt.xticks(rotation=45)
    plt.grid(True, axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_grouped_violin(
    data: pd.DataFrame,
    x: str,
    y: str,
    hue: str = None,
    save_path: str = "grouped_violin.png",
    figsize=(10, 6),
    title: str = None
):
    """分组小提琴图（更精细展示分布密度）"""
    plt.figure(figsize=figsize)
    sns.violinplot(data=data, x=x, y=y, hue=hue, width=0.6, inner="box")
    if title is None:
        title = f"{y} 按 {x} 分组小提琴图"
    plt.title(title, fontsize=12, fontweight='bold')
    plt.xlabel(x, fontsize=10)
    plt.ylabel(y, fontsize=10)
    plt.xticks(rotation=45)
    plt.grid(True, axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_grouped_bar(
    data: pd.DataFrame,
    x: str,
    y: str,
    agg: str = "mean",  # "mean", "median", "count"
    save_path: str = "grouped_bar.png",
    figsize=(10, 6),
    title: str = None
):
    """分组条形图（展示聚合统计量）"""
    plt.figure(figsize=figsize)
    if agg == "count":
        sns.countplot(data=data, x=x, color="skyblue")
        ylabel = "数量"
    else:
        # 先聚合
        agg_data = data.groupby(x, observed=True)[y].agg(agg).reset_index()
        sns.barplot(data=agg_data, x=x, y=y, color="skyblue")
        ylabel = f"{y} ({agg})"

    if title is None:
        title = f"按 {x} 分组的 {ylabel}"
    plt.title(title, fontsize=12, fontweight='bold')
    plt.xlabel(x, fontsize=10)
    plt.ylabel(ylabel, fontsize=10)
    plt.xticks(rotation=45)
    plt.grid(True, axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()