# 分组可视化统一入口
# src/visualization/group_plots.py

import pandas as pd
from pathlib import Path
from src.utils import setup_logging

from src.visualization.impl.group_plots_impl import (
    plot_grouped_boxplot,
    plot_grouped_violin,
    plot_grouped_bar
)

logger = setup_logging(__name__)


def generate_grouped_plots(
        df: pd.DataFrame,
        config: dict,
        output_dir: str = "report/figure/group",
        figsize=(10, 6)
):
    """
    根据配置生成分组图（箱线图、小提琴图、条形图）

    配置示例:
    {
        "price_by_zipcode": {
            "x": "zipcode_group",   # 分组变量
            "y": "price",           # 值变量
            "plot_types": ["box", "violin", "bar_mean"]
        },
        "price_by_renovation": {
            "x": "is_renovated",
            "y": "price",
            "plot_types": ["box", "bar_median"]
        }
    }
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    plot_func_map = {
        "box": lambda data, x, y, save: plot_grouped_boxplot(data, x=x, y=y, save_path=save, figsize=figsize),
        "violin": lambda data, x, y, save: plot_grouped_violin(data, x=x, y=y, save_path=save, figsize=figsize),
        "bar_mean": lambda data, x, y, save: plot_grouped_bar(data, x=x, y=y, agg="mean", save_path=save,
                                                              figsize=figsize),
        "bar_median": lambda data, x, y, save: plot_grouped_bar(data, x=x, y=y, agg="median", save_path=save,
                                                                figsize=figsize),
        "bar_count": lambda data, x, y, save: plot_grouped_bar(data, x=x, y=y, agg="count", save_path=save,
                                                               figsize=figsize),
    }

    for name, settings in config.items():
        x_col = settings.get("x")
        y_col = settings.get("y")
        plot_types = settings.get("plot_types", [])

        # 字段校验
        if x_col not in df.columns or y_col not in df.columns:
            logger.warning(f"❌ 字段 '{x_col}' 或 '{y_col}' 不存在，跳过分组图 '{name}'")
            continue

        for pt in plot_types:
            if pt not in plot_func_map:
                logger.warning(f"❌ 不支持的分组图类型: {pt}，跳过")
                continue

            save_path = output_path / f"{name}_{pt}.png"
            try:
                plot_func_map[pt](df, x_col, y_col, str(save_path))
                logger.info(f"✅ 保存分组图 {name} 的 {pt} 图: {save_path}")
            except Exception as e:
                logger.error(f"❌ 绘制分组图 {name} 的 {pt} 图失败: {e}")
