# -*- coding: utf-8 -*-
"""
示例 E：双子图语义配色与动态公式锚定（v0.2.2 特性示范，100% 合成数据）
演示内容：
1. Semantic Color Mapping：子图标题区分时间维度（Annual vs Cold season），
   颜色专注区分统计状态（Q50 蓝色 #24649E + 圆形，Q95 红色 #B31C36 + 方形），
   遵循“同一视觉通道优先编码一个主要语义维度”，并辅以标记形状兼顾黑白印刷；
2. 标题显式 pad=10，避免 Times New Roman 中括号下沿紧贴上边框；
3. 趋势斜率公式使用 ax.annotate 锚定各自拟合线数据坐标 + 物理显示单位偏移（offset points）；
4. 坐标轴端点非刻度留白、子图横向间距 wspace 与含上划线公式的图例行距 labelspacing；
5. 出版级导出模板（默认注释，避免擅自写入磁盘）。
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------> 字体与符号初始化（先配全局字体与数学字体，确保负号与上划线渲染稳定） ---------------------------
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['mathtext.fontset'] = 'stix'  # 兼顾 Times 风格与 \overline 上划线对齐
plt.rcParams['axes.unicode_minus'] = True  # 严格保留数学负号 U+2212
plt.rcParams['pdf.fonttype'] = 42          # PDF 保留 TrueType 可编辑字体
plt.rcParams['ps.fonttype'] = 42
plt.rcParams['svg.fonttype'] = 'none'      # SVG 保留可编辑文本节点

# ---------------> 构造合成示意数据（与任何真实科研数据无关） ---------------------------
rng = np.random.default_rng(2026)
rows = []
for period, years, base_q50, base_q95, slope_q50, slope_q95 in [
    ('Annual', np.arange(2015, 2026), 4.05, 5.25, -0.074, -0.062),
    ('Cold season', np.arange(2015, 2025), 4.35, 5.55, -0.068, -0.070),
]:
    t = years - 2015
    q50 = base_q50 + slope_q50 * t + rng.normal(0, 0.045, len(years))
    q95 = base_q95 + slope_q95 * t + rng.normal(0, 0.050, len(years))
    for yr, v50, v95 in zip(years, q50, q95):
        rows.append({'Period': period, 'year': yr, 'lnQ50': v50, 'lnQ95': v95})
decomp_demo = pd.DataFrame(rows)

# ---------------> 双子图绘制（同一语义对象跨子图配色与标记全局统一） ---------------------------
fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.9), dpi=150, sharey=True)
x_anchor = 2019.8  # 锚定拟合线中段，避开右上角图例
series_specs = [
    ('lnQ50', '#24649E', 'o', r'$\overline{\ln Q_{50}}$'),
    ('lnQ95', '#B31C36', 's', r'$\overline{\ln Q_{95}}$'),
]

for ax, period, title in zip(axes, ['Annual', 'Cold season'], ['(a) Annual (Synthetic)', '(b) Cold season (Synthetic)']):
    data = decomp_demo[decomp_demo['Period'] == period].sort_values('year')
    x = data['year'].to_numpy()

    for col, color, marker, label in series_specs:
        y = data[col].to_numpy()
        slope, intercept = np.polyfit(x, y, 1)
        y_fit = slope * x + intercept

        ax.plot(x, y, color=color, marker=marker, markersize=5.2, linewidth=1.6, label=label, zorder=3)
        ax.plot(x, y_fit, color=color, linestyle='--', linewidth=1.4, alpha=0.85, zorder=2)

        # 动态锚定拟合线数据坐标，并以物理显示单位(points)做稳定垂直偏移
        y_fit_anchor = slope * x_anchor + intercept
        ax.annotate(rf'$\beta = {slope:.4f}\ \mathrm{{yr}}^{{-1}}$', xy=(x_anchor, y_fit_anchor), xycoords='data', xytext=(0, 12), textcoords='offset points', ha='center', va='bottom', color=color, fontsize=14)

    ax.set_title(title, loc='left', fontsize=17, pad=10)
    ax.set_xlabel('Year', fontsize=16, labelpad=8)
    ax.set_xticks(np.arange(2015, 2026, 2))
    ax.set_xlim(2014.4, 2025.6)
    ax.set_yticks(np.arange(3.0, 6.1, 0.5))
    ax.set_ylim(2.85, 6.15)  # 首尾主刻度 3.0 与 6.0 离开上下边框端点
    ax.tick_params(axis='both', direction='in', length=5, width=1.2, labelsize=14, pad=7)
    for spine in ['top', 'bottom', 'left', 'right']:
        ax.spines[spine].set_linewidth(1.2); ax.spines[spine].set_color('black')
    ax.legend(loc='upper right', frameon=False, fontsize=14, labelspacing=0.9, handlelength=2.2, borderaxespad=0.6)

axes[0].set_ylabel('Mean log-transformed concentration', fontsize=16, labelpad=8)
fig.subplots_adjust(left=0.08, right=0.98, top=0.88, bottom=0.16, wspace=0.22)

# 可选出版级导出模板（默认不自动写入磁盘，按需取消注释）
# fig.savefig(r'.\semantic_multipanel_demo.png', format='png', dpi=600, facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
# fig.savefig(r'.\semantic_multipanel_demo.pdf', format='pdf', facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
# fig.savefig(r'.\semantic_multipanel_demo.svg', format='svg', facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
