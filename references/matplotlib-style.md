# Matplotlib 科研绘图规范

> **科研绘图长期设计理念**：**科学含义优先，视觉语义其次，版面美学再次，最终通过实际渲染进行质量验证。**

本参考文档适用于科研级 Matplotlib 绘图代码编写与微调，重点落实本 Skill 的核心能力——**显式且完整的绘图参数控制原则（Explicit and Comprehensive Plot Parameter Control）**，并涵盖语义驱动配色、标题与动态标注锚定及渲染后视觉质量检查。

## 1. 核心原则：显式且完整的绘图参数控制

**核心目标：代码排版紧凑，但绘图参数完整。** 科研绘图代码不仅应可直接粘贴到 Spyder 中运行，更应方便项目所有者随时手动微调图形中的每一项视觉细节。

### 1.1 适用参数完整性清单（按图形类型按需提供）

对于适用的 Matplotlib 科研图形，应显式提供以下控制参数（**不要求为无关图型机械堆砌参数**）：

1. **画布尺寸与 DPI**：`figsize`、`dpi`。
2. **英文、中文及数学字体**：优先复用已有 `my_font1`~`my_font4` 及 `mathtext` 设置。
3. **X、Y 轴标题**：字体（`fontproperties`）、字号（`fontsize`）及标题与刻度间距（`labelpad`）。
4. **X、Y 轴刻度标签**：字体（`set_fontproperties`）、字号（`set_fontsize`）、旋转角度（`set_rotation`）及刻度线到标签间距（`tick_params(..., pad=...)`）。
5. **X、Y 轴范围**：`set_xlim`、`set_ylim`（必须完整覆盖有效数据与异常预测，严禁截断）。
6. **X、Y 轴刻度位置、间隔及格式**：如 `mdates.DateFormatter`、`mdates.DayLocator`、`set_yticks(np.arange(...))`。
7. **刻度线样式**：方向（`direction`）、长度（`length`）、宽度（`width`）、颜色（`colors`）及 `pad`。
8. **四周边框**：宽度（`set_linewidth`）、颜色（`set_color`）及可见性（`set_visible`）。
9. **数据线样式**：颜色（`color`）、线宽（`linewidth`）、线型（`linestyle`）、透明度（`alpha`）及图层顺序（`zorder`）。
10. **填充区域样式**：颜色（`color`）、透明度（`alpha`）、边界线宽（`linewidth`）及 `zorder`。
11. **网格线样式**：颜色（`color`）、线型（`linestyle`）、线宽（`linewidth`）、透明度（`alpha`）及 `zorder`。
12. **图例样式与避让参数**：字体（`prop`）、字号、位置（`loc`）、锚点（`bbox_to_anchor`）、列数（`ncol`）、线段长度（`handlelength`）、图标与文字间距（`handletextpad`）、行/列间距（`labelspacing`、`columnspacing`）、轴边间距（`borderaxespad`）及边框（`frameon`）。**重要坑点（Matplotlib）**：给 `ax.legend()` 传入 `prop=...` 后，同时传入的 `fontsize=...` 会被静默忽略；需要独立调整图例字号时，必须先复制已有字体对象再改字号（如 `legend_font = my_font4.copy(); legend_font.set_size(22)`），再传入 `prop=legend_font`（既保留原字体文件路径，又不污染原字体变量）。
13. **子图标题、子图编号与多子图对齐**（多子图适用）：显式独立设置 `ax.set_title(..., loc='left', fontsize=..., pad=...)` 避免标题底部紧贴上边框；统一子图编号字体、字号、字重与相对坐标位置（如 `ax.text(0.02, 0.96, '(a)', transform=ax.transAxes, ...)`），并与图例避让及使用 `fig.align_ylabels()` / `fig.align_xlabels()` 保持视觉对齐。
14. **曲线标注与趋势公式锚定**：与特定曲线绑定的趋势公式或斜率标注，优先基于对应曲线/拟合线的数据坐标并配合物理显示单位偏移（`offset points`），确保跨子图视觉距离一致。
15. **坐标轴留白、画布边距及多子图间距**：显式定义 X 轴左右留白、Y 轴上下留白、用户显式范围优先项（`user_xlim`、`user_ylim`），以及 `fig.subplots_adjust(left=..., right=..., top=..., bottom=..., wspace=..., hspace=...)`（使用 `constrained_layout` 时不强制再设 `wspace`/`hspace`）。
16. **高清晰度与出版级导出设置**（按需提供或注释模板，不擅自覆盖磁盘文件）：格式（默认支持 `PNG 600 dpi` 与矢量 `PDF`，按需 `SVG`/`TIFF`）、分辨率（`dpi`）、矢量字体嵌入（`pdf.fonttype=42`、`svg.fonttype='none'`）、背景色/透明度（`facecolor`、`transparent`）及导出留白（`bbox_inches='tight'`、`pad_inches=...`）。

### 1.2 独立控制原则（强制要求）

必须允许用户**分别独立控制**以下 X 轴与 Y 轴属性，**严禁仅依赖全局 `rcParams` 统一控制所有文字大小**：
- X 轴与 Y 轴刻度标签字号（例如 X 轴 `30`、Y 轴 `35`）。
- X 轴与 Y 轴标题字号（例如 X 轴 `35`、Y 轴 `40`）。
- X 轴与 Y 轴刻度标签间距（`ax.tick_params(axis='x', ..., pad=...)` 与 `axis='y'` 分开设置）。
- X 轴与 Y 轴标题间距（`ax.set_xlabel(..., labelpad=...)` 与 `ax.set_ylabel(..., labelpad=...)` 分开设置）。
- X 轴与 Y 轴范围及刻度间隔。

> **关键区分**：`tick_params(..., pad=...)` 控制的是**刻度线与刻度标签之间的距离**；`set_xlabel/set_ylabel(..., labelpad=...)` 控制的是**坐标轴标题与刻度标签之间的距离**。二者不得混用。

### 1.3 紧凑排版与生态边界

- **参数完整但单行紧凑**：函数参数尽量放在同一行，避免为保证参数完整而导致代码纵向过度膨胀。
- **不擅自更换绘图生态**：不得擅自引入 Seaborn、全局样式主题（如 `plt.style.use('seaborn')`）或复杂的面向对象绘图封装类。

### 1.4 最小必要参数抽离原则（Minimal Necessary Parameter Extraction）

**核心理念：参数显式化 ≠ 参数变量化。** 科研绘图代码以“科研人员能够快速阅读、定位和修改参数”为首要目标，避免为了体现规范而增加冗余变量与阅读跳转成本。

**不推荐（单次使用参数被过度变量化，用户需在顶部参数区与绘图区反复来回查找）**：

```python
ylabel_size = 15
ylabel_pad = 10
obs_color = '#2166AC'
obs_linewidth = 1.5
ax.set_ylabel('PM$_{2.5}$ (μg/m³)', fontsize=ylabel_size, labelpad=ylabel_pad)
ax.plot(x, y, color=obs_color, linewidth=obs_linewidth)
```

**推荐（单次使用参数直接显式写入对应函数，单行紧凑、就地可改）**：

```python
ax.set_ylabel('PM$_{2.5}$ (μg/m³)', fontproperties=my_font1, fontsize=15, labelpad=10)
ax.plot(x, y, color='#2166AC', linewidth=1.5)
```

具体执行准则：
1. **单次使用就地直写**：只在一处使用的字号、颜色、线宽、`pad`、`labelpad`、`loc`、`bbox_to_anchor`、边距数值等，优先直接写入对应 Matplotlib 函数调用中。
2. **仅抽离必要参数**：只有**多处重复使用**（如多子图共享字号/配色/主刻度步长）、**具有明确科学含义**（如阈值线、统计量、用户锁定的 `user_xlim`/`user_ylim`）或**确实需要全局统一控制**的参数，才独立定义为变量。
3. **不强制集中配置区、不封装黑盒**：不要求把全部绘图参数堆砌到脚本顶部“配置区”，更严禁将布局参数封装为用户难以修改的黑盒函数或类。
4. **保持 10 类布局与输出参数显式独立可调**：无论直写函数还是按需抽离，以下 10 类参数均须清晰可见、独立可改：
   - X 轴左右留白；Y 轴上下留白；
   - 坐标轴范围及主刻度间隔（`set_xlim`/`set_ylim`、`set_xticks`/`set_yticks`、`Locator`）；
   - 图例位置、锚点与排版（`loc`、`bbox_to_anchor`、`ncol`、`handlelength`、`labelspacing`、`columnspacing`）；
   - 子图编号位置与字号（`ax.text(..., transform=ax.transAxes)`）；
   - X/Y 轴标题间距（`labelpad`）、X/Y 轴刻度标签间距（`tick_params(..., pad=...)`）与子图标题间距（`set_title(..., pad=...)`）；
   - 曲线标注/公式锚定坐标与物理偏移（`xy`、`xytext`、`textcoords='offset points'`）；
   - 子图间距（`wspace`、`hspace`）与画布四周边距（`subplots_adjust(left=..., right=..., top=..., bottom=...)`）；
   - 屏幕预览 DPI（`150` 左右）与导出格式/DPI/留白（`savefig(..., dpi=600, bbox_inches='tight', pad_inches=0.12)`）。

## 2. 科研绘图字体控制体系（统一字体控制 + 原生字符优先）

本 Skill 将科研文字排版构建为三者协同的完整字体控制体系：**普通字体（`FontProperties`：英文、中文、字号）+ 数学字体（`MathText`：公式、上下标）+ 原生字符（`Unicode`：`μ`、`³`、`°`、`±`）**，最终实现统一、协调、可独立调节的科研文字排版。

### 2.1 统一字体控制原则（Unified Typography Control）

在正式绘图前，协同配置普通字体与数学字体，保证普通文字与数学字符尽可能采用同一字体系列。优先复用用户已有字体变量 `my_font1`、`my_font2`、`my_font3`、`my_font4`，并采用**带四项一致性核查的数学字体初始化写法**（已有配置已匹配时直接复用，不匹配时才同步）：

> **重要坑点（Matplotlib 3.5+ `FontProperties` 静态快照机制）**：`FontProperties` 对象在**创建的瞬间**会把当时 `plt.rcParams['mathtext.fontset']`（默认 `'dejavusans'`）静态写死到内部 `_math_fontfamily` 属性中，此后修改 `rcParams` **不会**自动同步到已创建的字体对象，从而导致“第 1 次运行下标仍是无衬线 DejaVu Sans、再跑一次才正常”。因此必须做到**双重保险**：① **先配置 `plt.rcParams['mathtext.*']`，再创建 `FontProperties`**；② 创建时显式传 `math_fontfamily='custom'`，或对复用的已有字体对象同步检查并执行 `font.set_math_fontfamily('custom')`。

```python
# 1. 先检查并同步全局兜底字体与数学字体（必须在创建 FontProperties 之前完成；按需加 :italic / :bold 区分斜体与粗体）
target_math_font = my_font1.get_name() if 'my_font1' in globals() else 'Times New Roman'
plt.rcParams['font.family'] = target_math_font  # 兜底科学计数法倍标、colorbar 等未显式传 fontproperties 的英文/数字（中文仍显式传中文字体 FontProperties）
current_math_cfg = (plt.rcParams.get('mathtext.fontset'), plt.rcParams.get('mathtext.rm'), plt.rcParams.get('mathtext.it'), plt.rcParams.get('mathtext.bf'))
if current_math_cfg != ('custom', target_math_font, f'{target_math_font}:italic', f'{target_math_font}:bold'):
    plt.rcParams['mathtext.fontset'] = 'custom'
    plt.rcParams['mathtext.rm'] = target_math_font
    plt.rcParams['mathtext.it'] = f'{target_math_font}:italic'
    plt.rcParams['mathtext.bf'] = f'{target_math_font}:bold'

# 2. 新建字体对象时显式指定 math_fontfamily='custom'；若复用已有字体对象，确保其内部 math_fontfamily 同步为 'custom'
# my_font = FontProperties(family=target_math_font, math_fontfamily='custom')
# for f in [my_font1, my_font2, my_font3, my_font4]:
#     if f.get_math_fontfamily() != 'custom':
#         f.set_math_fontfamily('custom')
```

必须遵循以下 10 项细则：
1. **字体系列统一与全局兜底**：普通文字与数学字符应尽可能采用统一的字体系列；通过 `plt.rcParams['font.family'] = target_math_font` 为科学计数法倍标（如 `1e-3`）、colorbar 刻度等自动生成或漏传 `fontproperties` 的英文/数字提供全局兜底（在 Matplotlib 3.5.x 环境下，中文标签仍须显式传中文字体 `FontProperties` 以防缺字；且不依赖全局 `font.size` / `axes.linewidth` 替代逐项显式控制）。
2. **先改 `rcParams` 再建 `FontProperties` + 显式 `math_fontfamily='custom'`**：数学字体初始化必须在创建 `FontProperties` 与正式绘图前完成；新建字体对象显式传 `math_fontfamily='custom'`，复用已有字体对象时检查并同步 `set_math_fontfamily('custom')`，保证重启内核首次运行即一次生效。
3. **已有配置优先复用**：用户环境中已定义 `my_font1`~`my_font4` 及数学字体配置时，直接复用，不重复定义。
4. **不擅自替换默认数学字体**：不得擅自使用 Matplotlib 默认数学字体（如 DejaVu Sans / Computer Modern）替代用户指定字体。
5. **保留可修改性**：字体路径、字体大小及数学字体样式应显式保留，方便随时手动微调。
6. **简单单位原生字符优先**：对于简单物理单位，优先使用字体支持的原生 Unicode 字符（详见 2.2 与 2.3）。
7. **公式与上下标合理用 MathText**：需要数学上下标及复杂公式排版时，合理使用 MathText。
8. **区分字体系列与字体样式（关键注意）**：将 `mathtext.it` 与 `mathtext.bf` 仅设为 `target_math_font` 仅指定了同一字体系列名，**不得将其等同于已经正确设置了斜体和粗体**；若公式确需区分斜体/粗体（如 `PM$_{2.5,\mathit{Meteo}}$`），应显式指定样式修饰（`f'{name}:italic'`、`f'{name}:bold'`）。
9. **注意 `rcParams` 全局作用域与一致性核查**：`plt.rcParams` 会影响整个会话的后续图形；复用已有配置时，必须同时核查 `mathtext.fontset`、`mathtext.rm`、`mathtext.it`、`mathtext.bf` 是否均与目标字体一致，不得仅因 `mathtext.fontset == 'custom'` 就跳过检查。
10. **验证首次运行生效**：在全新内核/进程中首次执行绘图时，核查数学上下标（如 `2.5`）确为目标衬线字体而非默认 DejaVu Sans。

### 2.2 原生字体优先与最小必要数学渲染原则（Native Glyph First）

科研绘图需兼顾科学表达准确性与字形排版协调性。当所选字体支持对应 Unicode 字符时，**优先使用字体原生字符**，避免不必要的 MathText 渲染造成上标位置过高、字符基线不一致、字符间距不协调、数学字符与普通字符字体割裂或局部字号比例失衡。

#### 用户已明确确认的 PM₂.₅ 标注规范

**推荐写法**：

```python
ax.set_ylabel('PM$_{2.5}$ (μg/m³)', fontproperties=my_font1, fontsize=40, labelpad=15)
```

**不推荐写法**：

```python
ax.set_ylabel(r'PM$_{2.5}$ ($\mu$g/m$^3$)', fontproperties=my_font1, fontsize=40, labelpad=15)
```

- **原因**：在项目所有者当前字体及 MathText 配置下，MathText 渲染的数学上标 `3` 位置偏高，破坏整体视觉协调性；采用 `PM$_{2.5}$`（MathText 下标）配合原生 Unicode 单位 `μg/m³` 视觉最协调。
- **变更红线**：未经用户确认，不得擅自替换已经验收的字符排版方式。

### 2.3 通用字符排版推荐（偏好而非无条件强制）

在所选字体支持、科学含义准确的前提下，优先考虑以下写法：

| 字符类型 | 推荐写法 | 字符类型 | 推荐写法 |
| :--- | :--- | :--- | :--- |
| PM₂.₅ | `PM$_{2.5}$` | 体积单位 | `m³` |
| PM₁₀ | `PM$_{10}$` | 百分比 | `%` |
| 浓度单位 | `μg/m³` | 正负号 | `±` |
| 温度单位 | `°C` | 相关系数平方 | `R²` |
| 面积单位 | `km²` | 简单希腊字母 | `α`、`β`、`Δ` |

- 复杂数学公式、分式、多级上下标（如 $\frac{\partial C}{\partial t}$、$\text{NO}_x^{\text{obs}}$）仍应合理使用 MathText。
- 绝不为了减少 MathText 使用而改变或模糊科学含义。
- 同一论文中相同物理量和单位必须保持统一写法。

### 2.4 绘图文本中的连字符与区间连接符规范（ASCII Hyphen Rule）

在生成 Python 科研绘图代码时，图例、坐标轴标签、标题、注释文本及区间表达中的**普通连字符和范围连接符，统一使用英文半角 ASCII 连字符 `-`（U+002D）**。

- **禁止在上述用途下使用**：
  - En Dash：`–`（U+2013）
  - Em Dash：`—`（U+2014）
  - 全角连字符：`－`（U+FF0D）

**正确示例**：

```python
label='P05-P95'
label='P25-P75'
label='95% CI'
label='Pre-pollution'
label='2021-2025'
label='10-12 months'
ax.set_title('Emission-proxy-fixed counterfactual analysis')
```

**错误示例**：

```python
label='P05–P95'
label='P25–P75'
label='2021–2025'
label='Pre–pollution'
label='Emission–proxy–fixed counterfactual analysis'
```

- **适用边界（重要）**：该规范**仅针对普通连字符和区间连接符**，不得错误扩展至所有 Unicode 字符，更不得对整个 Python 文件执行无差别的 Unicode 替换：
  - 必须保留科学单位中的 `μ`、`°`、`³`、`²`、`±` 等原生字符；
  - 必须保留 Matplotlib 数学公式中的 LaTeX/MathText 表达（如 `PM$_{2.5}$`）；
  - 必须保留数学负号及坐标轴负刻度的正常渲染，显式保持 **`plt.rcParams['axes.unicode_minus'] = True`**，确保负刻度使用数学负号 `−`（U+2212）而非 ASCII `-`；
  - **零刻度规范**：坐标轴零刻度必须统一显示为整数 `'0'`，避免因浮点精度（如 `-0.0`）或不当格式化器产生 `−0`、`-0.0` 或不必要的 `0.0`（必要时可显式对刻度值做 `np.where(np.isclose(ticks, 0.0), 0.0, ticks)` 并配合整数/自定义格式）；
  - 必须保留用户明确指定的特殊字符及原始文本。

### 2.5 字体兼容性、严格继承与视觉验收要求

- **严格继承原则**：任何新增布局、留白、图例或导出规则都不得导致已有字体（英文/数字/刻度默认 Times New Roman）、数学字体、原生单位（`PM$_{2.5}$ (μg/m³)`）、数学负号（U+2212）与零刻度（`0`）规范被忽略或回退。
- 优先复用用户已有的字体变量（`my_font1`~`my_font4`）。
- 使用原生 Unicode 字符前，核查所选字体是否完整支持相应码位，防止出现字符缺失、方框（tofu）或异常回退。
- 视觉验收时重点检查普通文字与数学字符的字体一致性、上下标高度、基线对齐、零/负刻度渲染与字符间距；若测试环境缺少用户指定字体，必须明确记录限制，不得声称已完成视觉验收。

## 3. 字体管理与已有字体变量复用

- **优先沿用已有字体变量**：当用户环境中已定义 `my_font1`、`my_font2`、`my_font3`、`my_font4` 及 `mathtext` 参数时，直接复用，不要重复定义或覆盖。
- **字体风格倾向**：英文与数学公式倾向 Times New Roman；中文沿用现有楷体或混合字体配置。
- **跨机器稳健性**：不要假设其他机器存在与用户本机完全一致的字体文件路径。在独立示范脚本或新环境中，应明确注明字体前置依赖，并在必要时提供安全回退提示。

## 4. 用户现有视觉风格参考（可调整偏好，非强制固定值）

以下参数来自项目所有者当前常用科研时序图，**属于可调整的个人风格偏好，不得固化为所有图形的强制数值**，应根据图幅尺寸、子图数量、时间跨度与期刊要求合理调整：

| 视觉元素 | 现有风格参考 | 调整说明 |
| :--- | :--- | :--- |
| 坐标轴标题 | X 轴 `fontsize=35, labelpad=15`；Y 轴 `fontsize=40, labelpad=15` | 小图或多子图需按比例缩小字号与间距 |
| 刻度标签 | X 轴 `fontsize=30, rotation=15`（或 `30`）；Y 轴 `fontsize=35, rotation=0` | 视标签长度与密度调整字号与旋转角 |
| 刻度线 | `direction='out', length=14, width=2.0, pad=10, colors='black'` | 小图可相应缩短刻度长度与宽度 |
| 四周边框 | `linewidth=2.2, color='black', visible=True` | 论文双栏小图可适当减细（如 `1.2–1.8`） |
| 网格线 | `color='gray', linestyle=':', linewidth=1, alpha=0.4, zorder=1` | 置于底层，避免遮挡数据线 |
| 日期格式与间隔 | `'%Y-%m-%d'` 或 `'%b-%d'`；按跨度选 `DayLocator(interval=...)` | 跨年或长序列可改为 `'%Y-%m'`，结合画布宽度防重叠 |
| 坐标轴留白 | X 轴连续/时间序列 `2%-5%` 跨度；Y 轴 `5%-10%` 跨度；端点留白约主刻度间隔 `15%-30%` | 明确物理边界（`0`/`1`/`100%`）除外；用户显式范围最高优先级 |
| 子图标题 `pad` | `12-14 pt` → `6-8 pt`；`16-18 pt` → `8-12 pt`；`20-24 pt` → `10-14 pt` | 避免标题底部（如 Times New Roman 括号下沿）紧贴上边框 |
| 子图横向间距 `wspace` | `0.20-0.35` | 防止相邻子图刻度贴近；用 `constrained_layout` 时不强制再设 |
| 图例行距 `labelspacing` | 普通文本 `0.5-0.7`；含复杂数学公式（如 `\overline`）`0.8-1.2` | 避免上划线、上下标在行间拥挤碰撞 |
| 子图编号 | `(a)/(b)/(c)`，统一字号与 `fontweight='bold'`，相对位置 `(0.02, 0.96)` 或轴外左上 | 避免与图例同置左上角，与数据线保持合理间距 |
| 出版级导出 | 屏幕预览 `150 dpi`；导出 `PNG 600 dpi` + `PDF`/`SVG` 矢量（按需 `TIFF`），`bbox_inches='tight', pad_inches=0.12` | 矢量导出配置 `pdf.fonttype=42` 与 `svg.fonttype='none'`；不靠提 DPI 掩盖布局拥挤 |

## 5. 坐标轴两端适度留白与端点非刻度原则（Axis Padding & No Endpoint Ticks）

科研图件不仅要避免数据曲线、散点、柱形紧贴边框，更必须严格保证**X、Y 轴的端点不能直接是主刻度——靠近 X、Y 轴两端的首尾主刻度线必须与对应边框端点留出合适空隙**。

### 5.1 端点非刻度核心铁律（强制要求）与边界优先级

- **强制铁律（No Endpoint Ticks）**：对任意连续数值轴、时间轴及双向贡献图坐标轴，**可见主刻度不得直接落在 `xlim` / `ylim` 的左右/上下端点（四周边框角）上**。首尾可见主刻度距对应轴端点必须保留清晰呼吸空隙：
  - **连续数值轴 / 双向贡献轴（如 SHAP、距平、瀑布图）**：建议在首尾可见主刻度外侧各留约**主刻度步长的 `15%-30%`**（按需可放宽至 `40%`，或轴跨度的 `2%-6%`）。例如：
    - Y 轴主刻度步长为 `20`、顶部最大刻度为 `120` 时，`ylim` 上限应设为 `126-130`（**严禁设为 `120`**）；
    - X 轴主刻度步长为 `10`、左侧最小刻度为 `−20` 时，`xlim` 下限应设为 `-24`~`-25`（**严禁设为 `-20`**）；
    - 非负浓度/单向瀑布图 Y 轴步长为 `20`、`0` 为底端主刻度时，`ylim` 下限设为 `-5`~`-6`（主刻度从 `0` 起算，不显示负刻度），使 `0` 刻度也远离底边框。
  - **时间序列轴**：首尾主刻度与左右边框之间同样保留适度空隙（通常 `2%-5%` 时间跨度），避免首尾日期刻度线与左右边框重合。
  - **分类轴（柱状图 X 轴 / 水平条形图 Y 轴）**：首尾类别刻度中心距边框保留 `0.55-0.80` 个类别单位，使首尾柱外侧与边框留出均匀空白。
- **区分“物理边界/显式锁死范围”与“待优化旧脚本”**：
  - 对于**概率分布、百分比、归一化指标**等具有明确物理边界的数据，**`0`、`1` 或 `100%` 可以直接作为坐标轴端点，不应为了美观而破坏科学表达**；
  - 仅当属于上述明确物理边界，或用户**明确口头要求严格贴边锁死范围**（如“必须把 Y 轴严格锁在 `[0, 100]` 且允许端点就是刻度”）时，才允许对应端点落于刻度；
  - 当用户发来待精简/美化的已有脚本，而原脚本中的 `set_xlim` / `set_ylim` 恰好与非物理边界的 `MultipleLocator` / `set_ticks` 首尾主刻度重合（如 `ylim(-5, 120)` 配 `MultipleLocator(20)`、`xlim(-20, 75)` 配 `MultipleLocator(10)`）时，**必须将其识别为端点压线缺陷，主动外扩留出合适空隙并在回复中说明**，不得以“保留原范围”为由放任端点直接是刻度。
- **联动视觉收益**：顶部主刻度离开上边框角后，左上角外侧子图编号 `a)`（`va='top'`）与顶部刻度标签之间也会自然错开，显著降低碰撞风险。
- **留白参数显式可调**：所有 `xlim`/`ylim` 与刻度步长均须显式写出，方便随时微调，不得隐藏在黑盒逻辑中。

### 5.2 X 轴两端留白规范

1. **时间序列图、折线图、散点图**：默认在数据范围两端增加适度留白，以**数据跨度的 `2%-5%`** 作为初始参考（非强制固定比例，可按点密度、标记大小与标签长度微调）。
2. **避免首尾刻度压边框**：核查首尾主刻度是否恰好落于左右边框交点造成拥挤；留白后首尾数据点与边框应具备清晰呼吸感。
3. **时间序列保真原则**：时间序列图必须基于**真实时间跨度**（`x_span = x.max() - x.min()`）计算 `pd.Timedelta` 留白并仅作用于 `ax.set_xlim(...)`，**严禁修改原始时间数据、插补虚拟首尾点或改变污染过程的实际起止时间**。
4. **分类图与条形图**：垂直柱状图根据类别数量、柱宽 `bar_width`（或分组总宽）合理设置左右边界空间（通常首尾柱中心距边框 `0.55-0.80` 类别单位，保证柱外侧与边框留出均匀空白）；水平条形图（如 SHAP 条形图）同理对 Y 轴类别端留出 `0.55-0.75` 类别单位空间，对 X 轴数值端留出足以容纳柱顶/柱侧数值标注的留白。

### 5.3 Y 轴上下留白与科学边界规范

1. **连续数值曲线/散点/百分位图**：数据最大值、最小值及极值标记不宜过度贴近上下边框，且**最顶部与最底部可见主刻度严禁恰好落在上下边框交点上**；建议结合数据范围、主刻度步长与图件类型，在首尾可见主刻度外侧各留约 `15%-40%` 步长（或 `5%-10%` 跨度）的呼吸空隙。
2. **特别关注非负浓度折线图与瀑布图的 `0` 刻度位置**：对于 PM$_{2.5}$ 非负浓度折线图/百分位带图或带零参考线的瀑布图，适当向下扩展显示范围（例如 `ax.set_ylim(-5, 128)` 配 `MultipleLocator(20)` 或 `set_yticks(np.arange(0, y_upper + 1, 20))`），使底部 `0` 刻度与顶部最大主刻度**同时远离上下边框**，且非负浓度图不必显示负浓度刻度，零刻度清晰显示为 `0`。
3. **尊重科学含义与物理边界（兼顾端点非刻度）**：
   - **纯正柱状图**：若绘制零参考线且可略下延（如瀑布图、SHAP 图），推荐底部同样留出少量负向空隙使 `0` 刻度离底边框；若用户要求柱底严格锚定于底边框（`ylim(0, ...)`），则仅允许底端为 `0`，**顶部主刻度仍必须与上边框保留 `15%-40%` 步长空隙**（绝不可将上限正好设在最大主刻度上）。
   - **具有明确物理边界的图件（例外条款）**：如概率分布、百分比（如相对湿度 `0-100%`）、归一化指标（如占比 `0-1`）等，**`0`、`1` 或 `100%` 可以直接作为坐标轴端点，不应为了美观而破坏科学表达**；若无严格边界语义需求且需防止端刻度压边（尤其 `direction='in'` 刻度被边框吞没时），也可适度留微量外延空隙并保持主刻度位于物理区间内。
   - **固定范围指标图**：如相关系数 `r ∈ [-1, 1]` 等，同理主刻度限定在标准区间内，按需保留端点微留白。
   - **正负双向图（如 SHAP 正负贡献图、距平/差值图）**：必须显式绘制零参考线（`axvline(0)` / `axhline(0)`），**正负两端的主刻度均须与边框保持 `15%-40%` 步长空隙**（例如最小刻度 `−20`、步长 `10` 时，下限设为 `-24`~`-25` 而非 `-20`），并完整容纳数值标签、零刻度 `0` 及数学负号 `−`（U+2212）。
4. **多子图与跨案例可比性**：多子图共享坐标轴或跨城市/跨情景对比图，应统筹确定统一坐标范围与主刻度间隔，避免因各自自动缩放误导视觉对比。
5. **不截断极值**：与第 11 节科学严谨性一致，留白计算须覆盖全部有效观测、误差棒末端及 P05/P95 分位带极值。

### 5.4 显式留白与端点非刻度参考写法（简洁直观、就地可改）

```python
# 1. 时序图：X 轴基于真实时间跨度留白；Y 轴 0 刻度与顶部主刻度均远离边框，不显示负浓度刻度
x_span = x.max() - x.min()
ax.set_xlim(x.min() - x_span * 0.03, x.max() + x_span * 0.03)
y_upper = float(np.ceil(np.nanmax([y_obs, y_p95]) / 20.0) * 20.0)
ax.set_yticks(np.arange(0, y_upper + 1, 20))
ax.set_ylim(-6, y_upper + 10)   # 底部 0 与顶部 y_upper 均留空隙，不压边框

# 2. 瀑布图 / 正负双向 SHAP 条形图：首尾主刻度距边框各留约 20%-40% 步长空隙
ax1.yaxis.set_major_locator(ticker.MultipleLocator(20))
ax1.set_ylim(-5, 128)           # 刻度 0-120，底部 0 距下界 5，顶部 120 距上界 8（严禁写成 ylim(-5, 120)）

ax2.xaxis.set_major_locator(ticker.MultipleLocator(10))
ax2.set_xlim(-24, 75)           # 刻度 -20 到 70，左端 -20 距左界 4，右端 70 距右界 5（严禁写成 xlim(-20, 75)）
```

## 6. 图例避让、子图编号与文字空间布局

### 6.1 图例与其他绘图元素的统一避让规范

图例**严禁**与以下 6 类绘图元素发生非预期重叠：
1. 数据曲线、散点及柱形；
2. 误差棒、置信区间与百分位区间（如 `P05-P95`、`P25-P75`）；
3. 子图编号（如 `(a)`、`(b)`、`(c)`）；
4. 显著性标记（如 `*`/`**`）、统计结果框（如 `R²`/`RMSE`/`N`）及文字注释；
5. 坐标轴标题与刻度标签；
6. 相邻子图的绘图元素与边界。

**避让决策准则（图内优先原则）**：
- **图例应尽可能放在绘图区内部的空白区域**，**不应为了避免重叠而默认将所有图例移至图外**。
- **不得仅依赖 `loc='best'`** 作为图例避让的唯一解决方案。Matplotlib 的 `loc='best'` 仅基于粗略采样避开部分线条/散点，**无法感知子图编号、文字注释、误差棒、填充阴影或相邻子图**，且在曲线波动较大时常遮挡极值峰谷。
- **分层选位策略（严格按顺序）**：
  1. **首选图内空白区**：优先通过显式调整 `loc`、`bbox_to_anchor`、`ncol` 等参数，将图例稳妥置于绘图区内部空白区域（特别注意避开左上角的 `(a)`/`(b)` 子图编号与统计注释框）；必要时适度增加 Y 轴顶部留白在图内上方留出清爽空间。
  2. **次选图外/共享图例（仅在图内确无合适空间时启用）**：当数据曲线/阴影铺满绘图区、或图例条目过多过长（如多子图共享长条目）导致图内无论如何排布都会遮挡数据时，才移至子图上方外部（`loc='lower center', bbox_to_anchor=(0.5, 1.02)`）、右侧外部或采用多子图共享图例（`fig.legend(...)` 配合 `subplots_adjust(top=...)`）。
- **图例参数显式直写、就地可调**：在 `ax.legend(...)` / `fig.legend(...)` 中直接显式写出 `loc`、`bbox_to_anchor`（按需）、`ncol`、`prop`（复制字体副本改字号）、`handlelength`、`handletextpad`、`labelspacing`、`columnspacing`、`borderaxespad`、`frameon`。

### 6.2 子图标题留白、子图编号与多子图视觉对齐

1. **子图标题与上边框留白（`ax.set_title(..., pad=...)`）**：使用 `ax.set_title(title, loc='left', fontsize=..., pad=...)` 时须显式设置合适 `pad`，不依赖 Matplotlib 默认值（约 `6 pt`）。以下为**推荐初始范围**（非强制数值），最终应结合画布尺寸、字体实际高度与导出效果判断（特别是常用 Times New Roman 字体中 `(a)`、`(b)` 括号下沿与上边框之间须留出明显呼吸距离）：

| 标题字号 | 推荐 `pad` |
| :--- | :--- |
| `12-14 pt` | `6-8 pt` |
| `16-18 pt` | `8-12 pt` |
| `20-24 pt` | `10-14 pt` |

2. **统一样式**：同一图件中所有子图编号（如 `(a)`、`(b)`、`(c)`）必须使用统一的字体、字号、字重（建议 `fontweight='bold'` 或统一使用 `my_font2`）与相对坐标基准。
3. **禁止左上角机械堆叠**：**严禁将子图编号与图例同时机械放在左上角**。常用稳定组合：
   - 子图编号在图内左上角 `(0.02, 0.95)`（确认左上无曲线峰值），图例置于右上角/右下角/图外上方；
   - 或子图编号置于子图外左上角（如 `ax.text(0.0, 1.03, '(a)', transform=ax.transAxes, ha='left', va='bottom', ...)`），彻底消除与图内曲线和图例的碰撞风险。
4. **保持合理间距**：子图编号与相邻曲线、阴影、图例、注释及边框之间保留足够空白距离。
5. **多子图对齐**：
   - 共享 X 轴的多子图仅在最底行显示 X 轴刻度标签与标题（上行隐藏冗余刻度标签，防止撞击下行标题或编号）；
   - 使用 `fig.align_ylabels(axes)` / `fig.align_xlabels(axes)` 保证不同量级（如 `0-120` 与 `-10-10`）的 Y/X 轴标题严格对齐；
   - 保持各子图绘图区边框宽度与编号坐标对齐。

### 6.3 刻度密度、版面推荐初始参数与空间不足处置

- **版面推荐初始设置（按需微调，保留例外）**：

| 项目 | 推荐初始设置 | 适用说明与例外 |
| :--- | :--- | :--- |
| 坐标轴端点留白 | 约为主刻度间隔的 `15%-30%`（可按需放宽至 `40%`） | 概率/百分比/归一化指标等明确物理边界（`0`/`1`/`100%`）允许直接作端点 |
| 子图横向间距 `wspace` | `0.20-0.35` | 避免相邻子图首尾刻度贴近；若采用 `constrained_layout` 自动布局，不必强制再设 `wspace` |
| 普通图例 `labelspacing` | `0.5-0.7` | 常规单行文字图例 |
| 含复杂数学公式的图例 `labelspacing` | `0.8-1.2` | 含 `\overline` 上划线、分式或多级上下标时，防行间拥挤 |

- **X/Y 轴标题与刻度标签距离独立控制**：`tick_params(axis='x'/'y', pad=...)` 与 `set_xlabel/set_ylabel(..., labelpad=...)` 严格分开设置。
- **日期与长文本刻度密度与对齐控制**：根据画布宽度与序列长度合理设定主刻度间隔（如 20 天图用 `DayLocator(interval=2)` 或 `3`，30 天图用 `interval=4` 或 `5`，避免密集日期标签彼此碰撞）；**旋转日期标签时默认使用 `ha='center'`（居中对齐刻度线，不额外加 `ha='right'` / `rotation_mode='anchor'` 导致标签整体偏向刻度左侧）**，除非用户明确指定其他对齐方式。
- **空间不足优先调布局而非缩字号**：遇到标签拥挤、图例放不下或子图拥挤时，**不得仅通过一味缩小字号来迁就空间**，应优先增大 `figsize`、调整子图行列布局、外置/共享图例、调整 `subplots_adjust` 边距或优化主刻度密度。

### 6.4 趋势公式与曲线标注的动态锚定原则

**核心原则：标注属于谁，就优先使用谁的坐标体系。**

- 属于**面板或固定角落**的元素（如面板编号 `(a)`/`(b)`、固定位置统计摘要框、与具体曲线无关的说明文字），继续适合使用 `ax.transAxes`。
- 属于**某条特定曲线/拟合线**的标注（如趋势斜率 `β`、回归方程），避免在多子图或多曲线上共用写死的 `ax.transAxes` 比例坐标（不同子图数据高度不同时易导致“一图压线撞点、另一图悬空飘远、归属感差”）。

1. **偏移量优先使用物理显示单位（`points`）**：不建议单纯使用 `y_fit + y_offset`，因为不同子图的 Y 轴量程可能不同，相同数据偏移量不代表相同的视觉距离。推荐使用 `ax.annotate` 配合 `textcoords='offset points'`：

```python
# 锚定拟合线数据坐标，并以物理显示单位(points)做稳定垂直偏移
ax.annotate(equation, xy=(x_anchor, y_fit_anchor), xycoords='data', xytext=(0, 10), textcoords='offset points', ha='center', va='bottom', color=line_color, fontsize=14)
```

2. **旋转角度须考虑坐标轴变换**：`np.degrees(np.arctan(slope))` 得到的是数据坐标中的角度，不一定等于屏幕上的实际倾斜角度：
   - 对于**普通线性坐标轴**，可配合 `transform_rotates_text=True`（及 `rotation_mode='anchor'`）让 Matplotlib 自动按轴变换旋转文字；
   - 对于**非线性坐标轴**（如对数轴）或**复杂布局**，应通过 `ax.transData.transform` 将拟合线两端点变换到显示坐标后再计算真实屏幕倾角：

```python
# 在显示坐标系中计算拟合线的实际屏幕倾角（兼容非线性坐标轴与任意纵横比）
p1, p2 = ax.transData.transform([(x0, y0), (x1, y1)])
angle_deg = np.degrees(np.arctan2(p2[1] - p1[1], p2[0] - p1[0]))
```

## 7. Semantic Color Mapping — 语义驱动的科学配色

配色不应仅追求“好看”或机械沿用默认循环色，而应根据科学变量的物理含义和研究要传递的信息主动进行视觉设计。

### 7.1 推荐基础语义色板（推荐初始值，非硬性常量）

| 语义类别 | 语义对象 | 推荐 HEX |
| :--- | :--- | :--- |
| 时间与季节语义 | 全年 / Annual | `#252525` |
| 时间与季节语义 | 冷季 / Cold | `#24649E` |
| 时间与季节语义 | 暖季 / Warm | `#B31C36` |
| 时间与季节语义 | 春季 / Spring | `#36966B` |
| 时间与季节语义 | 秋季 / Autumn | `#C28A36` |
| 统计与污染状态语义 | 常规水平 / Q50 | `#24649E` |
| 统计与污染状态语义 | 极端高值 / Q95 | `#B31C36` |
| 统计与污染状态语义 | 总体趋势 | `#252525` |
| 统计与污染状态语义 | 辅助参考线 | `#A6A6A6` |
| 变化方向语义（适用时） | 负异常 / 下降 | `#24649E` |
| 变化方向语义（适用时） | 零值 / 中性 | `#E5E5E5` |
| 变化方向语义（适用时） | 正异常 / 上升 | `#B31C36` |

### 7.2 三项核心约束

1. **语义化配色是优先原则，而不是绝对规则**：例如，PM$_{2.5}$ 浓度下降通常意味着空气质量改善，但边界层高度下降却可能意味着扩散条件恶化。因此，不能机械地规定“所有下降都是蓝色、所有上升都是红色”。Agent 应先理解变量的物理意义和图件希望表达的信息，再决定颜色。
2. **同一视觉通道优先编码一个主要语义维度（避免维度冲突）**：当一张图同时包含多个语义维度（如 S95 分解图同时涉及 `Annual` / `Cold season` 与 `Q50` / `Q95`）时，应先明确颜色负责区分哪一个维度：
   - 例如 `Annual` 和 `Cold season` 已通过子图标题区分时，不必再用颜色区分时间维度；
   - `Q50` 在两个子图中始终使用蓝色 `#24649E`，`Q95` 在两个子图中始终使用红色 `#B31C36`；
   - 若 `Annual`、`Cold season`、`Warm season` 出现在**同一张图**中对比，再使用黑 `#252525`、蓝 `#24649E`、红 `#B31C36` 区分时间语义。
3. **色觉友好与黑白印刷兼容性**：除颜色外，还应结合**线型、标记形状、填充纹理**等辅助通道区分变量，尤其是多曲线图不能仅依赖颜色传递关键信息。同时根据数据类型选择对应色板策略：

| 数据类型 | 配色策略 |
| :--- | :--- |
| 离散类别 | 定性色板（Qualitative） |
| 浓度、强度等连续变量 | 顺序色板（Sequential） |
| 正负异常、相对变化 | 发散色板（Diverging） |
| 风向等周期性变量 | 循环色板（Cyclic） |

## 8. 高清晰度与出版级输出规范

延续现有字体控制规范，建立可复用的出版级图像导出标准。

### 8.1 屏幕预览与默认输出格式建议

| 场景 / 格式 | 类型 | 推荐默认配置 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **屏幕预览** | 交互显示 | `fig, ax = plt.subplots(figsize=(...), dpi=150)` | Spyder / Notebook 交互式预览，兼顾清晰度与刷新速度 |
| **PNG** | 位图导出 | `dpi=600`（默认高清标准） | 高清预览、组会/学术汇报、常规投稿与审稿附带图 |
| **PDF** | 矢量导出 | 矢量保留 + `pdf.fonttype = 42` | 论文正式投稿（优先推荐）、无损缩放与后期编辑 |
| **SVG** | 矢量导出 | 矢量保留 + `svg.fonttype = 'none'` | Adobe Illustrator / Inkscape 进一步排版精修（优先支持） |
| **TIFF** | 位图导出（按需） | `dpi=600`, `pil_kwargs={'compression': 'tiff_lzw'}` | 目标期刊明确要求高分辨率 TIFF 提交时使用 |

### 8.2 清晰度机理、矢量保真与字体嵌入

1. **正确理解 DPI 的作用边界**：`dpi` 主要决定位图（PNG/TIFF）的像素密度以及矢量文件中被栅格化元素的分辨率，**不决定纯矢量文字、线条与几何对象的清晰度**；**严禁企图通过单纯提高 DPI 来解决字体过小、标签重叠或布局拥挤问题**。
2. **优先保留矢量属性**：曲线、散点（常规样本量）、误差棒、柱形、边框与文字均应保持纯矢量；**避免不必要的 `rasterized=True`** 及先导出低分辨率位图再二次嵌入的低质流程（仅在超大规模散点/高密网格导致 PDF 体积过大时，才针对该单一图层按需启用高 DPI 栅格化并显式说明）。
3. **字体嵌入与文字可编辑性**：
   - 导出 PDF/PS 前显式配置 `plt.rcParams['pdf.fonttype'] = 42` 与 `plt.rcParams['ps.fonttype'] = 42`（TrueType 字体嵌入，确保 Adobe Illustrator / PDF 阅读器中文字保持可编辑而非 Type 3 位图轮廓）；
   - 导出 SVG 前显式配置 `plt.rcParams['svg.fonttype'] = 'none'`（保留原生 `<text>` 文本节点，便于 AI 直接编辑文字）。
4. **防裁切与外围留白可控**：
   - 导出时合理控制 `bbox_inches='tight'` 与 `pad_inches`（推荐 `0.10-0.18` 英寸），既防止轴标题、外置图例、旋转日期标签被裁切，又避免画布四周留白过大或过小；
   - 导出语句直接显式写出格式、`dpi`、`facecolor`、`transparent`、`bbox_inches` 与 `pad_inches`，便于单行微调。

### 8.3 出版级多格式导出模板（简洁直写，默认注释防覆盖用户文件）

```python
# 矢量文字可编辑性配置（PDF TrueType 嵌入 + SVG 保留文本对象）
plt.rcParams['pdf.fonttype'] = 42
plt.rcParams['ps.fonttype'] = 42
plt.rcParams['svg.fonttype'] = 'none'

# 按需取消注释导出（默认不擅自写入磁盘覆盖文件）
# fig.savefig(r'.\PM25_counterfactual.png', format='png', dpi=600, facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
# fig.savefig(r'.\PM25_counterfactual.pdf', format='pdf', facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
# fig.savefig(r'.\PM25_counterfactual.svg', format='svg', facecolor='white', transparent=False, bbox_inches='tight', pad_inches=0.12)
# fig.savefig(r'.\PM25_counterfactual.tiff', format='tiff', dpi=600, facecolor='white', bbox_inches='tight', pad_inches=0.12, pil_kwargs={'compression': 'tiff_lzw'})
```

## 9. 绘图后视觉质量检查机制、资源保护与代码分离原则

代码能够运行并生成图片，并不代表图件视觉质量合格。**核心原则（绘图与验证代码分离 + 分级触发 + 临时文件即用即清）**：
- **明确区分三类执行场景**：
  1. **常规日常绘图交付（默认纯代码，零执行、零中间文件）**：普通单图或局部样式微调优先直接提供**简洁、完整、可直接粘贴到 Spyder 运行**的绘图代码，**不默认在用户代码中插入边界框检测函数、冗长日志及断言**，也不为简单图件额外拉起 Python 进程或残留中间文件；未执行时明确告知用户代码尚未实机运行。
  2. **复杂图件的 Agent 自主判断（轻量自检 + 即用即清）**：当图件属于高碰撞/高排版风险（如多子图联合排版、密集注释与箭头、复杂概念图复刻、易遮挡的图例避让）且**用户未禁止运行**时，保留 Agent 的自判能力——允许启动低开销验证（优先 `100-120 dpi` 低分辨率预览，控制迭代次数，避免反复 `600 dpi` 高分辨率渲染占用内存）；验证期间可临时生成中间脚本与预览图，但**复核完成后必须立即清理删除全部临时过程文件**，不残留垃圾文件。
  3. **显式要求运行/排查或 Skill 开发验收（完整渲染复核 + 即用即清）**：当用户明确要求运行检查/出图，或处于 Skill 开发测试与质量验收时，不得仅以“代码退出码为 0”或“图片已保存”作为完成标准；须在 `fig.canvas.draw()` 后结合 `renderer = fig.canvas.get_renderer()` 的几何边界检测与**实际导出 PNG 图件的视觉复核**完成检查闭环，并在确认后及时清理临时自检文件（仅保留用户明确要求保存的最终成品）。
- **读取实际 PNG 复核原则**：有条件且用户未禁止运行时，Agent 应**读取实际渲染的 PNG 图件进行视觉检查，并根据检查结果重新调整参数**，而不是仅凭代码判断绘图质量。
- **用户指令最高优先级**：只要用户明确表示“只给代码 / 不要运行 / 省内存”，必须无条件跳过本地执行与任何中间文件生成，覆盖 Agent 的自判触发。

### 9.1 核心视觉质量复核清单（Post-render Visual QA）

1. **标题与边框是否存在拥挤**：尤其检查 `ax.set_title` 底部（如 Times New Roman 括号下沿）与上边框的距离。
2. **公式、文字、图例与曲线是否发生碰撞**：包括趋势公式、散点标记、拟合线、置信/百分位带及统计框。
3. **标注与对应曲线是否具有明确的视觉归属**：跨子图曲线高度变化时，标注应锚定各自曲线并保持稳定的显示距离。
4. **子图之间的刻度与标签是否过于接近**：检查相邻子图的首尾刻度标签及 `wspace`/`hspace` 留白。
5. **颜色是否符合物理语义及全文一致性**：核查是否遵守“同一视觉通道优先编码一个主要语义维度”，且多曲线具备非颜色辅助区分。
6. **字体、数学符号、上下标是否正确渲染**：核查 Times New Roman、`mathtext`、原生单位字符、数学负号 `−` 与零刻度 `0`。
7. **导出后的图件是否存在裁切或元素溢出**：确认标题、轴标签、外置图例及旋转刻度完整落在导出画布内。

### 9.2 十项自动几何检测与视觉明细对照表

| 序号 | 检查项 | 自动几何检测方法（基于 `renderer`） | 人工/图像视觉复核重点 |
| :--- | :--- | :--- | :--- |
| 1 | **坐标轴首尾留白与端点非刻度** | 对比数据 `[x_min, x_max]` / `[y_min, y_max]` 与 `xlim`/`ylim`；同时核查 X/Y 轴首尾可见主刻度距边框端点的距离，**严禁主刻度直接落在边框端点上**（默认距端点 `≥ 12%` 主刻度步长或 `≥ 1.5%` 轴跨度；明确物理边界 `0`/`1`/`100%` 及用户显式锁限贴边例外） | 首尾数据点、柱形及首尾主刻度均远离边框角，有舒适呼吸感 |
| 2 | **数据无非预期裁切** | 校验全部有效数据极值（含误差棒/P05/P95）均处于轴限内（若用户显式锁限，则记录为已知用户限定） | 确认峰值、误差棒端点与标注未被边框切断 |
| 3 | **图例、标题与子图编号不重叠/不拥挤** | 比较 `legend.get_window_extent(renderer)`、子图编号与 `title.get_window_extent(renderer)` 之间及与上边框 `ax.bbox` 是否相交/贴边 | 确认标题 `pad` 充足（括号下沿不贴上边框）、图例与编号间距清晰 |
| 4 | **图例/标注不遮挡重要数据且归属明确** | **禁止仅用曲线整条外接矩形 `line.get_window_extent()` 机械判定！**须将曲线折线段、散点中心、误差棒线段、填充区间边界采样点及柱形矩形变换到显示坐标 `ax.transData.transform(...)`，逐段判定与 `legend_bbox` 或公式标注的真实相交 | 检查图例及公式标注是否压住关键峰值/回归线，且公式与各自曲线归属一目了然 |
| 5 | **刻度标签无重叠** | 检测同一轴相邻可见 `xticklabels` / `yticklabels` 的 `get_window_extent(renderer)` 两两是否相交 | 检查旋转日期标签、多子图交界处首尾刻度是否视觉粘连 |
| 6 | **轴标题/注释/图例不越界** | 核查各元素 `get_window_extent(renderer)` 与其他文字无重叠，并对比 `fig.get_tightbbox(renderer)` 与 `fig.bbox` / 导出裁切边界 | 确认 PNG/PDF 边缘无文字切边或标题缺失 |
| 7 | **多子图对齐与语义色一致性** | 对比同列子图 `ax.get_position()` 的 `x0`/`width`（或同行 `y0`/`height`）、子图编号相对坐标与轴标题对齐坐标；核查跨子图同类语义对象颜色一致 | 目视确认边框、编号、轴标题对齐，且颜色符合物理语义、无维度冲突 |
| 8 | **导出图件清晰完整** | 校验输出文件非空、位图像素分辨率符合 `figsize × dpi`、矢量 PDF/SVG 保留字体嵌入设置 | 实际打开导出图确认无糊化、无锯齿、无异常白边 |
| 9 | **字体、符号、零/负刻度规范** | 核查 `mathtext.fontset=='custom'`、原生单位字符存在、零 `–`/`—`/`－`、负刻度含 `−`（U+2212）且 `axes.unicode_minus=True`、零刻度显示为 `'0'`（无 `-0`/`0.0`） | 确认 Times New Roman、上下标高度、零刻度与数学负号协调一致 |
| 10 | **整体空间均衡美观** | 自动检测无法替代整体构图审美 | 必须实际查看导出图片，评估留白均衡、层次清晰与发表就绪度 |

### 9.3 基于 Renderer 与真实数据路径的检测参考代码（纯 NumPy + Matplotlib 3.5.2）

> **为什么不能用 `line.get_window_extent()` 判断曲线与图例重叠？**  
> 一条跨越整幅图的折线或波动曲线，其轴对齐外接矩形（AABB）几乎覆盖整个绘图区，任何放在图内空白处的图例都会被误判为“与曲线重叠”。正确做法是将折线的每一条相邻线段 $(p_i, p_{i+1})$ 转换到显示像素坐标后，用线段-矩形相交算法（如 Liang-Barsky）精确检测该折线段是否真正穿过图例边界框；对散点检测点坐标及半径，对 `fill_between` 检测对应 X 区间内上下边界与图例 Y 范围的重叠，对柱状图检测每个柱形 `Rectangle.get_window_extent(renderer)`。

```python
# 轻量透明 Post-render 核心检测片段（仅依赖 NumPy 与 Matplotlib，无额外第三方包）
def _segment_intersects_bbox(p0, p1, bbox):
    """Liang-Barsky 线段与轴对齐矩形相交检测（显示像素坐标）。"""
    x0, y0 = float(p0[0]), float(p0[1])
    dx, dy = float(p1[0] - p0[0]), float(p1[1] - p0[1])
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - bbox.x0), (dx, bbox.x1 - x0), (-dy, y0 - bbox.y0), (dy, bbox.y1 - y0)):
        if abs(p) < 1e-12:
            if q < 0:
                return False
        else:
            r = q / p
            if p < 0:
                if r > t1: return False
                if r > t0: t0 = r
            else:
                if r < t0: return False
                if r < t1: t1 = r
    return t0 <= t1

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
# 1. 刻度标签两两重叠检测
x_boxes = [lbl.get_window_extent(renderer) for lbl in ax.get_xticklabels() if lbl.get_visible() and lbl.get_text().strip()]
x_tick_overlaps = sum(1 for i in range(len(x_boxes) - 1) if x_boxes[i].overlaps(x_boxes[i + 1]))
# 2. 图例与真实曲线折线段相交检测（避免整条曲线外接矩形误报）
leg = ax.get_legend()
line_hits = 0
if leg is not None and leg.get_visible():
    leg_box = leg.get_window_extent(renderer)
    for line in ax.get_lines():
        if not line.get_visible() or line.get_label().startswith('_'):
            continue
        xy_disp = line.get_transform().transform(line.get_xydata())
        valid = np.all(np.isfinite(xy_disp), axis=1)
        xy_disp = xy_disp[valid]
        if any(_segment_intersects_bbox(xy_disp[i], xy_disp[i + 1], leg_box) for i in range(len(xy_disp) - 1)):
            line_hits += 1
```

## 10. 紧凑完整参数写法示范（遵循最小必要参数抽离 + 绘图与验证分离）

```python
# ---------------> 坐标轴参数设置（单次参数直写函数，就地清晰可改） ---------------------------
# 设置坐标轴标题（X/Y 字号与 labelpad 独立控制；PM2.5 遵循原生单位字符规范）
ax.set_xlabel('Date', fontproperties=my_font1, fontsize=35, labelpad=15)
ax.set_ylabel('PM$_{2.5}$ (μg/m³)', fontproperties=my_font1, fontsize=40, labelpad=15)

# 设置 X/Y 轴刻度线及刻度标签间距（pad 独立控制）
ax.tick_params(axis='x', direction='out', length=14, width=2.0, pad=10, colors='black')
ax.tick_params(axis='y', direction='out', length=14, width=2.0, pad=10, colors='black')

# 分别设置 X/Y 轴刻度标签字体、字号与旋转角度
for label in ax.get_xticklabels():
    label.set_fontproperties(my_font1); label.set_fontsize(30); label.set_rotation(15); label.set_horizontalalignment('center')
for label in ax.get_yticklabels():
    label.set_fontproperties(my_font1); label.set_fontsize(35); label.set_rotation(0)

# X 轴基于真实时间跨度适度留白；Y 轴使 0 刻度远离底边框，但不显示负浓度刻度
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
ax.xaxis.set_major_locator(mdates.DayLocator(interval=2))
x_span = x.max() - x.min()
ax.set_xlim(x.min() - x_span * 0.03, x.max() + x_span * 0.03)
y_upper = float(np.ceil(np.nanmax([y_obs, y_p95]) / 20.0) * 20.0)
ax.set_yticks(np.arange(0, y_upper + 1, 20))
ax.set_ylim(-6, y_upper + 14)

# 设置四周边框、网格线与图例（优先图内空白区；复制字体副本独立调整图例字号）
for spine in ['top', 'bottom', 'left', 'right']:
    ax.spines[spine].set_linewidth(2.2); ax.spines[spine].set_color('black'); ax.spines[spine].set_visible(True)
ax.grid(True, color='gray', linestyle=':', linewidth=1, alpha=0.4, zorder=1)
legend_font = my_font4.copy(); legend_font.set_size(22)
ax.legend(loc='upper right', bbox_to_anchor=(0.99, 0.98), ncol=2, prop=legend_font, frameon=False, handlelength=2.2, columnspacing=1.2, labelspacing=0.6, handletextpad=0.6, borderaxespad=0.4)
fig.subplots_adjust(left=0.10, right=0.97, top=0.92, bottom=0.18)
```

## 11. 科研绘图的科学严谨性（强制要求）

1. **准确标注区间含义**：使用 `ax.fill_between` 绘制重抽样或模型集成的分位数带（如 `P05-P95`、`P25-P75`）时，图例与正文必须明确其为**百分位区间（Percentile range）**，**严禁误称为置信区间（Confidence interval）**。
2. **禁止视觉掩盖异常**：不得为了美观或版面整齐，通过人为收紧 `ylim` / `xlim` 来截断有效数据或隐藏异常预测值、负值与极端观测峰值；若确实需要局部放大图，应保留主图完整范围并明确标注。
3. **禁止暗中平滑或截断**：不得未经许可对绘图序列做滑动平均、样条平滑或去极值处理。
4. **合成数据显式标注**：未取得真实科研数据时，仅提供绘图代码或在标题/注释中明确标明为合成示意数据，绝不伪造真实观测结论。
