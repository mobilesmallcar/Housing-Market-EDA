# 地理可视化功能汇总
# src/visualization/impl/geo_plots_impl.py

"""
地理可视化功能汇总

- scatter_geo:      地理散点图（经度+纬度+颜色映射数值，如房价）
- heatmap_geo:      地理点密度热力图（二维直方图，展示聚集程度）
- choropleth_zipcode: 邮编分区着色图（需 Shapefile，按邮编聚合数值填色）
- folium_interactive: 交互式 Folium 地图（HTML，点可点击，按房价连续着色 + 图例）

特点：
- 支持缺失值处理与字段校验
- 自动适配 Shapefile 中的邮编字段名（如 ZCTA5CE20）
- 交互地图使用国内友好 CDN，避免加载失败
"""

import matplotlib.pyplot as plt
import pandas as pd
import geopandas as gpd
import folium
import matplotlib.cm as cm
import matplotlib.colors as colors

def plot_geo_scatter(
        data: pd.DataFrame,
        lat: str = "lat",
        lon: str = "long",
        value_col: str = "price",
        save_path: str = "geo_scatter.png",
        figsize=(10, 8),
        title: str = None
):
    """绘制地理散点图"""
    if lat not in data.columns or lon not in data.columns or value_col not in data.columns:
        raise ValueError(f"Required columns missing: {lat}, {lon}, or {value_col}")

    plt.figure(figsize=figsize)
    scatter = plt.scatter(
        data[lon],
        data[lat],
        c=data[value_col],
        cmap="viridis",
        s=12,
        alpha=0.7,
        edgecolor='w',
        linewidth=0.2
    )
    plt.colorbar(scatter, label=f"{value_col} (USD)")
    if title is None:
        title = f"{value_col} Geographic Distribution"
    plt.title(title, fontsize=14)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_geo_heatmap(
        data: pd.DataFrame,
        lat: str = "lat",
        lon: str = "long",
        save_path: str = "geo_heatmap.png",
        figsize=(10, 8),
        grid_size: int = 50,
        title: str = "Point Density Heatmap"
):
    """绘制地理点密度热力图"""
    if lat not in data.columns or lon not in data.columns:
        raise ValueError(f"Required columns missing: {lat} or {lon}")

    plt.figure(figsize=figsize)
    plt.hist2d(
        data[lon],
        data[lat],
        bins=grid_size,
        cmap="inferno"
    )
    plt.colorbar(label="Point Count")
    plt.title(title, fontsize=14)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_choropleth_zipcode(
        df: pd.DataFrame,
        shapefile_path: str,
        zipcode_col: str = "zipcode",
        value_col: str = "price",
        agg_func: str = "median",
        save_path: str = "choropleth_zipcode.png",
        figsize=(12, 8)
):
    # 👇 关键：替换为国内可访问 CDN
    import folium
    folium.folium._default_js = [
        ("https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js", "leaflet.js"),
    ]
    folium.folium._default_css = [
        ("https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css", "leaflet.css"),
    ]
    """绘制邮编分区着色图"""
    # 聚合数据
    df = df.copy()
    df[zipcode_col] = df[zipcode_col].astype(str)
    agg_data = df.groupby(zipcode_col)[value_col].agg(agg_func).reset_index()

    # 读取 Shapefile
    gdf = gpd.read_file(shapefile_path)

    # 字段名适配
    if zipcode_col not in gdf.columns:
        possible_cols = ["ZCTA5CE20", "ZIP_CODE", "ZIP", "GEOID"]
        for col in possible_cols:
            if col in gdf.columns:
                gdf = gdf.rename(columns={col: zipcode_col})
                break
        else:
            raise ValueError(f"❌ Shapefile 中未找到邮编字段！可用列: {gdf.columns.tolist()}")

    gdf[zipcode_col] = gdf[zipcode_col].astype(str)

    # 合并数据
    gdf_merged = gdf.merge(agg_data, on=zipcode_col, how="left")
    if value_col not in gdf_merged.columns:
        raise ValueError(f"❌ 合并后缺失 '{value_col}' 列！")

    # 绘图
    fig, ax = plt.subplots(1, 1, figsize=figsize)
    has_value = gdf_merged[gdf_merged[value_col].notna()]
    missing = gdf_merged[gdf_merged[value_col].isna()]

    has_value.plot(column=value_col, cmap="viridis", legend=True, ax=ax)
    if not missing.empty:
        missing.plot(ax=ax, color="lightgrey")

    ax.set_title(f"{value_col} by {zipcode_col}", fontsize=14)
    ax.set_axis_off()
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_folium_interactive(
    data: pd.DataFrame,
    lat: str = "lat",
    lon: str = "long",
    value_col: str = "price",
    popup_cols: list = None,
    save_path: str = "interactive_map.html",
    max_points: int = 5000
):
    """
    生成交互式 Folium 地图，按房价（value_col）连续着色，并添加颜色图例
    """
    required_cols = [lat, lon, value_col]
    if popup_cols:
        required_cols.extend(popup_cols)

    missing = [col for col in required_cols if col not in data.columns]
    if missing:
        raise ValueError(f"缺失字段: {missing}")

    if len(data) > max_points:
        df_plot = data.sample(n=max_points, random_state=42)
    else:
        df_plot = data.copy()

    # 确保 value_col 是数值型
    df_plot = df_plot.copy()
    df_plot[value_col] = pd.to_numeric(df_plot[value_col], errors='coerce')
    df_plot = df_plot.dropna(subset=[lat, lon, value_col])

    if df_plot.empty:
        raise ValueError("数据为空或缺失必要字段")

    center_lat = df_plot[lat].median()
    center_lon = df_plot[lon].median()
    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=10,
        tiles="CartoDB positron"
    )

    # 价格范围
    min_val = df_plot[value_col].min()
    max_val = df_plot[value_col].max()

    # 颜色映射：归一化 + colormap
    norm = colors.Normalize(vmin=min_val, vmax=max_val)
    cmap = cm.get_cmap("viridis")  # 可换为 "YlOrRd", "Reds", "Blues" 等

    # 添加所有标记
    for _, row in df_plot.iterrows():
        # 构建弹窗文本
        popup_text = f"<b>{value_col}:</b> ${row[value_col]:,.0f}"
        if popup_cols:
            for col in popup_cols:
                val = row[col]
                if pd.isna(val):
                    display_val = "N/A"
                elif isinstance(val, float):
                    display_val = f"{val:.1f}"
                else:
                    display_val = str(val)
                popup_text += f"<br><b>{col}:</b> {display_val}"

        # 根据房价计算颜色
        c = cmap(norm(row[value_col]))
        marker_color = colors.to_hex(c)

        folium.CircleMarker(
            location=[row[lat], row[lon]],
            radius=4,
            color=marker_color,
            fill=True,
            fillColor=marker_color,
            fillOpacity=0.7,
            popup=folium.Popup(popup_text, max_width=300)
        ).add_to(m)

    # ========== 添加连续色阶图例 ==========
    legend_html = f'''
    <div style="
            position: fixed; 
            bottom: 50px; left: 50px; width: 240px; height: 90px; 
            background-color: white; border:2px solid grey; 
            z-index:9999; font-size:14px; padding:10px; border-radius:4px;">
        <b>房价分布（{value_col}）</b><br>
        <div style="display: flex; align-items: center; margin-top: 5px;">
            <div style="
                width: 150px; height: 15px; 
                background: linear-gradient(to right, #440154, #482878, #3e4989, #31688e, #26828e, #1f9e89, #35b779, #6ece58, #b5de2b, #fde725);
                margin-right: 10px;
            "></div>
            <div style="display: flex; flex-direction: column; font-size:12px;">
                <span>${min_val:,.0f}</span>
                <span>${max_val:,.0f}</span>
            </div>
        </div>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))

    # 保存 HTML
    m.save(save_path)
