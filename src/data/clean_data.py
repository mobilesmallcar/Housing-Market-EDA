# 数据情绪
# src/data/clean_data.py
"""
数据清洗模块：处理缺失值、重复值、IQR 异常值、时间序列字段

功能：
- 解析 date 字段，提取 year（用于时间序列分析）
- 根据配置自动处理缺失值（drop/median/mean）
- 移除重复行
- 使用 IQR 方法检测并处理数值列异常值
- 保存清洗后数据到 processed_data 路径

作者: Xsy
时间: 2025-11-29
"""

import pandas as pd
import time

from src.utils.config import get_cleaning_config
from src.utils.logger import setup_logging

logger = setup_logging(__name__)


def _log_row_change(df_before: pd.DataFrame, df_after: pd.DataFrame, operation: str):
    """记录 DataFrame 行数变化"""
    removed = len(df_before) - len(df_after)
    if removed > 0:
        logger.info(f"{operation}：移除 {removed} 行（{len(df_before)} → {len(df_after)}）")
    else:
        logger.info(f"{operation}：最后得到（{len(df_after)} 行）")


def _clean_time_series(df: pd.DataFrame) -> pd.DataFrame:
    """清洗时间序列字段：解析 date，提取 year"""
    if "date" not in df.columns:
        logger.warning("⚠️ 未找到 'date' 列，跳过时间序列清洗")
        return df

    df = df.copy()
    logger.info("step1✅开始 : 时间序列字段清洗")

    # 安全解析日期
    df["date_parsed"] = pd.to_datetime(df["date"], format="mixed", errors="coerce")

    # 移除解析失败的行
    df_after = df.dropna(subset=["date_parsed"])
    _log_row_change(df, df_after, "→ 无效日期移除")

    # 提取年份
    df_after["year"] = df_after["date_parsed"].dt.year

    # 可选：计算房龄（假设当前年为 2025）
    if "yr_built" in df_after.columns:
        df_after["house_age"] = 2025 - df_after["yr_built"]
        # 可选：过滤不合理的房龄（如负数、>100 年）
        df_after = df_after[(df_after["house_age"] >= 0) & (df_after["house_age"] <= 100)]
        logger.info("→ 已计算 'house_age' 并过滤异常值")

    logger.info("step1✅结束 : 时间序列字段清洗完成")
    return df_after


def _handle_missing_values(df: pd.DataFrame, strategy: str = "drop") -> pd.DataFrame:
    """处理缺失值"""
    initial_shape = df.shape
    if strategy == "drop":
        df_after = df.dropna()
        _log_row_change(df, df_after, "step2✅开始 : 缺失值删除")
    elif strategy == "median":
        df_after = df.fillna(df.median(numeric_only=True))
    elif strategy == "mean":
        df_after = df.fillna(df.mean(numeric_only=True))
    else:
        logger.warning(f"未知缺失值策略: {strategy}，跳过处理")
        return df

    logger.info(f"step2✅结束 : 缺失值处理完毕: {initial_shape} → {df.shape} (策略: {strategy})")
    return df_after


def _remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """移除重复行"""
    df_after = df.drop_duplicates()
    _log_row_change(df, df_after, "step3✅开始 : 重复行删除")
    logger.info("step3✅结束 : 重复行删除处理完毕")
    return df_after


def _apply_iqr_outlier_removal(df: pd.DataFrame, factor: float = 1.5) -> pd.DataFrame:
    """对所有数值列应用 IQR 方法移除异常值"""
    df_after = df.copy()
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - factor * IQR
        upper_bound = Q3 + factor * IQR

        df_after = df_after[
            (df_after[col] >= lower_bound) & (df_after[col] <= upper_bound)
            ]

    _log_row_change(df, df_after, f"step4✅开始 : IQR 异常值处理(factor={factor})")
    logger.info("step4✅结束 : IQR 异常值处理完毕")
    return df_after


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """主清洗流程"""
    logger.info("🚀 开始数据清洗流程...")

    drop_duplicates, handle_missing, iqr_factor = get_cleaning_config()

    # step1: 时间序列清洗
    df = _clean_time_series(df)

    # step2: 缺失值处理
    df = _handle_missing_values(df, handle_missing)

    # step3: 去重
    if drop_duplicates:
        df = _remove_duplicates(df)

    # step4: IQR 异常值处理
    df = _apply_iqr_outlier_removal(df, iqr_factor)

    logger.info(f"End🆗 : 清洗完成！最终数据: {df.shape[0]} 行 × {df.shape[1]} 列✅")
    return df
