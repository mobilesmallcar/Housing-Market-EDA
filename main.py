"""# 主程序入口
"""

"""项目主入口"""
from pathlib import Path
from src.data.load_data import load_raw_data, save_cleaned_data
from src.data.clean_data import clean_data
from src.data.feature_engineer import apply_feature_engineering
# from src.analysis.descriptive_stats import run_descriptive_analysis
from src.utils.logger import setup_logging
import warnings
import sys

# 初始化主日志器
logger = setup_logging(__name__)


# 兼容pandas版本-暂不开启-更好学习新特性
# warnings.filterwarnings("ignore")


def main():
    logger.info("🚀 肖胜宇项目启动：中国房地产市场 EDA 分析")
    logger.info("加载配置与数据...")
    df = load_raw_data()
    df = clean_data(df)
    save_cleaned_data(df)
    df = apply_feature_engineering(df)
    # run_descriptive_analysis(df)
    print("所有分析完成！图表已保存至 reports/figures/")
    logger.info("✅ 项目执行完成")


if __name__ == "__main__":
    main()
