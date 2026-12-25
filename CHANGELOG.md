# Changelog

本项目记录 `scientific-python-style` 的版本演进。

## [v0.2.2] - 2026-12-25

### Added / Strengthened
- **科研绘图长期设计理念**：在 `SKILL.md` 与 `references/matplotlib-style.md` 开头正式确立“**科学含义优先，视觉语义其次，版面美学再次，最终通过实际渲染进行质量验证**”。
- **Semantic Color Mapping（语义驱动的科学配色）**：在 `SKILL.md`（MUST #11）及 `references/matplotlib-style.md`（新增独立第 7 节）沉淀推荐基础语义色板（时间/季节、统计/污染状态、变化方向三组共 7 个基础 HEX 色值）与三大约束：优先原则而非机械教条（如 PM$_{2.5}$ 下降 vs 边界层高度下降）、同一视觉通道优先编码一个主要语义维度（如 S95 分解图中子图区分时间而颜色专注区分 Q50/Q95）、色觉友好与黑白印刷兼容（含 4 类数据类型配色策略表）。
- **子图标题留白（`ax.set_title(..., pad=...)`）与推荐初始版面参数**：按标题字号给出推荐 `pad` 范围（`12-14 pt` → `6-8 pt`、`16-18 pt` → `8-12 pt`、`20-24 pt` → `10-14 pt`），补充推荐初始参数表（端点留白 `15%-30%` 步长、`wspace` `0.20-0.35` 且注明 `constrained_layout` 例外、普通/复杂公式图例 `labelspacing`），并明确概率/百分比/归一化等明确物理边界（`0`/`1`/`100%`）可直接作坐标轴端点。
- **趋势公式与曲线标注动态锚定原则**：在 `references/matplotlib-style.md` 新增 `6.4` 节，确立“标注属于谁，就优先使用谁的坐标体系”——曲线标注优先锚定数据坐标并配合 `textcoords='offset points'` 物理显示单位偏移，给出显示坐标系 `ax.transData.transform` 倾角计算写法（兼顾非线性坐标轴与复杂布局），同时保留 `ax.transAxes` 用于面板编号与固定位置统计框。
- **Post-render Visual QA 工作流程强化**：在 `SKILL.md`（MUST #10）与 `references/matplotlib-style.md`（顺延为第 9 节）新增 7 项核心视觉质量复核清单，明确有条件且未被禁止运行时应读取实际渲染的 PNG 图件进行视觉复核并据以调参，同时保持原有默认轻量化交付与临时文件即用即清原则不变。

## [v0.2.1] - 2026-12-18

### Added / Strengthened
- **坐标轴端点非刻度强制规范（No Endpoint Ticks Rule）**：在 `SKILL.md`（MUST #9 与交付前检查清单）及 `references/matplotlib-style.md`（第 5 节与第 8.1 节）将“X/Y 轴端点不得直接是主刻度，靠近两端的主刻度线必须与边框端点保留合适空隙”升级为强制要求：
  - 连续数值轴/双向贡献图默认两端主刻度距边框保留 `15%-40%` 主刻度步长（或 `2%-6%` 轴跨度），例如步长 `20`、最大刻度 `120` 时 `ylim` 上限设 `126-130`；步长 `10`、最小刻度 `−20` 时 `xlim` 下限设 `-24`~`-25`；分类轴首尾刻度中心距边框 `0.55-0.80` 类别单位。
  - 明确区分“用户显式口头锁死贴边范围”与“待美化旧脚本中 `xlim`/`ylim` 碰巧压在主刻度上”：后者默认判定为端点压线缺陷并主动外扩留空隙。
- **Post-render 自动端刻度检测**：在开发库 `benchmarks/scripts/post_render_qc.py` 第 1 项检查中新增首尾可见主刻度距边框端点空隙检测，自动捕获端点直接压在主刻度线上的缺陷。

## [v0.2.0] - 2026-12-11

### Added
- **最小必要参数抽离原则（Minimal Necessary Parameter Extraction）**：在 `SKILL.md` 与 `references/matplotlib-style.md`（第 1.4 节）正式明确“参数显式化不等于参数变量化”——单次使用的字号、颜色、线宽、`pad`/`labelpad`、`subplots_adjust` 等参数直接写入对应函数调用，仅对重复使用、具有科学含义或需全局统一控制的参数独立抽离变量，避免过度变量化与黑盒封装。
- **坐标轴首尾适度留白原则**：在 `references/matplotlib-style.md`（第 5 节）建立 X/Y 轴留白规范（结合数据范围、刻度间隔与图件类型灵活确定，不机械套用固定比例；时间序列按真实时间跨度计算不改原始时间；非负浓度折线图可适当向下扩展使 `0` 刻度远离底边框且不显示负浓度刻度；柱状图严格保持底边 `0` 基线；**用户显式指定坐标轴范围具有最高优先级**）。
- **图例图内优先避让与子图编号对齐规范**：在 `references/matplotlib-style.md`（第 6 节）明确图例不得与 6 类元素重叠、不单一依赖 `loc='best'`、优先置于图内空白区（仅图内确无空间时移至图外或顶部共享，绝不默认全移图外）、严禁将子图编号与图例同置左上角，并补充 `fig.align_ylabels()` / `align_xlabels()` 与刻度密度规范。
- **严格继承与零刻度规范**：在 `SKILL.md` 与 `references/matplotlib-style.md`（第 2.4-2.5 节）强调新增规范不得削弱既有字体/符号体系，明确保持 `axes.unicode_minus=True`（负刻度使用数学负号 `−` U+2212）且**零刻度统一显示为 `'0'`**（避免 `-0`/`0.0`）。
- **高清晰度与出版级输出规范**：在 `references/matplotlib-style.md`（第 7 节）明确屏幕预览 `150 dpi` 左右、PNG 默认 `600 dpi`、优先支持矢量 `PDF`（`pdf.fonttype=42`）与 `SVG`（`svg.fonttype='none'` 保留 `<text>`）及按需 600 dpi LZW `TIFF`，明确 DPI 与矢量清晰度的边界，反对单纯靠提 DPI 或缩字号掩盖布局拥挤。
- **绘图代码与验证代码分离及 Post-render 视觉质量检查机制**：在 `SKILL.md`、`references/matplotlib-style.md`（第 8 节）与 `references/agent-collaboration.md` 明确区分“交付给科研人员的简洁绘图代码”与“内部 QA/测试/按需审计的 10 项 Post-render 检查”；新增独立核验工具 `benchmarks/scripts/post_render_qc.py`（基于 `renderer` 与 Liang-Barsky 真实路径碰撞检测，禁止整条曲线外接矩形误判）。
- **8 类科研绘图升级前后对比基准与验收记录**：新增 `benchmarks/scripts/run_v020_visual_benchmarks.py`（输出至 `benchmarks/outputs/v0.2.0_comparisons/`）、测试用例 `TC-17`~`TC-24`、`tests/acceptance_criteria.md` 第 6 节及 `reports/visual_layout_upgrade_report_v0.2.0.md`。

### Changed
- 增量更新 `examples/timeseries_plot_example.py`：落实最小必要参数抽离（单次参数直写函数）、非负浓度 `0` 刻度离底无负刻度、图内图例避让、150 dpi 预览 + 600 dpi PNG / 矢量 PDF/SVG 导出模板，并保持绘图代码简洁（不夹带冗长验证代码）。

### Verified
- 在 Python 3.9.13 / Matplotlib 3.5.2 下运行全部 4 个示例脚本均退出码 `0`。
- 运行 `benchmarks/scripts/run_v020_visual_benchmarks.py` 完成全部 8 类代表性场景升级前后对比：8 组 `before` 对照图均复现预期缺陷，8 组 `after` 图件均通过 10 项 Post-render 自动检查（`8/8 PASS_AUTO`，零告警，含 600 dpi PNG、矢量 PDF `fonttype=42`、SVG `<text>` 与 TIFF 600 dpi LZW 核查），并完成全部 8 组实际渲染 PNG 图像的人工视觉复核。
- 已同步更新全局已安装 Skill 目录（`~/.agents/skills/scientific-python-style`）。

### Pending
- 待项目所有者在 Windows Spyder 自定义混合字体（`my_font1`~`my_font4`）环境下完成最终视觉验收；TC-17~TC-24 的隔离 Agent 端到端行为测试待按需补充。

## [v0.1.2] - 2026-12-06

### Added
- **科研绘图文本连字符与区间连接符规范（ASCII Hyphen Rule）**：在 `SKILL.md` 与 `references/matplotlib-style.md`（第 2.4 节）新增规范，要求科研绘图图例、坐标轴标签、标题、注释及区间表达中的普通连字符和范围连接符统一使用英文半角 ASCII 连字符 `-`（U+002D），禁止使用 En Dash `–`（U+2013）、Em Dash `—`（U+2014）和全角连字符 `－`（U+FF0D）。
- **适用边界保护**：明确该规范不扩展至科学单位原生 Unicode 字符（`μ`、`°`、`³`、`²`、`±` 等）、Matplotlib MathText/LaTeX 表达、数学负号与负刻度渲染（严禁修改 `axes.unicode_minus`）及用户指定原始文本。
- **专项测试 TC-16**：在 `tests/test_cases.md` 与 `tests/acceptance_criteria.md` 新增覆盖 6 项细则的专项测试场景与验收条目。

### Fixed
- 审查并修正现有绘图代码中的 En Dash（`–`）：更新 `SKILL.md`、`references/matplotlib-style.md`、`examples/timeseries_plot_example.py` 及 `benchmarks/scripts/02_percentile_band_timeseries.py` 中的 `P05–P95`/`P25–P75` 为半角 `P05-P95`/`P25-P75`。

### Verified
- 全量扫描全部 `.py` 绘图代码，非 ASCII 连字符命中数为 `0`；`examples/timeseries_plot_example.py` 与 `benchmarks/scripts/02_percentile_band_timeseries.py` 在 Python 3.9.13 下重跑通过（退出码 `0`）。
- 隔离黑盒 Agent 执行 TC-16 真实绘图代码生成测试并实际运行校验：6 项细则全部通过，零 `–`/`—`/`－`，`axes.unicode_minus` 保持 `True`（配置保留），并在 `fig.canvas.draw()` 后实测负刻度标签渲染为 `'−20'`、`'−10'`（确含数学负号 `−` U+2212，且 `times.ttf` 支持 U+2212），退出码 `0`。
- 已同步更新全局已安装 Skill 目录（`~/.agents/skills/scientific-python-style`）。

## [v0.1.1] - 2026-12-05

### Fixed
- **图例字号独立调节修复（TC-12）**：在 `SKILL.md` 与 `references/matplotlib-style.md` 中明确标注 Matplotlib `ax.legend()` 同时传 `prop` 与 `fontsize` 时 `fontsize` 会被静默忽略的坑点，统一规范为复制字体对象并修改副本字号（`legend_font = my_font4.copy(); legend_font.set_size(22)`）再传 `prop`，既不污染原字体对象又保留原字体文件路径。
- **MathText 初始化条件同步加固（TC-12 / TC-13 / TC-14）**：将 `references/matplotlib-style.md` 第 2.1 节示范代码块升级为四项一致性核查写法（`mathtext.fontset` / `rm` / `it` / `bf` 均已匹配时直接复用，不匹配时才同步），防止 Agent 直接复制无条件覆写代码。
- **跨版本小时频率与重复导入提示（TC-02）**：在 `references/data-processing.md` 补充 pandas 1.4.x (`'H'`) 与 pandas 2.2+ (`'h'`) 差异，推荐跨版本写法 `freq=pd.offsets.Hour(1)`；在 `references/agent-collaboration.md` 强化避免在接续代码段中重复 `import`。

### Verified
- 使用隔离黑盒 Agent 重跑原始 TC-12、TC-13、TC-14 与 TC-02，并在 Python 3.9.13 / Matplotlib 3.5.2 / pandas 1.4.4 下完成程序化回归校验：
  - TC-12 图例实际渲染字号 `[22.0, 22.0, 22.0]`，原 `my_font4` 保持 `20.0 pt` 且字体文件路径保留（`fname preserved: True`）。
  - MathText 已有配置匹配时 `wrote=False`（直接复用），不匹配时 `wrote=True`（同步四项至目标字体）。
  - 全部 15 项真实 Agent 行为测试达到 **15 / 15 完全通过**；4 个示例脚本全部退出码 `0`。

### Pending
- 待项目所有者在 Windows Spyder 真实自定义字体环境（`my_font1`~`my_font4`）下完成最终视觉验收。

## [v0.1.0] - 2026-12-05

### Added
- 创建轻量化、渐进式加载的 `scientific-python-style` Skill 目录结构。
- 基于初始 `SKILL.md` 设计稿完成核心入口 `SKILL.md`，明确触发条件、三级规范体系（强制要求 / 默认偏好 / 可调整参考参数）、三项重点科研绘图原则（**显式且完整的绘图参数控制原则**、**统一字体控制原则**与**原生字体优先及最小必要数学渲染原则**）、按需加载路由表及交付前检查清单。
- 编写 5 份按需加载参考文档：`coding-style.md`、`data-processing.md`、`machine-learning.md`、`matplotlib-style.md`、`agent-collaboration.md`。
- 编写 4 份可独立运行的合成数据科研示例脚本：`data_processing_example.py`、`xgboost_example.py`、`counterfactual_analysis_example.py`、`timeseries_plot_example.py`，并在 Python 3.9.13 环境中完成实际运行验证。
- 建立 15 个覆盖全部核心规范（含科研绘图参数完整性与 X/Y 轴独立控制、统一字体控制、原生字符与最小必要数学排版）的测试场景（`tests/test_cases.md`）与 v0.1.0 验收标准（`tests/acceptance_criteria.md`）。
- 输出第一阶段开发与验证报告 `reports/development_report_v0.1.0.md`。

### Notes
- 本版本为第一阶段初始版本，等待总负责人（ChatGPT）技术审计与项目所有者验收。
- AI Agent 端到端行为测试及跨平台（Codex / Claude Code）实测标记为未验证，计划在后续阶段补齐。
