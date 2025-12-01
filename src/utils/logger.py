# 日志工具
# src/utils/logger.py

from src.utils.config import get_project_root
import logging
import yaml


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


# # 测试一下
# logger = setup_logging('xsy')
# logger.info("test first start.")
