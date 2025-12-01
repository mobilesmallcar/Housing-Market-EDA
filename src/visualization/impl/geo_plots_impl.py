# 地理可视化（邮编热力图、地图）
# src/visualization/geo_plots_impl.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 地理可视化库
import folium
from folium.plugins import HeatMap
import warnings

warnings.filterwarnings("ignore", message=".*initial implementation of ParallelAccelerator.*")


# 静态地图（如需）
# import plotly.express as px
def generate_geo_visualizations(df: pd.DataFrame, figure_dir: Path):
    """
    统一入口：生成地理相关可视化
    """
    figure_dir = Path(figure_dir)
    figure_dir.mkdir(parents=True, exist_ok=True)

    # 1. Folium 交互式热力图（HTML）
    folium_path = figure_dir / "geo_zipcode_map.html"
    plot_folium_heatmap(df, folium_path)

    # 2. 邮编房价条形图（静态 PNG，便于放入报告）
    bar_path = figure_dir / "bar_avg_price_by_zipcode.png"
    plot_price_by_zipcode_bar(df, bar_path, top_k=20)


def plot_folium_heatmap(df: pd.DataFrame, output_path: Path):
    """
    使用 Folium 生成交互式热力图（基于 lat/long + price）
    """
    # 确保必要字段存在
    if not {"lat", "long", "price"}.issubset(df.columns):
        return

    # 移除缺失值
    df_geo = df[["lat", "long", "price"]].dropna()
    if df_geo.empty:
        return

    # 可选：对价格做对数变换，避免极端值影响热力
    # df_geo = df_geo.copy()
    # df_geo["price_log"] = np.log1p(df_geo["price"])
    # heat_data = df_geo[["lat", "long", "price_log"]].values.tolist()

    heat_data = df_geo[["lat", "long", "price"]].values.tolist()

    # 创建地图（中心为数据均值）
    center_lat = df_geo["lat"].mean()
    center_lon = df_geo["long"].mean()
    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=11,
        tiles="CartoDB positron"  # 简洁底图
    )

    # 添加热力层
    HeatMap(
        heat_data,
        radius=15,
        blur=10,
        min_opacity=0.5,
        max_zoom=18
    ).add_to(m)

    # 保存 HTML
    m.save(output_path)
    print(f"✅ Folium 热力图已保存至: {output_path}")


def plot_price_by_zipcode_bar(df: pd.DataFrame, output_path: Path, top_k=20):
    """
    邮编 vs 平均房价（条形图，Top K）
    """
    if "zipcode" not in df.columns or "price" not in df.columns:
        return

    # 按邮编聚合平均房价
    zipcode_stats = (
        df.groupby("zipcode")["price"]
        .agg(["mean", "count"])
        .rename(columns={"mean": "avg_price", "count": "n_houses"})
        .query("n_houses >= 10")  # 过滤样本太少的邮编
        .sort_values("avg_price", ascending=False)
        .head(top_k)
    )

    if zipcode_stats.empty:
        return

    plt.figure(figsize=(10, 6))
    sns.barplot(
        x=zipcode_stats.index.astype(str),
        y=zipcode_stats["avg_price"]
    )
    plt.title(f"Top {top_k} 邮编平均房价（样本≥10）")
    plt.xlabel("邮编")
    plt.ylabel("平均房价 ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
