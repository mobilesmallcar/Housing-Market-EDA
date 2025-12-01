# 关系图（散点图、热力图）
# src/visualization/relation_plots_impl.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from src.visualization.base_plots import setup_plot_style

"""
相关性分析图表（双变量 / 多变量）

# chart_type    变量数        用途说明
# hist          单（可分组）   连续变量分布（清洗前后对比）
# kde           单（可分组）   平滑分布，避免箱数影响
# count         单（分类）     类别频次（区域、房型等）
# box           双（数值+分类） 分组分布 + 异常值
# violin        双（数值+分类） 分组密度分布（更精细）

# scatter       双（连续+连续） 散点关系（如 price vs area）
# regplot       双（连续+连续） 带拟合线的散点
# hexbin        双（连续+连续） 高密度散点替代
# kde_2d        双（连续+连续） 二维密度分布
# heatmap       多变量         全局相关系数矩阵
# top_corr_bar  多变量         Top 高相关对条形图（报告用）
"""

# ========== 优化版：散点图 ==========
def plot_scatter(
        data: pd.DataFrame,
        x: str,
        y: str,
        hue: str = None,
        save_path: str = "scatter.png",
        figsize=(8, 6),
        alpha: float = 0.3,  # 默认透明度
        edgecolor: str = 'w',  # 白色边框，增强对比
        linewidths: float = 0.5,  # 边框宽度
        title: str = None  # 可选自定义标题
):
    """
    绘制优化版散点图（自动处理重叠、增强视觉效果）
    """
    plt.figure(figsize=figsize)

    if hue is not None:
        sns.scatterplot(
            data=data,
            x=x,
            y=y,
            hue=hue,
            alpha=alpha,
            edgecolor=edgecolor,
            linewidths=linewidths
        )
    else:
        sns.scatterplot(
            data=data,
            x=x,
            y=y,
            alpha=alpha,
            edgecolor=edgecolor,
            linewidths=linewidths
        )

    # 自动标题
    if title is None:
        title = f"{y} vs {x}"
    plt.title(title, fontsize=12, fontweight='bold')
    plt.xlabel(x, fontsize=10)
    plt.ylabel(y, fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


# ========== 优化版：带拟合线的散点图 ==========
def plot_regplot(
        data: pd.DataFrame,
        x: str,
        y: str,
        save_path: str = "regplot.png",
        figsize=(8, 6),
        scatter_alpha: float = 0.3,  # 散点透明度
        scatter_edgecolor: str = 'w',  # 散点边框
        scatter_linewidths: float = 0.5,
        line_color: str = 'red',  # 拟合线颜色
        line_width: float = 2.0,  # 拟合线宽度
        title: str = None  # 可选自定义标题
):
    """
    绘制优化版 regplot（散点 + 拟合线），增强视觉对比和趋势可见性
    """
    plt.figure(figsize=figsize)

    sns.regplot(
        data=data,
        x=x,
        y=y,
        scatter_kws={
            "alpha": scatter_alpha,
            "edgecolor": scatter_edgecolor,
            "linewidths": scatter_linewidths
        },
        line_kws={
            "color": line_color,
            "lw": line_width
        }
    )

    # 自动标题
    if title is None:
        title = f"{y} vs {x}（带拟合线）"
    plt.title(title, fontsize=12, fontweight='bold')
    plt.xlabel(x, fontsize=10)
    plt.ylabel(y, fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_scatter_with_hue_zero(
        data: pd.DataFrame,
        x: str,
        y: str,
        zero_col: str,  # 如 "sqft_basement"
        save_path: str = "scatter_hue_zero.png",
        figsize=(8, 6),
        alpha: float = 0.4,
        edgecolor: str = 'w',
        linewidths: float = 0.5
):
    """
    对于含大量零值的变量（如 sqft_basement），新建一列 has_{col} 作为 hue
    """
    col_name = zero_col
    has_col = f"has_{col_name}"
    data = data.copy()  # 避免修改原数据
    data[has_col] = data[col_name] > 0

    plt.figure(figsize=figsize)
    sns.scatterplot(
        data=data,
        x=x,
        y=y,
        hue=has_col,
        palette=['lightgray', 'blue'],  # 无地下室：灰色，有地下室：蓝色
        alpha=alpha,
        edgecolor=edgecolor,
        linewidths=linewidths
    )
    plt.title(f"{y} vs {x}（按是否有{col_name}分组）", fontsize=12, fontweight='bold')
    plt.xlabel(x, fontsize=10)
    plt.ylabel(y, fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()
    

# hexbin    双（连续+连续）     高密度散点替代
def plot_hexbin(
        data: pd.DataFrame,
        x: str,
        y: str,
        save_path: str = "hexbin.png",
        gridsize=20,
        figsize=(8, 6)
):
    plt.figure(figsize=figsize)
    plt.hexbin(data[x], data[y], gridsize=gridsize, cmap="Blues")
    plt.colorbar(label="频次")
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(f"{y} vs {x}（蜂窝图）")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


# kde_2d    双（连续+连续）     二维密度分布
def plot_kde_2d(
        data: pd.DataFrame,
        x: str,
        y: str,
        save_path: str = "kde2d.png",
        figsize=(8, 6)
):
    plt.figure(figsize=figsize)
    sns.kdeplot(data=data, x=x, y=y, fill=True, cmap="viridis", thresh=0.05)
    plt.title(f"{y} vs {x}（二维密度）")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


# heatmap   多变量             全局相关系数矩阵
def plot_correlation_heatmap(
        corr: pd.DataFrame,
        save_path: str = "corr_heatmap.png",
        method="Pearson",
        figsize=(10, 8)
):
    plt.figure(figsize=figsize)
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        square=True,
        cbar_kws={"shrink": 0.8}
    )
    plt.title(f"{method} 相关系数热力图", fontsize=14)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


# top_corr_bar  多变量         Top 高相关对条形图（报告用）
def plot_top_correlations_bar(
        top_pairs: pd.Series,
        save_path: str = "top_corr_bar.png",
        figsize=(10, 6)
):
    labels = [f"{a} vs {b}" for a, b in top_pairs.index]
    plt.figure(figsize=figsize)
    plt.barh(range(len(labels)), top_pairs.values)
    plt.yticks(range(len(labels)), labels)
    plt.xlabel("相关系数（绝对值）")
    plt.title("Top 高相关特征对")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()
