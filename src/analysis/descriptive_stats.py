# 描述性统计
# src/analysis/descriptive_stats.py
"""
描述性统计：计算数值列的均值、中位数、四分位数、标准差等
"""

import pandas as pd
from src.utils import setup_logging
from src.visualization.dist_plots import (
    generate_univariate_plots,
    generate_grouped_distribution_plots,
)

logger = setup_logging(__name__)

# ========== 默认配置 ==========
DEFAULT_DIST_CONFIG = {
    "price": ["hist", "kde", "box"],  # 房价：连续变量
    "sqft_above": ["hist", "box"],  # 地上面积（平方米）：连续变量
    "sqft_basement": ["hist", "box"],  # 地下室面积（平方米）：连续变量
    "bedrooms": ["count"],  # 卧室数量：离散变量
    # 可继续添加其他字段
}
DEFAULT_GROUPED_DIST_CONFIG = {
    "price_by_bedrooms": {
        "value_col": "price",
        "group_col": "bedrooms",
        "plot_types": ["box", "violin"]
    },
    "price_by_floors": {
        "value_col": "price",
        "group_col": "floors",
        "plot_types": ["box"]
    }
}


def generate_descriptive_stats(
        df: pd.DataFrame,
        output_descriptive_csv: str = None,
        output_descriptive_png: str = None
):
    """
    对所有数值列生成描述性统计，并可选保存到 CSV
    """
    logger.info(f"Start🚀 : 描述性统计分析执行开始")
    numeric_cols = df.select_dtypes(include=["number"]).columns
    if len(numeric_cols) == 0:
        logger.warning("❌无数值列，跳过描述性统计")
        return None

    # 使用 describe() 获取：count, mean, std, min, 25%, 50%, 75%, max
    stats = df[numeric_cols].describe()

    logger.info("step1✅ : 描述性统计（数值列）:")
    logger.info(f"\n{stats}")

    if output_descriptive_csv:
        stats.to_csv(output_descriptive_csv, encoding="utf-8")
        logger.info(f"描述性统计已保存至: {output_descriptive_csv}")

    logger.info("step2✅ : 开始生成单变量分布图...")
    generate_univariate_plots(
        df=df,
        config=DEFAULT_DIST_CONFIG,
        output_dir=str(output_descriptive_png)
    )

    # 分组分布（如 price by bedrooms）
    logger.info("step2✅ : 开始生成分组变量分布图...")
    generate_grouped_distribution_plots(
        df=df,
        config=DEFAULT_GROUPED_DIST_CONFIG,
        output_dir=str(output_descriptive_png)
    )
    logger.info(f"End🆗 : 描述性统计分析已执行完毕✅")
    return stats
