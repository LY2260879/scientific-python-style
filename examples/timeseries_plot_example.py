# -*- coding: utf-8 -*-
"""
示例 D：科研时序图（显式参数直写 + 适度留白 + 图例图内优先 + 出版级导出模板）
演示内容：实际观测浓度、反事实平均浓度、P05-P95 与 P25-P75 百分位阴影、
Minimal Necessary Parameter Extraction（单次参数直接写入对应函数，就地可调）、
非负浓度图 0 刻度远离底边框且不显示负浓度刻度、图例置于图内空白区、
150 dpi 屏幕预览与 600 dpi PNG / 矢量 PDF/SVG 导出模板。

运行前提说明：
1. 若在项目所有者的 Spyder 环境中运行，且已存在 `my_font1`~`my_font4` 与
   `PM25_CF_summary`，可直接复用已有变量，无需执行下方的回退定义。
2. 为保证本脚本在任意机器上可独立运行，下方在检测到变量未定义时，
   自动构造合成示意数据与安全回退字体（不假设本机存在特定字体文件）。
3. 遵循“绘图代码与验证代码分离”原则：日常科研绘图代码保持简洁直接，
   不包含冗长的自动边界框验证逻辑；质量验收请使用外部测试脚本执行。
"""

import matplotlib
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
import numpy as np
import pandas as pd

# ---------------> 普通字体与数学字体协同初始化（先配全局兜底字体与 mathtext rcParams，再建/同步 FontProperties） ---------------------------
use_existing_fonts = 'my_font1' in globals()
target_math_font = my_font1.get_name() if use_existing_fonts else FontProperties(family=['Times New Roman', 'DejaVu Sans']).get_name()
plt.rcParams['font.family'] = target_math_font  # 兜底科学计数法倍标、colorbar 等未显式传 fontproperties 的英文/数字
current_math_cfg = (plt.rcParams.get('mathtext.fontset'), plt.rcParams.get('mathtext.rm'), plt.rcParams.get('mathtext.it'), plt.rcParams.get('mathtext.bf'))
if current_math_cfg != ('custom', target_math_font, f'{target_math_font}:italic', f'{target_math_font}:bold'):
    plt.rcParams['mathtext.fontset'] = 'custom'
    plt.rcParams['mathtext.rm'] = target_math_font
    plt.rcParams['mathtext.it'] = f'{target_math_font}:italic'
    plt.rcParams['mathtext.bf'] = f'{target_math_font}:bold'
plt.rcParams['axes.unicode_minus'] = True   # 严格保留数学负号 U+2212
plt.rcParams['pdf.fonttype'] = 42           # PDF 保留 TrueType 可编辑字体
plt.rcParams['ps.fonttype'] = 42
plt.rcParams['svg.fonttype'] = 'none'       # SVG 保留可编辑文本节点

if not use_existing_fonts:
    my_font1 = FontProperties(family=['Times New Roman', 'DejaVu Sans'], size=20, math_fontfamily='custom')
    my_font2 = FontProperties(family=['Times New Roman', 'DejaVu Sans'], size=22, math_fontfamily='custom')
    my_font3 = FontProperties(family=['Times New Roman', 'DejaVu Sans'], size=18, math_fontfamily='custom')
    my_font4 = FontProperties(family=['Times New Roman', 'DejaVu Sans'], size=18, math_fontfamily='custom')
else:
    for _font in [my_font1, my_font2, my_font3, my_font4]:
        if _font.get_math_fontfamily() != 'custom':
            _font.set_math_fontfamily('custom')

# ---------------> 合成示意数据准备（仅在 PM25_CF_summary 未定义时生成） ---------------------------
if 'PM25_CF_summary' not in globals():
    rng = np.random.default_rng(42)
    dates = pd.date_range(start='2023-01-15', end='2023-02-05', freq='D')
    base_mean = 48.0 + 12.0 * np.sin(np.linspace(0, 2.4 * np.pi, len(dates))) + rng.normal(0, 2.5, len(dates))
    PM25_CF_summary = pd.DataFrame({
        'PM2.5_Obs': (base_mean + rng.normal(4.0, 9.0, len(dates))).clip(8.0, None),
        'Mean': base_mean,
        'P05': (base_mean - 18.0).clip(5.0, None),
        'P25': (base_mean - 8.5).clip(5.0, None),
        'P75': base_mean + 9.0,
        'P95': base_mean + 20.0
    }, index=dates)
    is_synthetic_demo = True
else:
    is_synthetic_demo = False

# ---------------> 反事实浓度时序图绘制（单次参数就地直写，紧凑直观） ---------------------------
x = PM25_CF_summary.index
y_mean = PM25_CF_summary['Mean'].values
y_obs = PM25_CF_summary['PM2.5_Obs'].values
y_p05 = PM25_CF_summary['P05'].values
y_p25 = PM25_CF_summary['P25'].values
y_p75 = PM25_CF_summary['P75'].values
y_p95 = PM25_CF_summary['P95'].values

fig, ax = plt.subplots(figsize=(16, 8.5), dpi=150)

# 数据曲线与百分位阴影（明确标注为百分位区间，连接符统一半角 '-'）
ax.fill_between(x, y_p05, y_p95, color='#4477AA', alpha=0.15, linewidth=0, label='P05-P95 (percentile)', zorder=2)
ax.fill_between(x, y_p25, y_p75, color='#4477AA', alpha=0.30, linewidth=0, label='P25-P75 (percentile)', zorder=3)
ax.plot(x, y_mean, color='#4477AA', linestyle='-', linewidth=3.0, alpha=0.95, label='Counterfactual mean', zorder=4)
ax.plot(x, y_obs, color='#CC6677', linestyle='-', linewidth=3.0, alpha=0.95, label='Observed', zorder=5)

# ---------------> 坐标轴、留白、边框与图例设置（X/Y 独立显式控制） ---------------------------
ax.set_xlabel('Date', fontproperties=my_font1, fontsize=28, labelpad=14)
ax.set_ylabel('PM$_{2.5}$ (μg/m³)', fontproperties=my_font1, fontsize=32, labelpad=15)
ax.tick_params(axis='x', direction='out', length=13, width=2.0, pad=10, colors='black')
ax.tick_params(axis='y', direction='out', length=13, width=2.0, pad=10, colors='black')

for label in ax.get_xticklabels():
    label.set_fontproperties(my_font1); label.set_fontsize(22); label.set_rotation(20); label.set_horizontalalignment('center')
for label in ax.get_yticklabels():
    label.set_fontproperties(my_font1); label.set_fontsize(25); label.set_rotation(0)

# X 轴基于真实时间跨度适度留白；Y 轴使 0 刻度远离底边框，且不显示负浓度刻度
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b-%d'))
ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))
x_span = x.max() - x.min()
ax.set_xlim(x.min() - x_span * 0.03, x.max() + x_span * 0.03)

y_upper = max(100.0, float(np.ceil(np.nanmax([y_obs, y_p95]) / 20.0) * 20.0))
ax.set_yticks(np.arange(0, y_upper + 1, 20))
ax.set_ylim(-6, y_upper + 14)

for spine in ['top', 'bottom', 'left', 'right']:
    ax.spines[spine].set_linewidth(2.2); ax.spines[spine].set_color('black'); ax.spines[spine].set_visible(True)
ax.grid(True, color='gray', linestyle=':', linewidth=1, alpha=0.4, zorder=1)

# 图例优先置于图内空白区（复制字体副本独立调整图例字号，不单一依赖 loc='best'）
legend_font = my_font4.copy(); legend_font.set_size(20)
ax.legend(loc='upper right', bbox_to_anchor=(0.99, 0.98), ncol=2, prop=legend_font, frameon=False, handlelength=2.2, columnspacing=1.2, labelspacing=0.6, handletextpad=0.6, borderaxespad=0.4)
if is_synthetic_demo:
    ax.set_title('Counterfactual Time-Series Demo (Synthetic Data)', fontproperties=my_font2, fontsize=25, pad=14)
fig.subplots_adjust(left=0.10, right=0.97, top=0.91, bottom=0.18)

# 可选出版级导出模板（默认不自动写入磁盘，按需取消注释；PNG 600 dpi + 矢量 PDF/SVG）
# fig.savefig(r'.\PM25_counterfactual_demo.png', format='png', dpi=600, facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
# fig.savefig(r'.\PM25_counterfactual_demo.pdf', format='pdf', facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
# fig.savefig(r'.\PM25_counterfactual_demo.svg', format='svg', facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)

print('绘图完成 | 数据天数:', len(x), '| 观测范围:', f'{np.nanmin(y_obs):.2f}-{np.nanmax(y_obs):.2f}', '| Y轴上限:', y_upper, '| 普通/数学字体:', f"{my_font1.get_name()}/{plt.rcParams['mathtext.rm']}", '| 后端:', matplotlib.get_backend())

if matplotlib.get_backend().lower() != 'agg':
    plt.show()
else:
    plt.close(fig)
