# 地理可视化统一入口
# src/visualization/geo_plots.py


import pandas as pd
from pathlib import Path
from src.utils import setup_logging
from src.visualization.impl.geo_plots_impl import (
    plot_geo_scatter,
    plot_geo_heatmap,
    plot_folium_interactive,
    plot_choropleth_zipcode
)

logger = setup_logging(__name__)  # ← 移到顶部


def generate_geo_plots(
        data: pd.DataFrame,
        config: dict,
        output_geo_dir: str = "reports/figure/geo",
        figsize=(10, 8),
        shapefile_path: str = None
):
    """
    根据配置生成地理可视化图表
    """
    output_path = Path(output_geo_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    plot_func_map = {
        "scatter_geo": lambda data, cfg, save: plot_geo_scatter(
            data,
            lat=cfg.get("lat", "lat"),
            lon=cfg.get("lon", "long"),
            value_col=cfg.get("value_col", "price"),
            save_path=save,
            figsize=figsize
        ),
        "heatmap_geo": lambda data, cfg, save: plot_geo_heatmap(
            data,
            lat=cfg.get("lat", "lat"),
            lon=cfg.get("lon", "long"),
            save_path=save,
            figsize=figsize
        ),
        "folium_interactive": lambda data, cfg, save: plot_folium_interactive(
            data,
            lat=cfg.get("lat", "lat"),
            lon=cfg.get("lon", "long"),
            value_col=cfg.get("value_col", "price"),
            popup_cols=cfg.get("popup_cols", []),
            save_path=save,
            max_points=cfg.get("max_points", 5000)
        ),
        "choropleth_zipcode": lambda data, cfg, save: plot_choropleth_zipcode(
            df=data,
            shapefile_path=shapefile_path,
            zipcode_col=cfg.get("zipcode_col", "zipcode"),
            value_col=cfg.get("value_col", "price"),
            agg_func=cfg.get("agg_func", "median"),
            save_path=save,
            figsize=figsize
        ),
    }

    for name, settings in config.items():
        plot_type = settings.get("type")
        if plot_type not in plot_func_map:
            logger.warning(f"❌ 不支持的地理图类型: {plot_type}，跳过 '{name}'")
            continue

        # 字段校验
        required_cols = []
        if plot_type == "scatter_geo":
            required_cols = [
                settings.get("lat", "lat"),
                settings.get("lon", "long"),
                settings.get("value_col", "price")
            ]
        elif plot_type == "heatmap_geo":
            required_cols = [
                settings.get("lat", "lat"),
                settings.get("lon", "long")
            ]
        elif plot_type == "choropleth_zipcode":
            required_cols = [
                settings.get("zipcode_col", "zipcode"),
                settings.get("value_col", "price")
            ]

        missing_cols = [col for col in required_cols if col not in data.columns]
        if missing_cols:
            logger.warning(f"❌ 地理图 '{name}' 缺失字段: {missing_cols}，跳过")
            continue

        # 确定文件扩展名
        if plot_type == "folium_interactive":
            save_path = output_path / f"{name}.html"
        else:
            save_path = output_path / f"{name}.png"

        try:
            plot_func_map[plot_type](data, settings, str(save_path))
            logger.info(f"✅ 保存地理图 {name}: {save_path}")
        except Exception as e:
            logger.error(f"❌ 绘制地理图 {name} 失败: {e}")


# ========== 默认地理可视化配置 ==========
DEFAULT_GEO_CONFIG = {
    "price_geo": {
        "type": "scatter_geo",
        "lat": "lat",
        "lon": "long",
        "value_col": "price"
    },
    "density_geo": {
        "type": "heatmap_geo",
        "lat": "lat",
        "lon": "long"
    },
    "interactive_map": {
        "type": "folium_interactive",
        "lat": "lat",
        "lon": "long",
        "value_col": "price",
        "popup_cols": ["bedrooms", "bathrooms", "sqft_living", "zipcode"],  # 包含 zipcode
        "max_points": 3000
    },
    "zipcode_choropleth": {
        "type": "choropleth_zipcode",
        "zipcode_col": "zipcode",
        "value_col": "price",
        "agg_func": "median"
    }
}
