# 相关性分析
# src/analysis/correlation_analysis.py
"""
相关性分析：计算相关系数，调用可视化模块生成热力图，输出 Top 相关对
"""

import pandas as pd
import numpy as np
from matplotlib.pyplot import figure

from src.utils.logger import setup_logging
from src.visualization.relation_plots import (
    generate_correlation_plots,
    generate_bivariate_plots,
)

logger = setup_logging(__name__)

# ========== 默认配置 ==========
DEFAULT_BIVARIATE_CONFIG = {
    "price vs sqft_above": ["scatter", "regplot"],
    "price vs sqft_basement": ["scatter", "regplot", "scatter_with_hue_zero"],
    "price vs house_age": ["scatter", "regplot"],
}

def analyze_correlations(
        df: pd.DataFrame,
        corr_method: str = "pearson",
        top_k: int = 10,
        output_corr_png: str = "report/figure/relation"
):
    """
    1. 计算数值列相关矩阵
    2. 调用 relation_plots 统一入口生成热力图、Top 相关对图、双变量关系图
    3. （可选）返回相关矩阵和 Top 对（用于其他分析）
    """
    logger.info("Start🚀 : 相关性分析执行开始")
    numeric_df = df.select_dtypes(include=["number"])
    if numeric_df.empty:
        logger.warning("❌ 无数值列，跳过相关性分析")
        return None, None

    # 1. 计算相关矩阵（保留用于后续 CSV 保存或返回）
    corr = numeric_df.corr(method=corr_method)

    # 2. 提取 Top K 高相关对（去重 + 排除对角线） tril下三角 triu上三角
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    corr_unstack = corr.where(mask).unstack().dropna()
    top_pairs = corr_unstack.abs().sort_values(ascending=False).head(top_k)

    logger.info(f"🔍 Top {top_k} 高相关特征对（绝对值）:")
    for (col1, col2), value in top_pairs.items():
        logger.info(f"  {col1} vs {col2}: {value:.3f}")

    # 3. 调用统一入口生成所有相关性图表
    logger.info("step1✅ : 开始生成相关性热力图与 Top 相关对条形图...")
    generate_correlation_plots(
        df=df,
        corr=corr,
        top_pairs=top_pairs,
        method=corr_method,
        top_k=top_k,
        output_dir=output_corr_png,
        figsize=(20, 14)
    )

    logger.info("step2✅ : 开始生成关键双变量关系图（散点图等）...")
    generate_bivariate_plots(
        df=df,
        config=DEFAULT_BIVARIATE_CONFIG,
        output_dir=output_corr_png
    )

    logger.info("End🆗 : 相关性分析已执行完毕✅")
