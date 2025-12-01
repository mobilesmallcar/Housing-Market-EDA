"""# 主程序入口
"""

"""项目主入口"""
from pathlib import Path
from src.data.load_data import load_raw_data, save_cleaned_data
from src.data.clean_data import clean_data
from src.data.feature_engineer import apply_feature_engineering
from src.analysis import run_analysis
from src.visualization.visualization_core import run_visualization

from src.utils.logger import setup_logging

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
    run_analysis(df)
    #生成地图-若没有shp_data可注掉
    run_visualization(df)
    logger.info("所有分析完成！图表已保存至 reports/figures/")
    logger.info("End🆗 : 项目执行完成✅")


if __name__ == "__main__":
    main()
