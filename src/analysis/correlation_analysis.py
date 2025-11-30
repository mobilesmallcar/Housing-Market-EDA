# 相关性分析
# src/analysis/correlation_analysis.py
"""
相关性分析：计算 Pearson 相关系数，生成热力图，输出 Top 相关对
"""

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
from src.utils import setup_logging

logger = setup_logging(__name__)

corr_heat_png = 'correlation_heatmap.png'
top_correlations_csv = 'top_correlations.csv'


def analyze_correlations(df: pd.DataFrame, corr_method: str = 'pearson', top_k: int = 10,
                         output_heat_png: str = 'correlation_heat.png',
                         output_top_correlations_csv: str = 'top_correlations.csv'):
    """
    1. 计算数值列 Pearson 相关矩阵
    2. 保存热力图
    3. 输出 Top K 高相关特征对（排除自相关）
    """
    logger.info(f"Start🚀 : 相关性分析执行开始")
    numeric_df = df.select_dtypes(include=["number"])
    if numeric_df.empty:
        logger.warning("❌无数值列，跳过相关性分析")
        return

    # 1. 相关矩阵
    corr = numeric_df.corr(method=corr_method)

    plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
    plt.rcParams['axes.unicode_minus'] = False
    # 2. 保存热力图
    plt.figure(figsize=(12, 10))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", square=True)
    plt.title(f"{corr_method.title()} 相关系数热力图")
    heatmap_path = output_heat_png
    # heatmap_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(heatmap_path, dpi=300, bbox_inches="tight")
    plt.close()
    logger.info(f"step1✅ : 热力图已保存: {heatmap_path}")

    # 3. 提取 Top K 高相关对（去重 + 排除对角线）
    corr_unstack = corr.where(~np.tril(np.ones(corr.shape, dtype=bool))).unstack().dropna()
    corr_unstack = corr_unstack.abs().sort_values(ascending=False)
    top_pairs = corr_unstack.head(top_k)

    logger.info(f"🔍 Top {top_k} 高相关特征对（绝对值）:")
    for (col1, col2), value in top_pairs.items():
        logger.info(f"  {col1} ↔ {col2}: {value:.3f}")

    # 可选：保存相关对到 CSV
    top_pairs_df = pd.DataFrame(top_pairs, columns=["correlation"])
    top_pairs_df.to_csv(output_top_correlations_csv)
    logger.info(f"step2✅ : Top 相关对已保存: {output_top_correlations_csv}")
    logger.info(f"End🆗 : 相关性分析已执行完毕✅")
