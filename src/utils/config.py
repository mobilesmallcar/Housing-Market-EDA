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
    cfg = _RAW_CONFIG["data_cleaning"]
    return (
        cfg["drop_duplicates"],  # bool
        cfg["handle_missing"],  # str
        cfg["iqr_factor"]  # float
    )


def get_input_data_path() -> Path:
    """获取原生数据位置"""
    project_root = get_project_root()
    raw_data_path = project_root / _RAW_CONFIG["paths"]["raw_data"]
    return raw_data_path


def get_output_data_path() -> Path:
    """获取清洗后数据路径（processed_data）"""
    rel_path = _RAW_CONFIG["paths"]["processed_data"]
    return get_project_root() / rel_path


def get_analysis_config():
    """获取数据清洗相关配置（按固定顺序返回元组）"""
    cfg = _RAW_CONFIG["analysis"]
    return (
        cfg["correlation_top_k"],
        cfg["group_by_age_bins"],
        cfg["corr_method"],
    )


def get_report_data_path():
    """获取报告数据位置"""
    project_root = get_project_root()
    reports_dir = project_root / _RAW_CONFIG["paths"]["reports_dir"]
    figures_dir = project_root / _RAW_CONFIG["paths"]["figures_dir"]
    return (
        reports_dir,
        figures_dir
    )
