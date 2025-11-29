# 分组统计（区域、翻新、房龄）

# src/analysis/group_analysis.py
"""
分组分析：按邮编、是否翻新、房龄等分组，计算房价等指标
"""

import pandas as pd
from pathlib import Path
from src.utils import setup_logging

logger = setup_logging(__name__)


def group_analysis(df: pd.DataFrame, output_dir: str):
    """
    执行多维度分组分析：
    - 邮编（Top K）
    - 是否翻新
    - 房龄（分箱）
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # 1. 按邮编分组（Top K）
    if "zipcode_group" in df.columns:
        zip_stats = df.groupby("zipcode_group")["price"].agg(
            count="size",
            mean_price="mean",
            median_price="median",
            std_price="std"
        ).sort_values("mean_price", ascending=False)

        zip_stats.to_csv(output_path / "group_by_zipcode.csv")
        logger.info("📊 邮编分组分析完成（Top 邮编按均价排序）")
        logger.info(f"\n{zip_stats.head(10)}")

    # 2. 按是否翻新
    if "is_renovated" in df.columns:
        ren_stats = df.groupby("is_renovated")["price"].agg(
            count="size",
            mean_price="mean",
            median_price="median"
        )
        ren_stats.to_csv(output_path / "group_by_renovation.csv")
        logger.info("📊 翻新 vs 未翻新房价对比:")
        logger.info(f"\n{ren_stats}")

    # 3. 按房龄分箱（0-10, 10-30, 30+）
    if "house_age" in df.columns:
        df_age = df.copy()
        df_age["age_group"] = pd.cut(
            df_age["house_age"],
            bins=[0, 10, 30, 100],
            labels=["0-10年", "10-30年", "30年以上"]
        )
        age_stats = df_age.groupby("age_group")["price"].agg(
            count="size",
            mean_price="mean",
            median_price="median",
            observed=False
        )
        age_stats.to_csv(output_path / "group_by_age.csv")
        logger.info("📊 房龄分组分析:")
        logger.info(f"\n{age_stats}")

    logger.info(f"分组分析结果已保存至: {output_dir}")
