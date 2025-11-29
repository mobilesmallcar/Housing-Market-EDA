# 日志工具
# src/utils/logger.py


import logging
from pathlib import Path
import yaml


def get_data_path() -> Path:
    """获取原生数据位置"""
    project_root = get_project_root()
    config = get_config_path()
    raw_data_path = project_root / config["paths"]["raw_data"]
    return raw_data_path


def get_config_path() -> Path:
    """获取config文件位置"""
    project_root = get_project_root()
    # 自动适配操作系统
    config_path = project_root / "config" / "config.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        import yaml
        config = yaml.safe_load(f)
    return config


def get_project_root() -> Path:
    """获取项目根目录（包含 config/ 的目录）"""
    # 从当前文件向上查找
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "config" / "config.yaml").exists():
            return parent
    # 如果找不到，回退到当前工作目录
    return Path.cwd()


def setup_logging(name: str = None):
    """
    初始化日志器。每个模块调用时传入 __name__。
    自动查找项目根目录下的 config/config.yaml。
    """
    project_root = get_project_root()
    config_path = project_root / "config" / "config.yaml"

    if not config_path.exists():
        raise FileNotFoundError(f"配置文件未找到: {config_path}")

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    log_config = config.get("logging", {})
    level = getattr(logging, log_config.get("level", "INFO").upper())
    logs_dir = project_root / config["paths"]["logs_dir"]
    logs_dir.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name or __name__)
    logger.setLevel(level)

    # 避免重复 handler
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 控制台
    if log_config.get("console", True):
        ch = logging.StreamHandler()
        ch.setFormatter(formatter)
        logger.addHandler(ch)

    # 文件
    if log_config.get("file", True):
        fh = logging.FileHandler(logs_dir / "project.log", encoding="utf-8")
        fh.setFormatter(formatter)
        logger.addHandler(fh)

    return logger


# 测试一下
logger = setup_logging('xsy')
logger.info("test first start.")
