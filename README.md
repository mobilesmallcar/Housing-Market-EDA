# 🏠 中国/西雅图房价市场探索性数据分析（EDA）

> 基于 King County（西雅图地区）房屋销售数据，进行全面的探索性数据分析（EDA）、特征工程、
> 可视化展示，并具备良好的工程化结构，所以本项目以他作为数据源。一个模块化、可配置、高可复现的房价数据探索项目，支持分布、地理、分组、关系、时间五大维度分析

## 1️⃣ 快速介绍

### 1.1🛠️ 工具栈

- **数据处理**：`pandas`, `numpy`
- **可视化**：
    - 静态图：`seaborn` + `matplotlib`
    - 地理图：`folium`（交互式 HTML）、`geopandas`（分区着色图）
- **工程结构**：模块化设计、配置驱动、日志记录
- **环境管理**：`conda` / `pip` + `requirements.txt`

### 1.2📊 数据源

#### 1.2.1🔹 主数据文件

- **路径**：`/data/raw/kc_house_data.csv`
- **内容**：King County（西雅图地区）2014–2015 年房屋销售记录，包含约 21,600 条样本。
- **字段说明**：详见项目内 [`/data/raw/README.md`](data/raw/README.md)
- **原始来源**：
    - 该数据集最初由用户 **harlfoxem** 上传至 Kaggle，
> - License: [CC0: Public Domain](https://creativecommons.org/publicdomain/zero/1.0/)
> - 地区：美国华盛顿州 King County（含西雅图）
> - 时间：2014–2015 年
> - 样本量：约 21,600 条
> - 数据👉 [House Sales in King County, USA](https://www.kaggle.com/datasets/harlfoxem/housesalesprediction)

#### 1.2.2🔹 地理边界数据

- **Shapefile（用于邮编分区图）**：
    - 来源：King County 官方开放地理数据平台
    - 👉 [Zipcodes for King County and Surrounding Area (Shorelines)](https://gis-kingcounty.opendata.arcgis.com/datasets/06da0f67fc1948e3aae93063750ad02b_790/explore)
- **GeoJSON**：
    - 同上：[Zipcodes for King County and Surrounding Area (Shorelines)](https://gis-kingcounty.opendata.arcgis.com/datasets/06da0f67fc1948e3aae93063750ad02b_790/explore)


### 1.3🎯 实现目标

| 序号 | 功能模块                          | 状态 | 测试方式                          | 备注            |
|----|-------------------------------|----|-------------------------------|---------------|
| 1  | 完整工程化目录结构                     | ✅  | `tree .` 或文件浏览器               | 企业级规范         |
| 2  | config.yaml 配置化               | ✅  | 修改路径/参数，重跑 main.py            | 路径、IQR 等可调    |
| 3  | 专业log日志系统                     | ✅  | 运行 main.py 看输出                | 每个模块都有 logger |
| 4  | 数据读取+清洗+异常值 (IQR)             | ✅  | main.py 自动                    | 支持 sample 数据  |
| 5  | 特征工程 (房龄/翻新/分组等)              | ✅  | print df.columns              | 5+ 新特征        |
| 6  | 描述性统计 (均值/中位数/四分位)            | ✅  | main.py 输出                    | 数值列全覆盖        |
| 7  | 相关性分析 (Pearson 热力图)           | ✅  | main.py + 热力图保存               | 排序 Top 相关     |
| 8  | 分组分析 (邮编/翻新/房龄)               | ✅  | main.py 输出表格                  | Top 20 邮编     |
| 9  | 时间序列 (每年房价趋势)                 | ✅  | 折线图保存                         | 翻新对比          |
| 10 | 基础分布图 (直方/箱线/散点)              | ✅  | reports/figures/              | 房价/卧室 等       |
| 11 | 地理可视化 (Folium 热力 + Plotly 地图) | ✅  | geo_zipcode_map.html + app.py | 邮编房价颜色编码      |
| 12 | Plotly 交互图 (条形/线/散点)          | ❌  | app.py 大屏                     | 鼠标悬停/缩放       |
| 13 | Streamlit 大屏 (仪表盘 + 指标)       | ❌  | streamlit run app.py          | 浏览器交互         |
| 14 | 自动保存高清图表 (PNG 300 DPI)        | ✅  | reports/figures/              | 直接用于 PPT/报告   |

## 2️⃣ 项目架构

### 2.1项目目录

```
├── Housing-Market-EDA/
│   ├── README.md 
│   ├── main.py   # 主程序入口
│   ├── print_project_tree.py # 执行可查看项目整体目录,文件解释以第一行为准
│   ├── requirements.txt # 项目所需库包
│   ├── config/
│   │   ├── config.yaml
│   ├── data/
│   │   ├── processed/
│   │   │   ├── cleaned.csv  # 数据清洗后的保存文件
│   │   ├── raw/
│   │   │   ├── README.md     # 对数据源字段解释
│   │   │   ├── kc_house_data.csv  # 用king country作为数据源
│   │   │   ├── zipcodes/
│   │   │   │   ├── Zipcodes_for_King_County_and_Surrounding_Area_(Shorelines)___zipcode_shore_area.cpg
│   │   │   │   ├── Zipcodes_for_King_County_and_Surrounding_Area_(Shorelines)___zipcode_shore_area.dbf
│   │   │   │   ├── Zipcodes_for_King_County_and_Surrounding_Area_(Shorelines)___zipcode_shore_area.prj
│   │   │   │   ├── Zipcodes_for_King_County_and_Surrounding_Area_(Shorelines)___zipcode_shore_area.shp
│   │   │   │   ├── Zipcodes_for_King_County_and_Surrounding_Area_(Shorelines)___zipcode_shore_area.shx
│   │   │   │   ├── Zipcodes_for_King_County_and_Surrounding_Area_(Shorelines)___zipcode_shore_area.xml
│   │   │   ├── zipcodes_geojson/
│   │   │   │   ├── zipcode_shore_area.geojson
│   ├── logs/
│   │   ├── project.log  #项目日志输出位置
│   ├── notebooks/
│   │   ├── exploratory_analysis.ipynb 
│   ├── reports/   ## 执行项目所生成的文件
│   ├── src/
│   │   ├── __init__.py  # 包初始化
│   │   ├── analysis/
│   │   │   ├── __init__.py  # 导出全套分析流程，全部在封装在一个分析文件里
│   │   │   ├── analysis_core.py  # 统一分析入口：整合描述性统计、相关性分析、分组分析
│   │   │   ├── correlation_analysis.py  # 相关性分析
│   │   │   ├── descriptive_stats.py  # 描述性统计
│   │   │   ├── group_analysis.py  # 分组统计（区域、翻新、房龄）
│   │   │   ├── time_series_analysis.py  # 时间序列分析
│   │   ├── data/
│   │   │   ├── __init__.py  # 导出清洗工具
│   │   │   ├── clean_data.py  # 数据情绪
│   │   │   ├── feature_engineer.py  # 特征工程
│   │   │   ├── load_data.py  # 数据加载
│   │   ├── utils/
│   │   │   ├── __init__.py  # 导出配置相关函数
│   │   │   ├── config.py  # 获取配置
│   │   │   ├── logger.py  # 日志工具
│   │   ├── visualization/
│   │   │   ├── __init__.py
│   │   │   ├── base_plots.py  # 基础图表设置（中文字体、美化）
│   │   │   ├── dist_plots.py  # 分布图可视化统一入口
│   │   │   ├── geo_plots.py  # 地理可视化统一入口
│   │   │   ├── group_plots.py  # 分组可视化统一入口
│   │   │   ├── relation_plots.py  # 相关性分析可视化统一入口
│   │   │   ├── time_plots.py  # 时间序列可视化统一入口
│   │   │   ├── visualization_core.py  # 地理图可视化
│   │   │   ├── .pytest_cache/
│   │   │   │   ├── CACHEDIR.TAG
│   │   │   │   ├── README.md
│   │   │   │   ├── v/
│   │   │   │   │   ├── cache/
│   │   │   │   │   │   ├── nodeids
│   │   │   ├── impl/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── dist_plots_impl.py  # 分布图（房价直方图、箱线图）
│   │   │   │   ├── geo_plots_impl.py  # 地理可视化功能汇总
│   │   │   │   ├── group_plots_impl.py  # 分组可视化功能
│   │   │   │   ├── relation_plots_impl.py  # 关系图（散点图、热力图）
│   │   │   │   ├── time_plots_impl.py  # 时间趋势图

visualization/
├── base_plots.py          # setup_plot_style
├── dist_plots.py          # hist, kde, count, box, violin
├── relation_plots.py      # scatter, regplot, lmplot, jointplot, heatmap
├── group_plots.py         # barplot, countplot, stacked bar/area
├── time_plots.py          # line, area, stacked line
└── geo_plots.py           # 地图相关

相关性分析图表（双变量 / 多变量）

```

### 2.2 🔌 模块化设计

本项目采用**分层解耦的模块化架构**，将数据处理、分析逻辑与可视化实现分离，确保高内聚、低耦合，便于维护与扩展。

- **核心分层**：
    - **数据层（`src/data/`）**：负责数据加载、清洗与特征工程，提供干净、统一的 DataFrame 输出。
    - **分析层（`src/analysis/`）**：封装各类分析逻辑（描述性统计、相关性、分组、时间序列），返回结构化结果（如 Series、DataFrame）。
    - **可视化层（`src/visualization/`）**：通过统一入口（如 `dist_plots.py`）调用底层绘图函数（`impl/`），实现“配置 → 图表”映射。
    - **主控层（`main.py`）**：串联全流程，读取配置，依次执行分析与可视化。

- **设计优势**：
    - 各模块**无交叉依赖**，可独立测试；
    - 新增分析类型（如“房龄分段”）只需在对应层添加文件，**无需修改主流程**；
    - `impl/` 目录隔离具体绘图实现，便于未来替换可视化库（如 Plotly）。

> 该设计使项目从“脚本式分析”升级为“可复用分析框架”。

---

### 2.3 ⚙️ 配置驱动机制

项目通过 **YAML 配置文件**（`config/config.yaml`）控制分析与可视化行为，实现 **“改配置而非改代码”** 的灵活调度。

- **核心机制**：
    - 每类可视化（如 `dist_plots`）对应一个配置区块；
    - 每个图表由 `name: {type, params}` 定义，例如：
      ```yaml
      dist_plots:
        price_hist:
          type: "hist"
          x: "price"
          bins: 50
        price_by_bedrooms_box:
          type: "box"
          y: "price"
          x: "bedrooms"
      ```
    - 支持动态字段名（如 `x: "sqft_living"`）、聚合方式（如 `agg_func: "median"`）、分组参数等。

- **运行时行为**：
    - 主程序读取配置后，自动校验字段是否存在；
    - 跳过缺失字段的图表，记录警告日志；
    - 所有输出路径按模块自动组织（如 `reports/figure/dist/`）。

- **优势**：
    - 非开发人员可通过修改 YAML 定制分析内容；
    - 支持 A/B 测试不同可视化方案（如 KDE vs 直方图）；
    - 保证分析流程的**可复现性与可审计性**。

> 配置驱动是项目实现“高可配置、低代码干预”的核心机制。

## 3. 可视化能力

| 图表类别      | 具体图表                                                       | 使用工具                       |
|-----------|------------------------------------------------------------|----------------------------|
| **分布图**   | 直方图 (`hist`)、KDE、箱线图 (`box`)、小提琴图 (`violin`)、计数图 (`count`) | `seaborn` + `matplotlib`   |
| **关系图**   | 散点图 (`scatter`)、带拟合线散点图 (`regplot`)、相关系数热力图、Top 相关对条形图     | `seaborn` + `matplotlib`   |
| **分组图**   | 分组箱线图、分组小提琴图、聚合条形图（均值/中位数/频次）                              | `seaborn` + `matplotlib`   |
| **时间趋势图** | 单/多组时间趋势线、面积图、时间条形图                                        | `matplotlib`（自定义绘制）        |
| **地理图**   | 地理散点图、点密度热力图                                               | `matplotlib`               |
|           | 邮编分区着色图（Choropleth）                                        | `geopandas` + `matplotlib` |
|           | 交互式地图（HTML）                                                | `folium`                   |

### 3.1 📊 分布图（`dist_plots`）

用于分析**单变量分布特征**。

| 图表类型     | 描述     | 适用变量                          | 示例        |
|----------|--------|-------------------------------|-----------|
| `hist`   | 直方图    | 连续型（如 `price`, `sqft_living`） | 房价分布      |
| `kde`    | 核密度估计图 | 连续型                           | 平滑版直方图    |
| `count`  | 频次柱状图  | 分类型（如 `bedrooms`, `zipcode`）  | 各房型数量     |
| `box`    | 箱线图    | 连续 + 分类（可选）                   | 房价分位数与异常值 |
| `violin` | 小提琴图   | 连续 + 分类（可选）                   | 更精细的分布密度  |

> ✅ 支持 `hue` 分组，所有图输出为高分辨率 PNG。

---

### 3.2 🌍 地理图（`geo_plots`）

用于**空间分布分析**。

| 图表类型                 | 描述          | 依赖                        | 示例                 |
|----------------------|-------------|---------------------------|--------------------|
| `scatter_geo`        | 地理散点图       | `lat`, `lon`, `value_col` | 房价地理分布             |
| `heatmap_geo`        | 点密度热力图      | `lat`, `lon`              | 房源聚集区域             |
| `choropleth_zipcode` | 邮编分区着色图     | Shapefile（地理边界）           | 按邮编聚合房价            |
| `folium_interactive` | 交互式地图（HTML） | 无（仅需经纬度）                  | 可点击查看详情，按房价着色 + 图例 |

> ✅ 交互地图使用国内 CDN，避免加载失败；支持自定义弹窗字段。

---

### 3.3 📈 分组图（`group_plots`）

用于**分类变量 vs 数值变量**的对比分析。

| 图表类型              | 描述      | 示例             |
|-------------------|---------|----------------|
| `grouped_boxplot` | 分组箱线图   | 不同房型的房价分布      |
| `grouped_violin`  | 分组小提琴图  | 翻新/未翻新房屋的价格密度  |
| `grouped_bar`     | 分组聚合条形图 | 各区域房价均值/中位数/数量 |

> ✅ 支持 `mean` / `median` / `count` 聚合。

---

### 3.4 🔗 关系图（`relation_plots`）

用于探索**变量间相关性与依赖关系**。

| 图表类型                    | 描述         | 适用场景                     |
|-------------------------|------------|--------------------------|
| `scatter`               | 散点图        | `price` vs `sqft_living` |
| `regplot`               | 带拟合线散点图    | 线性趋势可视化                  |
| `scatter_with_hue_zero` | 针对零值字段的散点图 | 有/无地下室对房价影响              |
| `hexbin`                | 蜂窝图        | 高密度数据点替代方案               |
| `kde_2d`                | 二维密度图      | 平滑关系分布                   |
| `correlation_heatmap`   | 相关系数热力图    | 全局特征相关性                  |
| `top_correlations_bar`  | Top 相关对条形图 | 报告摘要                     |

---

### 3.5 ⏳ 时间趋势图（`time_plots`）

用于分析**时间维度变化**。

| 图表类型                      | 描述     | 示例              |
|---------------------------|--------|-----------------|
| `time_trend_line`         | 单条趋势线  | 房价中位数年变化        |
| `time_trend_line_grouped` | 分组趋势对比 | 翻新 vs 未翻新房屋价格趋势 |

> ✅ 支持多组对比，自动添加图例与标记点。

---

## 4. 使用指南

### 4.1 ▶️ 快速启动

#### 4.1.1. 克隆项目：
  ```
   git clone https://github.com/your-username/Chinese-Housing-Market-EDA.git
   cd Chinese-Housing-Market-EDA
  ```
#### 4.1.2.安装依赖：
  ```
  pip install -r requirements.txt
  ```
#### 4.1.3.准备数据：
- 将房屋销售数据 kc_house_data.csv 放入目录：/data/raw/
- 确保地理边界文件（如 zipcode_shore_area.geojson）位于：/data/raw/zipcodes_geojson/
- ```
    (如果地理边界文件没有可以在启动文件注掉)
    run_visualization(df)
  ```
#### 4.1.4.运行主程序：
  ```
  python main.py
  ```

### 4.2 🧪 配置自定义分析
项目通过 config/config.yaml 控制分析内容，支持灵活定制。

示例：仅生成房价分布图和地理散点图
```
dist_plots:
  price_hist:
    type: "hist"
    x: "price"
  price_kde:
    type: "kde"
    x: "price"

geo_plots:
  price_geo:
    type: "scatter_geo"
    lat: "lat"
    lon: "long"
    value_col: "price"
```
### 4.3 💾 输出结果说明
所有结果自动保存至 reports/ 目录：
```
reports/
├── descriptive_stats.csv        # 全局描述性统计
├── group_by_renovation.csv      # 按翻新状态分组统计
├── group_by_zipcode.csv         # 按邮编分组统计
└── figure/
    ├── dist/                    # 分布图（如 price_hist.png）
    ├── corr/                    # 相关性图（如 price_vs_sqft_scatter.png）
    ├── group/                   # 分组图（如 price_by_renovation_box.png）
    └── geo/                     # 地理图（如 price_geo.png, interactive_map.html）
```
- 所有静态图为 300 DPI 高分辨率 PNG，适合放入报告；
- 交互地图 interactive_map.html 可直接双击在浏览器中打开；
- 详细日志记录在 logs/project.log，便于排查失败任务

## 5. 扩展与迁移

### 5.1 🌏 迁移至国内城市数据

本项目架构支持无缝迁移到中国城市房价数据（如北京、上海、深圳等）。

只需完成以下步骤：
- 将本地房价数据文件（如 `beijing_housing.csv`）放入 `/data/raw/` 目录；
- 根据字段含义，将关键列重命名为项目兼容的名称（如将总价列重命名为 `price`，户型拆解出 `bedrooms`）；
- 在配置文件 `config/config.yaml` 中调整字段名，确保与新数据一致；
- （可选）如需地理可视化，提供目标城市的行政区或板块边界 GeoJSON 文件，并放入 `/data/raw/zipcodes_geojson/`。

> 注意：国内数据通常不包含经纬度，若无地理位置信息，可跳过地理分析模块，不影响其他功能。

### 5.2 ➕ 新增分析模块

项目采用模块化设计，支持轻松扩展新分析类型。

例如，若需增加“学区对房价影响”的分析：
- 在 `src/analysis/` 目录下添加新的分析逻辑文件；
- 在 `src/visualization/impl/` 中实现对应的绘图函数；
- 在统一入口文件（如 `relation_plots.py`）中注册新图表类型；
- 在 `config.yaml` 中添加相应配置项。

整个过程无需修改主流程，系统会自动识别并执行新分析任务。

> 该设计确保项目在长期迭代中保持清晰、可维护、可复用。


## 6. 附录

### 6.1 📄 字段说明

项目所用数据字段的详细解释请参见本地文件：  
`/data/raw/README.md`

该文件包含以下核心字段的业务含义：
- `price`：房屋销售价格（单位：美元）
- `bedrooms`：卧室数量
- `bathrooms`：浴室数量（含小数，如 1.5 表示带洗手池的半卫）
- `sqft_living`：居住面积（平方英尺）
- `sqft_lot`：地块总面积（平方英尺）
- `floors`：楼层数（含小数，如 1.5 表示复式）
- `grade`：建筑等级（1–13，衡量建造质量与设计）
- `yr_built`：建造年份
- `yr_renovated`：翻新年份（0 表示从未翻新）
- `zipcode`：邮政编码（用于地理分组）
- `lat` / `long`：纬度与经度（用于地理可视化）

建议在开展分析前查阅此文档，以准确理解各变量含义。

### 6.2 📚 参考资料

- 项目主数据：King County 房屋销售记录（2014–2015 年）
- 地理边界数据：King County 官方开放地理数据集
- 可视化技术参考：Matplotlib、Seaborn、Folium 官方文档
- 分析方法依据：探索性数据分析（EDA）最佳实践

## 7.最后展示部分
![img.png](show/img.png)
![img_1.png](show/img_1.png)
![img_2.png](show/img_2.png)
![img_3.png](show/img_3.png)
![img.png](src/img.png)