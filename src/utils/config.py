# 获取配置

from pathlib import Path
import yaml


def get_project_root() -> Path:
    """获取项目根目录（包含 config/config.yaml 的目录）"""
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "config" / "config.yaml").exists():
            return parent
    return Path.cwd()


def _load_raw_config() -> dict:
    """内部函数：加载原始 YAML 配置（避免重复读取）"""
    config_path = get_project_root() / "config" / "config.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


# =====================获取相关配置==========================

# 全局缓存配置（模块级单例）
_RAW_CONFIG = _load_raw_config()


def get_cleaning_config():
    """获取数据清洗相关配置（按固定顺序返回元组）"""
    cfg = _RAW_CONFIG.get("data_cleaning", {})
    return (
        cfg.get("drop_duplicates", True),  # bool
        cfg.get("handle_missing", "drop"),  # str
        cfg.get("iqr_factor", 1.5)  # float
    )


def get_input_data_path() -> Path:
    """获取原生数据位置"""
    rel_path = _RAW_CONFIG.get("paths", {}).get("raw_data", "data/raw/house_sales.csv")
    return get_project_root() / rel_path

#经纬度专用
def get_shp_data_path() -> str:
    """获取原生数据位置"""
    rel_path = _RAW_CONFIG.get("paths", {}).get("shp_data", "data/raw/King_County_Parcels___parcel_area.shp")

    return str(get_project_root() / rel_path)


def get_output_data_path() -> Path:
    """获取清洗后数据路径（processed_data）"""
    rel_path = _RAW_CONFIG.get("paths", {}).get("processed_data", "data/processed/cleaned.csv")
    return get_project_root() / rel_path


def get_analysis_config():
    """获取数据清洗相关配置（按固定顺序返回元组）"""
    cfg = _RAW_CONFIG.get("analysis", {})
    return (
        cfg.get("top_k", 10),
        cfg.get("top_zip_k", 20),
        cfg.get("corr_method", "pearson"),
        cfg.get("time_granularity", "year")
    )


def get_report_data_path():
    """
    获取统一的输出路径配置
    返回: (reports_dir: Path, figures_dir: Path)
    """
    project_root = get_project_root()
    output_config = _RAW_CONFIG.get("paths", {})

    return (
        project_root / output_config.get("reports_dir", "reports"),
        project_root / output_config.get("figures_dir", "reports/figure")
    )
