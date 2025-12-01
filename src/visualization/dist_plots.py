# src/visualization/dist_plots.py
import pandas as pd
from pathlib import Path

from src.utils import setup_logging

from src.visualization.impl.dist_plots_impl import (
    plot_histogram,
    plot_kde,
    plot_boxplot,
    plot_violin,
    plot_count
)

logger = setup_logging(__name__)


# ========== 统一入口函数 ==========
def generate_univariate_plots(
        df: pd.DataFrame,
        config: dict,
        output_dir: str = "report/figure/dist",
        figsize=(8, 5)
):
    """
    根据配置字典，为 DataFrame 的单变量生成分布图。

    参数:
        df: 输入 DataFrame
        config: 字典，key=字段名，value=图表类型列表
                支持的图表类型: 'hist', 'kde', 'box', 'violin', 'count', 'pie'
        output_dir: 图片保存目录
        figsize: 图像大小（传递给底层绘图函数）

    示例:
        config = {
            "price": ["hist", "kde", "box"],
            "area": ["hist", "box"],
            "bedrooms": ["count"]
        }
        generate_univariate_plots(df, config, "report/figure/dist")
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # 图表类型映射到函数
    plot_func_map = {
        "hist": lambda data, x, save: plot_histogram(data, x=x, save_path=save, figsize=figsize),
        "kde": lambda data, x, save: plot_kde(data, x=x, save_path=save, figsize=figsize),
        "box": lambda data, x, save: plot_boxplot(data, y=x, save_path=save, figsize=figsize),
        "violin": lambda data, x, save: plot_violin(data, y=x, save_path=save, figsize=figsize),
        "count": lambda data, x, save: plot_count(data, x=x, save_path=save, figsize=figsize),
    }

    for col, plot_types in config.items():
        if col not in df.columns:
            logger.warning(f"❌ 字段 '{col}' 不存在，跳过绘图")
            continue

        for pt in plot_types:
            if pt not in plot_func_map:
                logger.warning(f"❌ 不支持的图表类型: {pt}，跳过")
                continue

            save_path = output_path / f"{col}_{pt}.png"
            try:
                plot_func_map[pt](df, col, str(save_path))
                logger.info(f"✅ 保存 {col} 的 {pt} 图: {save_path}")
            except Exception as e:
                logger.error(f"❌ 绘制 {col} 的 {pt} 图失败: {e}")


# ========== 默认配置（供你直接使用） ==========
DEFAULT_DIST_CONFIG = {
    "price": ["hist", "kde", "box"],  # 房价：连续变量
    "sqft_above": ["hist", "box"],  # 地上面积（平方米）：连续变量
    "sqft_basement": ["hist", "box"],  # 地下室面积（平方米）：连续变量
    "bedrooms": ["count"],  # 卧室数量：离散变量
    # 可继续添加其他字段
}
