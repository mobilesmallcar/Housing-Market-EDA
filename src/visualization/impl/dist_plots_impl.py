# 分布图（房价直方图、箱线图）

# src/visualization/dist_plots_impl.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# hist    单（可分组）      连续变量分布（清洗前后对比）
# kde     单（可分组）      平滑分布，避免箱数影响
# count   单（分类）        类别频次（区域、房型等）
# box双    （数值+分类）     分组分布 + 异常值
# violin  双（数值+分类）    分组密度分布（更精细）

# hist / kde / count 本质是单变量图，但可通过 hue 支持双变量（一个数值/分类 + 一个分组）
# box / violin 天然是双变量图（Y=数值，X=分类）
# visualization/
# ├── base_plots.py          # setup_plot_style
# ├── dist_plots_impl.py          # hist, kde, count, box, violin
# ├── relation_plots_impl.py      # scatter, regplot, lmplot, jointplot, heatmap
# ├── group_plots.py         # barplot, countplot, stacked bar/area
# ├── time_plots_impl.py          # line, area, stacked line
# └── geo_plots_impl.py           # 地图相关
def plot_histogram(
        data: pd.DataFrame,
        x: str,
        hue: str = None,
        bins: int = 30,
        save_path: str = "histogram.png",
        figsize=(8, 5)
):
    """
    绘制直方图（单变量/分组）
    - 适用于连续变量
    - 可选分组（hue）
    """
    plt.figure(figsize=figsize)
    sns.histplot(data=data, x=x, hue=hue, bins=bins, kde=False)
    plt.title(f"{x} 分布直方图")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_kde(
        data: pd.DataFrame,
        x: str,
        hue: str = None,
        save_path: str = "kde.png",
        figsize=(8, 5)
):
    """
    绘制核密度估计图（单变量/分组）
    - 平滑版直方图
    """
    plt.figure(figsize=figsize)
    sns.kdeplot(data=data, x=x, hue=hue, fill=True)
    plt.title(f"{x} 核密度估计")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_count(
        data: pd.DataFrame,
        x: str,
        hue: str = None,
        save_path: str = "countplot.png",
        figsize=(8, 5)
):
    """
    绘制计数图（分类变量频次）
    - 适用于离散/分类变量
    - 自动按 x 统计 count
    """
    plt.figure(figsize=figsize)
    sns.countplot(data=data, x=x, hue=hue)
    plt.title(f"{x} 类别频次")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()
# import seaborn as sns
# import matplotlib.pyplot as plt
#
# def plot_boxplot(data, x=None, y=None, save_path=None, figsize=(8, 5)):
#     plt.figure(figsize=figsize)
#     if x is not None and y is not None:
#         sns.boxplot(data=data, x=x, y=y)
#     elif y is not None:
#         sns.boxplot(data=data, y=y)
#     else:
#         raise ValueError("boxplot 至少需要指定 y 或 x+y")
#     if save_path:
#         plt.savefig(save_path, bbox_inches='tight')
#     plt.close()
#
# def plot_violin(data, x=None, y=None, save_path=None, figsize=(8, 5)):
#     plt.figure(figsize=figsize)
#     if x is not None and y is not None:
#         sns.violinplot(data=data, x=x, y=y)
#     elif y is not None:
#         sns.violinplot(data=data, y=y)
#     else:
#         raise ValueError("violinplot 至少需要指定 y 或 x+y")
#     if save_path:
#         plt.savefig(save_path, bbox_inches='tight')
#     plt.close()

def plot_boxplot(
        data: pd.DataFrame,
        y: str,
        x: str = None,
        hue: str = None,
        save_path: str = "boxplot.png",
        figsize=(8, 5)
):
    """
    绘制箱线图
    - 若 x=None：单变量箱线图
    - 若 x 有值：分组箱线图（y vs x）
    """
    plt.figure(figsize=figsize)
    if x is None:
        sns.boxplot(data=data, y=y, hue=hue)
        plt.title(f"{y} 箱线图")
    else:
        sns.boxplot(data=data, x=x, y=y, hue=hue)
        plt.title(f"{y} 按 {x} 分组箱线图")
        plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_violin(
        data: pd.DataFrame,
        y: str,
        x: str = None,
        hue: str = None,
        save_path: str = "violin.png",
        figsize=(8, 5)
):
    """
    绘制小提琴图（箱线图 + 密度）
    - 更精细展示分布形状
    """
    plt.figure(figsize=figsize)
    if x is None:
        sns.violinplot(data=data, y=y, hue=hue)
        plt.title(f"{y} 小提琴图")
    else:
        sns.violinplot(data=data, x=x, y=y, hue=hue)
        plt.title(f"{y} 按 {x} 分组小提琴图")
        plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()
# def generate_distribution_plots(df: pd.DataFrame, figure_dir: Path):
#     """统一入口：生成所有分布图"""
#     figure_dir = Path(figure_dir)
#     figure_dir.mkdir(parents=True, exist_ok=True)
# 
#     plot_price_distribution(df, figure_dir / "hist_price.png")
#     plot_bedrooms_distribution(df, figure_dir / "hist_bedrooms.png")
#     plot_price_by_bedrooms(df, figure_dir / "box_price_by_bedrooms.png")
#     plot_price_vs_sqft(df, figure_dir / "scatter_price_vs_sqft.png")
# 
# 
# def plot_price_distribution(df: pd.DataFrame, output_path: Path):
#     """房价直方图"""
# 
#     plt.figure(figsize=(8, 5))
#     sns.histplot(df["price"].dropna(), kde=True, bins=30)
#     plt.title("房价分布")
#     plt.tight_layout()
#     plt.savefig(output_path, dpi=300)
#     plt.close()
# 
# 
# def plot_bedrooms_distribution(df: pd.DataFrame, output_path: Path):
#     """卧室数量直方图"""
# 
#     plt.figure(figsize=(8, 5))
#     sns.histplot(df["bedrooms"].dropna(), bins=range(1, int(df["bedrooms"].max()) + 2))
#     plt.title("卧室数量分布")
#     plt.tight_layout()
#     plt.savefig(output_path, dpi=300)
#     plt.close()
# 
# 
# def plot_price_by_bedrooms(df: pd.DataFrame, output_path: Path):
#     """房价 vs 卧室数 箱线图"""
# 
#     df_filtered = df[df["bedrooms"].between(1, 6)].copy()
#     plt.figure(figsize=(10, 6))
#     sns.boxplot(data=df_filtered, x="bedrooms", y="price")
#     plt.title("不同卧室数量下的房价分布")
#     plt.tight_layout()
#     plt.savefig(output_path, dpi=300)
#     plt.close()
# 
# 
# def plot_price_vs_sqft(df: pd.DataFrame, output_path: Path):
#     """房价 vs 面积 散点图"""
# 
#     plt.figure(figsize=(8, 6))
#     sns.scatterplot(data=df, x="sqft_living", y="price", alpha=0.6)
#     plt.title("房价与居住面积关系")
#     plt.tight_layout()
#     plt.savefig(output_path, dpi=300)
#     plt.close()
