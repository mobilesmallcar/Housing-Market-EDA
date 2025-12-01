# 地理图可视化
# src/visualization/visualization_core.py
import pandas as pd
from src.utils import setup_logging
from src.utils.config import get_report_data_path, get_shp_data_path
from src.visualization.base_plots import setup_plot_style
from src.visualization.geo_plots import generate_geo_plots, DEFAULT_GEO_CONFIG

logger = setup_logging(__name__)


def run_visualization(df: pd.DataFrame):
    """
    执行全套可视化流程
    """
    logger.info("Start🚀 : 开始生成可视化地图...")
    # 初始化plot
    # setup_plot_style()
    # 获取输出路径（与 analysis 保持一致）
    reports_dir, figures_dir = get_report_data_path()
    figures_dir.mkdir(parents=True, exist_ok=True)

    try:
        reports_dir, figures_dir = get_report_data_path()
        output_config = {
            "geo_dir": figures_dir / "geo",
            "shp_file": get_shp_data_path(),
            # 可继续扩展...
        }
        # 5.地图
        generate_geo_plots(
            df,
            config=DEFAULT_GEO_CONFIG,
            output_geo_dir=output_config['geo_dir'],
            figsize=(10, 8),
            shapefile_path=output_config['shp_file'],
        )

        logger.info("End🆗 : 可视化完成！地图已保存至 %s", output_config['geo_dir'])

    except Exception as e:
        logger.error("❌可视化过程中出错: %s", e)
        raise
