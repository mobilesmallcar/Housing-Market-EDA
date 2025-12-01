# 分组统计（区域、翻新、房龄）
# src/analysis/group_analysis.py
import pandas as pd
from pathlib import Path
from src.utils import setup_logging
from src.visualization.group_plots import generate_grouped_plots

logger = setup_logging(__name__)
"""
分组分析：按邮编、是否翻新、房龄等分组，计算房价等指标
"""

logger = setup_logging(__name__)

# ========== 默认分组可视化配置 ==========
DEFAULT_GROUP_PLOT_CONFIG = {
    "price_by_zipcode": {
        "x": "zipcode_group",
        "y": "price",
        "plot_types": ["box", "violin", "bar_mean"]
    },
    "price_by_renovation": {
        "x": "is_renovated",
        "y": "price",
        "plot_types": ["box", "bar_median"]
    },
    "price_by_age_group": {
        "x": "age_group",  # 需提前分箱
        "y": "price",
        "plot_types": ["box", "violin"]
    }
}


def _prepare_age_group(df: pd.DataFrame) -> pd.DataFrame:
    """为房龄分箱（如果尚未分箱）"""
    if "age_group" not in df.columns and "house_age" in df.columns:
        df = df.copy()
        df["age_group"] = pd.cut(
            df["house_age"],
            bins=[0, 10, 30, 100],
            labels=["0-10年", "10-30年", "30年以上"]
        )
    return df


def group_analysis(
        df: pd.DataFrame,

        output_zipcode_csv: str = 'group_by_zipcode.csv',
        output_renovation_csv: str = 'group_by_renovation.csv',
        output_age_csv: str = 'group_by_age.csv',
        output_group_png: str = "report",
):
    """
    执行多维度分组分析：
    1. 统计汇总（CSV）
    2. 可视化（图片）
    """
    logger.info(f"Start🚀 : 分组分析执行开始")

    # --- 步骤1: 邮编分组 ---
    if "zipcode_group" in df.columns:
        zip_stats = df.groupby("zipcode_group")["price"].agg(
            count="size",
            mean_price="mean",
            median_price="median",
            std_price="std"
        ).sort_values("mean_price", ascending=False)
        zip_stats.to_csv(output_zipcode_csv)
        logger.info("✅ 邮编分组统计完成")

    # --- 步骤2: 翻新分组 ---
    if "is_renovated" in df.columns:
        ren_stats = df.groupby("is_renovated")["price"].agg(
            count="size",
            mean_price="mean",
            median_price="median"
        )
        ren_stats.to_csv(output_renovation_csv)
        logger.info("✅ 翻新分组统计完成")

    # --- 步骤3: 房龄分箱 + 分组 ---
    df = _prepare_age_group(df)
    if "age_group" in df.columns:
        age_stats = df.groupby("age_group", observed=True)["price"].agg(
            count="size",
            mean_price="mean",
            median_price="median"
        )
        age_stats.to_csv(output_age_csv)
        logger.info("✅ 房龄分组统计完成")

    # --- 步骤4: 生成分组可视化 ---
    try:
        generate_grouped_plots(
            df,
            config=DEFAULT_GROUP_PLOT_CONFIG,
            output_dir=str(output_group_png),
            figsize=(10, 6)
        )
        logger.info("✅ 分组可视化图表生成完毕")
    except Exception as e:
        logger.error(f"❌ 分组可视化失败: {e}")

    logger.info(f"End🆗 : 分组分析已执行完毕✅")
