# Scientific Python Style (`scientific-python-style`)

[![Version](https://img.shields.io/badge/version-v0.2.2-24649E.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-36966B.svg)](LICENSE)

一套面向**真实科研 Python 工作流（尤其是 Spyder 交互式分析）**的 AI Agent Skill，覆盖科研数据处理、机器学习建模（XGBoost / scikit-learn / SHAP）、气象反事实分析及出版级 Matplotlib 科研绘图。

> **长期设计理念**：**科学含义优先，视觉语义其次，版面美学再次，最终通过实际渲染进行质量验证。**

## 1. 项目定位

本项目**不是**通用软件工程规范，也**不是**机械式的 PEP 8 格式化指南，而是一套**观点鲜明（Opinionated）的科研实战 Skill**：

- **开箱即用**：帮助 AI Agent 摆脱“代码退出码为 0，但 Spyder 里看不清中间变量、画出来的图不能投稿”的通病。
- **欢迎 Fork 定制**：文档中保留了默认字体习惯（如 Times New Roman、`my_font1`~`my_font4` 复用约定）和推荐语义色板，不同学科的科研人员可以直接 Fork 后按需替换。

核心工作流偏好：

- 科学正确性与可复现性始终优先于代码形式。
- 横向紧凑、纵向简洁：函数调用参数尽量保持单行，减少纵向滚动。
- 顺序式可交互脚本：保留有科学意义的中间变量，便于在 Spyder Variable Explorer 中检查。
- 最小必要参数抽离：单次参数直接显式写入对应函数，拒绝过度封装和黑盒类。
- 中文注释解释科研意图，英文变量名表达物理/统计含义；分阶段协作，默认一次交付一个可验证模块。

## 2. 直观效果对比（Before vs After）

![Before vs After Comparison](assets/before_after_comparison.png)

> 注：上图使用 100% 合成数据生成，仅用于展示视觉排版差异（对应示范脚本见 [`examples/semantic_multipanel_example.py`](examples/semantic_multipanel_example.py)）。

与常见默认绘图相比，下排（`scientific-python-style v0.2.2`）自动解决了 4 类高频痛点：

1. **标题留白（`ax.set_title(..., pad=...)`）**：按字号显式设置 `pad`，避免 Times New Roman 中 `(a)`、`(b)` 括号下沿紧贴上边框。
2. **语义驱动配色 + 非颜色辅助区分**：子图标题区分时间维度（`Annual` / `Cold season`），颜色专注区分统计状态（`Q50` 蓝 `#24649E` + 圆点，`Q95` 红 `#B31C36` + 方块），避免维度冲突并兼顾黑白印刷。
3. **趋势公式动态锚定**：不再硬写 `ax.transAxes` 比例坐标（防止一图悬空、一图压线），改用 `ax.annotate` 锚定拟合线数据坐标并配合 `textcoords='offset points'` 物理显示单位偏移。
4. **端点非刻度留白与图例行距**：常规连续轴首尾主刻度远离边框角（同时尊重 `0`/`1`/`100%` 物理边界例外），合理拉开子图横向间距 `wspace` 与含 `\overline` 公式的图例 `labelspacing`。

## 3. 工作原理（How It Works）

```mermaid
flowchart TD
    A["User Request · Spyder & Scientific Python"] --> B["SKILL.md · Core Rules & Progressive Loader"]
    B --> R1["data-processing.md · Index & Integrity"]
    B --> R2["machine-learning.md · XGBoost, SHAP & CF"]
    B --> R3["coding-style.md · Compact & Inspectable"]
    B --> R4["matplotlib-style.md · 4-Layer Plotting System"]
    R4 --> P1["1. Scientific Meaning · Exact bounds & stats"]
    P1 --> P2["2. Semantic Color Mapping · 1 channel, 1 dimension"]
    P2 --> P3["3. Layout Aesthetics · Title pad, axis gap & offset points"]
    R1 --> G{"Visual QA requested or high layout risk?"}
    R2 --> G
    R3 --> G
    P3 --> G
    G -- "No / Code-only" --> D1["Clean Spyder Script · Zero temp files"]
    G -- "Yes" --> V1["Render PNG & Post-render Visual QA (7 checks)"]
    V1 -- "Collision / Crowding" --> P3
    V1 -- "Pass & Cleanup Temp" --> D2["Publication Output · 600 DPI PNG / Vector PDF & SVG"]
```

## 4. 核心能力与设计亮点

- **科研数据与建模严谨性**：保护原始数据副本，严禁擅自插值/删异常值/平滑/截断；严格校验索引对齐与特征列顺序；区分百分位区间（`P05-P95`）与置信区间，区分统计归因与因果推断。
- **Semantic Color Mapping（语义驱动的科学配色）**：内置时间/季节（全年黑灰 `#252525`、冷季蓝 `#24649E`、暖季红 `#B31C36`、春绿 `#36966B`、秋棕 `#C28A36`）、统计/污染状态与变化方向三组推荐色板，并强制遵守三大约束：物理意义优先而非机械套色、同一视觉通道优先编码一个主要语义维度、色觉友好与黑白印刷兼容（定性/顺序/发散/循环四类色板策略）。
- **统一字体与科学符号体系**：协同配置普通字体、`MathText` 与原生 Unicode 字符（如 `PM$_{2.5}$ (μg/m³)`）；普通连字符统一半角 `-`，严格保留 `axes.unicode_minus=True`（负刻度数学负号 `−`）与零刻度 `'0'`。
- **出版级输出与资源保护**：默认轻量化纯代码交付（不在日常绘图代码中夹带冗长检测逻辑）；高风险复杂图件可按需低开销验证并即用即清临时文件；导出默认支持 `PNG 600 dpi` 与矢量 `PDF`/`SVG`（`pdf.fonttype=42`、`svg.fonttype='none'`）。
- **Post-render Visual QA（7 项核心视觉复核）**：有条件且未禁止运行时，读取实际渲染的 PNG 图件检查标题拥挤度、元素碰撞、标注归属、子图间距、语义色一致性、字体/符号渲染及导出裁切，根据结果重调参数。

## 5. 目录结构

```text
scientific-python-style/
├── SKILL.md                                  # 核心入口（YAML frontmatter + 规范分级 + 按需加载路由）
├── README.md                                 # 项目说明、效果图与安装使用指南
├── CHANGELOG.md                              # 版本变更记录（当前 v0.2.2）
├── LICENSE                                   # MIT 开源许可证
├── .gitignore                                # Git 忽略规则
├── assets/
│   └── before_after_comparison.png           # 合成数据 Before vs After 效果对比图
├── references/                               # 按任务类型渐进加载的细分规范
│   ├── coding-style.md                       # 排版、命名、分节与 Spyder 习惯
│   ├── data-processing.md                    # pandas/NumPy 数据处理与索引对齐规范
│   ├── machine-learning.md                   # sklearn/XGBoost/SHAP 与防泄露规范
│   ├── matplotlib-style.md                   # Matplotlib 参数、动态锚定、语义配色与 Visual QA 细则
│   └── agent-collaboration.md                # AI Agent 分阶段协作与交付规范
└── examples/                                 # 5 个可独立运行的合成数据示范脚本
    ├── data_processing_example.py            # 示例 A：科研数据预处理
    ├── xgboost_example.py                    # 示例 B：XGBoost 机器学习建模
    ├── counterfactual_analysis_example.py    # 示例 C：气象反事实分析
    ├── timeseries_plot_example.py            # 示例 D：科研时序图（反事实百分位带）
    └── semantic_multipanel_example.py        # 示例 E：双子图语义配色与动态公式锚定（v0.2.2）
```

## 6. 快速安装与使用

本 Skill 采用标准 `SKILL.md`（YAML frontmatter + Markdown）与 `references/` 按需加载结构，不绑定专有 API。

### 安装到支持 Agent Skills 的平台

```bash
# 克隆仓库到你的本地 Skills 目录（以 ~/.agents/skills/ 为例）
git clone https://github.com/LY2260879/scientific-python-style.git ~/.agents/skills/scientific-python-style
```

| 平台 / 环境 | 安装方式 | 兼容性状态 |
| :--- | :--- | :--- |
| Antigravity | 放入 `~/.agents/skills/scientific-python-style` 或项目 `.agents/skills/` | 结构与触发规范已实测 |
| Claude Code | 复制/链接至对应 skills 目录 | 采用标准 `SKILL.md` 结构（按需自行测试） |
| Codex | 复制/链接至对应 skills 目录 | 采用标准 `SKILL.md` 结构（按需自行测试） |

### 示例触发提示词

- “按 `scientific-python-style` 帮我写一段读取多站点 PM₂.₅ 小时数据并对齐气象字段的 Spyder 脚本。”
- “帮我优化这段 Matplotlib 双子图代码：区分全年和冷季，给 Q50 和 Q95 做语义配色，动态锚定回归斜率并检查渲染效果。”
- “只给代码别运行，按我的科研绘图风格画一张带 P05-P95 百分位阴影的时序对比图。”

## 7. 示例脚本运行说明

`examples/` 中的 5 个脚本均使用**合成测试数据**，在命令行或 Spyder 中均可直接运行：

```powershell
python examples/data_processing_example.py
python examples/xgboost_example.py
python examples/counterfactual_analysis_example.py
python examples/timeseries_plot_example.py
python examples/semantic_multipanel_example.py
```

参考验证环境：Python `3.9.13`（Windows 64-bit），主要依赖 `numpy`、`pandas`、`matplotlib`、`scikit-learn`、`xgboost`、`openpyxl`。非交互命令行运行绘图示例时，可提前设置环境变量 `MPLBACKEND=Agg`。

## 8. 许可与数据边界

- 本项目采用 [MIT License](LICENSE) 开源许可。
- 本仓库仅包含规范文档、合成数据示例与合成对比图，**不包含任何真实科研数据或未发表研究结果**。
