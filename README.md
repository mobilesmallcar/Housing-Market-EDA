# 房地产房价预测与市场分析工程化项目

基于 King County（西雅图地区）房屋销售数据，进行全面的探索性数据分析（EDA）、特征工程、
可视化展示，并具备良好的工程化结构，适合作为数据分析/数据科学简历项目。

## 快速启动

### 1. 安装依赖:
```python
pip install -r requirements.txt
```
### 2.准备数据:
将 `house_sales.csv` 放入 `data/raw/`
### 3.启动项目
```python
python main.py
```
## 项目特色
- **工程化**: 模块化 (data/analysis/visualization/utils)，配置化 (YAML)，日志系统
- **分析全面**: 描述统计、相关性、分组、时间序列
- **可视化丰富**: 20+ 张高清图 (Matplotlib/Seaborn/Plotly/Folium)，含地理热力图
- **交互展示**: Streamlit 仪表盘，一键启动
- **每个文件**: 带功能说明 + 完成度 + TODO 清单

## 已完成功能清单（v1.0）
用表格标记你的进度（打开 README 编辑打钩）：

| 序号 | 功能模块 | 状态 | 测试方式 | 备注 |
|------|----------|--|----------|------|
| 1 | 完整工程化目录结构 | ❌ | `tree .` 或文件浏览器 | 企业级规范 |
| 2 | config.yaml 配置化 | ❌ | 修改路径/参数，重跑 main.py | 路径、IQR 等可调 |
| 3 | 专业日志系统 | ❌ | 运行 main.py 看输出 | 每个模块都有 logger |
| 4 | 数据读取+清洗+异常值 (IQR) | ❌ | main.py 自动 | 支持 sample 数据 |
| 5 | 特征工程 (房龄/翻新/分组等) | ❌ | print df.columns | 5+ 新特征 |
| 6 | 描述性统计 (均值/中位数/四分位) | ❌ | main.py 输出 | 数值列全覆盖 |
| 7 | 相关性分析 (Pearson 热力图) | ❌ | main.py + 热力图保存 | 排序 Top 相关 |
| 8 | 分组分析 (邮编/翻新/房龄) | ❌ | main.py 输出表格 | Top 20 邮编 |
| 9 | 时间序列 (每年房价趋势) | ❌ | 折线图保存 | 翻新对比 |
| 10 | 基础分布图 (直方/箱线/散点) | ❌ | reports/figures/ | 房价/卧室 等 |
| 11 | 地理可视化 (Folium 热力 + Plotly 地图) | ❌ | geo_zipcode_map.html + app.py | 邮编房价颜色编码 |
| 12 | Plotly 交互图 (条形/线/散点) | ❌ | app.py 大屏 | 鼠标悬停/缩放 |
| 13 | Streamlit 大屏 (仪表盘 + 指标) | ❌ | streamlit run app.py | 浏览器交互，面试神器 |
| 14 | 自动保存高清图表 (PNG 300 DPI) | ❌ | reports/figures/ | 直接用于 PPT/报告 |
```
house_price_analysis_project/
├── README.md                              # 项目说明文档
├── requirements.txt                       # 依赖包
├── config/
│   └── config.yaml                        # 配置文件（路径、参数等）
├── data/
│   └── raw/
│       └── house_sales.csv                # 原始数据（git忽略）
├── src/
│   ├── __init__.py
│   ├── data/
│   │   ├── __init__.py
│   │   ├── load_data.py                   # 数据读取
│   │   ├── clean_data.py                  # 数据清洗
│   │   └── feature_engineer.py            # 特征工程
│   ├── analysis/
│   │   ├── __init__.py
│   │   ├── descriptive_stats.py           # 描述性统计
│   │   ├── correlation_analysis.py        # 相关性分析
│   │   ├── group_analysis.py              # 分组统计（区域、翻新、房龄）
│   │   └── time_series_analysis.py        # 时间序列分析
│   ├── visualization/
│   │   ├── __init__.py
│   │   ├── base_plots.py                  # 基础图表设置（中文字体、美化）
│   │   ├── dist_plots.py                  # 分布图（房价直方图、箱线图）
│   │   ├── relation_plots.py              # 关系图（散点图、热力图）
│   │   ├── geo_plots.py                   # 地理可视化（邮编热力图、地图）
│   │   └── time_plots.py                  # 时间趋势图
│   └── utils/
│       ├── __init__.py
│       ├── logger.py                      # 日志工具
│       └── helpers.py                     # 通用工具函数
├── notebooks/                             # 可选：探索性分析笔记本
│   └── exploratory_analysis.ipynb
├── reports/
│   └── figures/                           # 自动保存所有图表
├── main.py                                # 主入口脚本
└── generate_project.py                    # 【你现在要跑的】自动生成脚本
```