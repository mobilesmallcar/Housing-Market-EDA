# 特征工程
# src/data/feature_engineer.py
"""
特征工程模块：基于房产数据构造新特征

原始字段（来自 house_sales.csv）：
id, date, price, bedrooms, bathrooms, sqft_living, sqft_lot,
floors, waterfront, view, condition, grade, sqft_above,
sqft_basement, yr_built, yr_renovated, zipcode, lat, long

新增特征：
- house_age: 房龄 = current_year - yr_built
- is_renovated: 是否翻新（yr_renovated > 0）
- years_since_renovated: 距离最近翻新年数
- zipcode_group: 邮编分组（Top K + OTHER）
- price_per_sqft: 房价单价（price / sqft_living）

作者: Xsy
时间: 2025-11-29
"""

import pandas as pd
import numpy as np
from src.utils import setup_logging
from src.utils.config import _RAW_CONFIG

logger = setup_logging(__name__)


def add_house_age(df: pd.DataFrame, current_year: int) -> pd.DataFrame:
    """添加房龄特征"""
    if "yr_built" not in df.columns:
        logger.warning("缺失 'yr_built' 字段，跳过房龄特征")
        return df
    df = df.copy()
    df["house_age"] = current_year - df["yr_built"]
    logger.info("✅ 添加特征: house_age")
    return df


def add_renovation_features(df: pd.DataFrame, current_year: int, house_age_series: pd.Series = None) -> pd.DataFrame:
    """添加翻新特征（向量化实现，无 apply）"""
    if "yr_renovated" not in df.columns:
        logger.warning("缺失 'yr_renovated' 字段，跳过翻新特征")
        return df

    df = df.copy()

    # 1. 是否翻新
    is_renovated = df["yr_renovated"] > 0
    df["is_renovated"] = is_renovated

    # 2. 计算 years_since_renovated（向量化）
    #如果房龄特征未初始化
    if house_age_series is None:
        if "yr_built" not in df.columns:
            logger.warning("无法计算 years_since_renovated：缺少 yr_built")
            df["years_since_renovated"] = pd.NA
        else:
            house_age_series = current_year - df["yr_built"]

    # 用 np.where 向量化
    df["years_since_renovated"] = np.where(
        is_renovated,
        current_year - df["yr_renovated"],  # 已翻新：当前年 - 翻新年
        house_age_series  # 未翻新：房龄
    )

    logger.info("✅ 添加特征: is_renovated, years_since_renovated（向量化）")
    return df


def add_zipcode_group(df: pd.DataFrame, top_k: int) -> pd.DataFrame:
    """邮编分组：Top K 保留，其余归为 'OTHER'（向量化实现）"""
    if "zipcode" not in df.columns:
        logger.warning("缺失 'zipcode' 字段，跳过邮编分组")
        return df

    df = df.copy()

    # 获取 Top K 邮编（index 是邮编值）
    top_zips = df["zipcode"].value_counts().head(top_k).index

    # 向量化：用 isin 判断是否在 top_zips 中
    df["zipcode_group"] = df["zipcode"].where(
        df["zipcode"].isin(top_zips),
        other="OTHER"
    )

    logger.info(f"✅ 添加特征: zipcode_group (Top {top_k})")
    return df


def add_price_per_sqft(df: pd.DataFrame) -> pd.DataFrame:
    """添加房价单价特征（元/平方英尺）"""
    required = {"price", "sqft_living"}
    if not required.issubset(df.columns):
        missing = required - set(df.columns)
        logger.warning(f"缺失字段 {missing}，跳过 price_per_sqft")
        return df

    df = df.copy()

    # 安全除法：sqft_living <= 0 时返回 NaN
    df["price_per_sqft"] = df["price"] / df["sqft_living"].replace(0, pd.NA)

    logger.info("✅ 添加特征: price_per_sqft")
    return df

def apply_feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    """主特征工程流程"""
    logger.info("Start🚀 : 开始特征工程...")

    # 1. 读取配置
    cfg = _RAW_CONFIG["feature_engineering"]
    current_year = cfg.get("current_year", 2025)
    top_k = cfg.get("top_zip_codes", 20)
    enable_age = cfg.get("enable_age", True)
    enable_renovation = cfg.get("enable_renovation_flag", True)
    enable_price_per_sqft = cfg.get("enable_price_per_sqft", True)

    # 2. 记录初始列
    initial_columns = set(df.columns)

    # 3. 打印计划
    planned = []
    if enable_age:
        planned.append("house_age")
    if enable_renovation:
        planned.extend(["is_renovated", "years_since_renovated"])
    planned.append("zipcode_group")
    if enable_price_per_sqft:
        planned.append("price_per_sqft")
    logger.info(f"计划生成特征: {', '.join(planned) if planned else '无'}")

    # 4. 执行特征工程
    if enable_age:
        df = add_house_age(df, current_year)

    if enable_renovation:
        # 如果启用了房龄，则翻新特征可复用；否则临时计算
        house_age_for_renov = df["house_age"] if "house_age" in df.columns else None
        df = add_renovation_features(df, current_year, house_age_for_renov)

    df = add_zipcode_group(df, top_k)

    if enable_price_per_sqft:
        df = add_price_per_sqft(df)

    # 5. 计算实际新增特征
    final_columns = set(df.columns)
    new_features = sorted(final_columns - initial_columns)
    logger.info(f"End🆗 : 特征工程完成！新增 {len(new_features)} 个特征: {', '.join(new_features)}（共 {len(df.columns)} 列）✅")

    return df