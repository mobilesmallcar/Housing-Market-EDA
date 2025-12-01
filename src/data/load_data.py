# 数据加载
from pathlib import Path

import pandas as pd

from src.utils.config import get_input_data_path, get_output_data_path
from src.utils.logger import setup_logging

# 初始化本模块的日志器（名称为 src.data.load_data）
logger = setup_logging(__name__)


def load_raw_data() -> pd.DataFrame:
    """
    从配置文件指定的路径加载原始住房数据。

    Returns:
        pd.DataFrame: 原始数据 DataFrame
    """
    raw_data_path = get_input_data_path()
    logger.info(f"正在加载原始数据: {raw_data_path.resolve()}")

    if not raw_data_path.exists():
        logger.error(f"原始数据文件不存在: {raw_data_path}")
        raise FileNotFoundError(f"未找到数据文件: {raw_data_path}")

    try:
        # 假设是 CSV，可扩展为 Excel 等
        df = pd.read_csv(raw_data_path, encoding="utf-8")
        logger.info(f"✅ 成功加载 {len(df)} 行 × {len(df.columns)} 列 数据")
        return df
    except Exception as e:
        logger.error(f"加载数据时出错: {e}")
        raise


def save_cleaned_data(df: pd.DataFrame):
    """保存清洗后数据"""
    output_path = Path(get_output_data_path())
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # 保存
    df.to_csv(output_path, index=False, encoding="utf-8")
    # 打印
    logger.info(f"清洗后数据已保存至: {output_path.resolve()}")

# 验证
# load_raw_data()
