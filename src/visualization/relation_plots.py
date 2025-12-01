# 相关性分析可视化统一入口
# src/visualization/relation_plots_impl.py
"""
相关性分析图表（双变量 / 多变量）

# chart_type    变量数        用途说明
# scatter       双（连续+连续） 散点关系（如 price vs area）
# regplot       双（连续+连续） 带拟合线的散点
# hexbin        双（连续+连续） 高密度散点替代
# kde_2d        双（连续+连续） 二维密度分布
# heatmap       多变量         全局相关系数矩阵
# top_corr_bar  多变量         Top 高相关特征对条形图
"""

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

from src.utils import setup_logging

# 导入具体绘图实现（确保这些函数已定义在 impl/ 中）
from src.visualization.impl.relation_plots_impl import (
    plot_scatter,
    plot_regplot,
    plot_hexbin,
    plot_kde_2d,
    plot_correlation_heatmap,
    plot_top_correlations_bar,
    plot_scatter_with_hue_zero,
)

logger = setup_logging(__name__)


# ========== 入口 1：双变量关系图（如 price vs area） ==========
def generate_bivariate_plots(
        df: pd.DataFrame,
        config: dict,
        output_dir: str = "report/figure/relation",
        figsize=(8, 6)
):
    """
    根据配置生成双变量关系图（散点图、regplot 等）

    参数:
        df: DataFrame
        config: {"price vs area": ["scatter", "regplot"], ...}
        output_dir: 保存路径
        figsize: 图像尺寸

    字段对格式: "y_col vs x_col"（顺序重要）
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    plot_func_map = {
        "scatter": lambda data, x, y, save_path: plot_scatter(data, x=x, y=y, save_path=save_path, figsize=figsize),
        "regplot": lambda data, x, y, save_path: plot_regplot(data, x=x, y=y, save_path=save_path, figsize=figsize),
        "hexbin": lambda data, x, y, save_path: plot_hexbin(data, x=x, y=y, save_path=save_path, figsize=figsize),
        "kde_2d": lambda data, x, y, save_path: plot_kde_2d(data, x=x, y=y, save_path=save_path, figsize=figsize),
        "scatter_with_hue_zero": lambda data, x, y, save_path: plot_scatter_with_hue_zero(data, x=x, y=y,
                                                                                          zero_col="sqft_basement",
                                                                                          save_path=save_path,
                                                                                          figsize=figsize),
    }
    for pair_str, plot_types in config.items():
        if " vs " not in pair_str:
            logger.warning(f"❌ 跳过无效字段对: {pair_str}，格式应为 'y vs x'")
            continue
        y_col, x_col = pair_str.split(" vs ")
        y_col, x_col = y_col.strip(), x_col.strip()

        if x_col not in df.columns or y_col not in df.columns:
            logger.warning(f"❌ 字段 '{x_col}' 或 '{y_col}' 不存在，跳过 {pair_str}")
            continue

        for pt in plot_types:
            if pt not in plot_func_map:
                logger.warning(f"❌ 不支持的图表类型: {pt}，跳过")
                continue

            save_path = output_path / f"{y_col}_vs_{x_col}_{pt}.png"
            try:
                plot_func_map[pt](df, x=x_col, y=y_col, save_path=str(save_path))
                logger.info(f"✅ 保存 {pair_str} 的 {pt} 图: {save_path}")
            except Exception as e:
                logger.error(f"❌ 绘制 {pair_str} 的 {pt} 图失败: {e}")


# ========== 入口 2：相关性矩阵与 Top 对 ==========
def generate_correlation_plots(
        df: pd.DataFrame,
        corr: pd.DataFrame = None,
        top_pairs: pd.Series = None,
        method: str = "pearson",
        top_k: int = 10,
        output_dir: str = "report/figure/relation",
        figsize=(10, 8)
):
    """
    生成相关性热力图 + Top K 相关对条形图
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    numeric_df = df.select_dtypes(include=["number"])
    if numeric_df.empty:
        logger.warning("❌ 无数值列，跳过相关性图表")
        return

    # 1. 保存热力图
    heatmap_path = output_path / "correlation_heatmap.png"
    try:
        plot_correlation_heatmap(corr, save_path=str(heatmap_path), method=method.capitalize(), figsize=figsize)
        logger.info(f"✅ 保存相关性热力图: {heatmap_path}")
    except Exception as e:
        logger.error(f"❌ 生成热力图失败: {e}")

    # 2. 保存 Top 相关对条形图
    if not top_pairs.empty:
        bar_path = output_path / "top_correlations_bar.png"
        try:
            plot_top_correlations_bar(top_pairs, save_path=str(bar_path), figsize=(10, max(4, top_k * 0.5)))
            logger.info(f"✅ 保存 Top {top_k} 相关对条形图: {bar_path}")
        except Exception as e:
            logger.error(f"❌ 生成 Top 相关对条形图失败: {e}")


