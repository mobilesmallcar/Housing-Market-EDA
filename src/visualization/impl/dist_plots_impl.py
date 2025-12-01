# 分布图（房价直方图、箱线图）

# src/visualization/dist_plots_impl.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


"""
分布图可视化功能汇总

- hist:        连续变量直方图（可分组 hue）
- kde:         连续变量核密度估计图（平滑分布）
- count:       分类变量频次柱状图（自动统计 count）
- box:         箱线图（单变量或按分类分组，展示分布与异常值）
- violin:      小提琴图（结合箱线与密度，更精细展示分布形状）

所有图表均支持：
- 自动保存为高分辨率 PNG（300 DPI）
- 中文友好标题
- 紧凑布局（bbox_inches='tight'）
"""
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
