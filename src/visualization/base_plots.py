# 基础图表设置（中文字体、美化）
# src/visualization/base_plots.py

import platform
import matplotlib.pyplot as plt
import seaborn as sns


def setup_plot_style():
    # setp1.必须先设置，seaborn会覆盖plt的字体
    sns.set_style("whitegrid")

    # plt.figure(figsize=(8, 5))
    plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans', 'Bitstream Vera Sans', 'Microsoft YaHei']
    plt.rcParams['axes.unicode_minus'] = False
    plt.rcParams['figure.dpi'] = 150
    plt.rcParams['savefig.dpi'] = 300
    print("中文字体已强制为微软雅黑")
