"""
时间序列可视化统一入口（只负责绘图）
"""

from pathlib import Path
from src.utils import setup_logging
from src.visualization.impl.time_plots_impl import (
    plot_time_trend_line,
    plot_time_trend_line_grouped
)

logger = setup_logging(__name__)


def generate_time_plots(
        trend_data: dict,  # 接收已聚合的数据
        config: dict,
        output_time_png: str = "reports/figure/time"
):
    """
    根据预计算的趋势数据生成图表
    """
    output_path = Path(output_time_png)
    output_path.mkdir(parents=True, exist_ok=True)

    for name, settings in config.items():
        if name not in trend_data:
            continue

        plot_type = settings["plot_type"]
        save_path = output_path / f"{name}.png"

        if plot_type == "line_trend":
            data = trend_data[name]
            plot_time_trend_line(
                time_index=data["time_index"],
                overall_values=data["values"],
                save_path=str(save_path)
            )

        elif plot_type == "line_trend_grouped":
            data = trend_data[name]
            plot_time_trend_line_grouped(
                time_index=data["time_index"],
                overall_values=data["overall"],
                group_data=data["groups"],
                save_path=str(save_path)
            )

        logger.info(f"✅ 保存时间趋势图: {save_path}")
