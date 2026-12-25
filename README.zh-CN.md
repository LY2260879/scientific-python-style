# <picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/logo.svg"><img src="assets/logo.svg" width="48" height="48" align="absmiddle" alt="Scientific Python Style logo"></picture> Scientific Python Style

[English](README.md) · 简体中文 · [![Version](https://img.shields.io/badge/version-v0.2.2-24649E.svg)](CHANGELOG.md) [![License: MIT](https://img.shields.io/badge/License-MIT-36966B.svg)](LICENSE)

**一套面向真实科研 Python 工作流（尤其是 Spyder 交互式分析）与出版级 Matplotlib 绘图的 AI Agent Skill。** 覆盖数据处理、机器学习建模（XGBoost / scikit-learn / SHAP）、气象反事实分析、语义驱动配色（Semantic Color Mapping）及渲染后视觉质量检查（Post-render Visual QA）。

[设计理念](#设计理念) · [工作原理](#工作原理how-it-works) · [核心能力](#项目定位与核心能力) · [目录结构](#目录结构) · [安装与使用](#安装与使用) · [示例脚本](#示例脚本) · [版本记录](CHANGELOG.md)

## 设计理念

> **科学含义优先，视觉语义其次，版面美学再次，最终通过实际渲染进行质量验证。**

## 工作原理（How It Works）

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

## 项目定位与核心能力

本项目**不是**通用软件工程规范，也**不是**机械式的 PEP 8 格式化指南，而是一套**观点鲜明（Opinionated）的科研实战 Skill**。欢迎各学科科研人员 Fork 后按需替换默认字体变量（如 Times New Roman、`my_font1`-`my_font4`）与推荐语义色板。

- **Spyder 友好的科研代码**：函数参数横向紧凑单行直写，顺序式可交互脚本，保留有科学意义的中间变量方便在 Variable Explorer 中检查，坚持最小必要参数抽离，拒绝过度封装与黑盒类。
- **科研数据与建模严谨性**：保护原始数据副本，严禁擅自插值/删异常值/平滑/截断；严格校验时间索引对齐与特征列顺序；严格区分百分位区间（`P05-P95`）与置信区间，以及统计归因与因果推断。
- **Semantic Color Mapping（语义驱动的科学配色）**：内置时间/季节（全年 `#252525`、冷季 `#24649E`、暖季 `#B31C36`、春季 `#36966B`、秋季 `#C28A36`）、统计/污染状态（`Q50` / `Q95` / 总体趋势 / 辅助参考线）及变化方向三组基础色板，并遵守三大约束：
  1. 物理意义优先而非机械套色（例如 PM₂.₅ 下降 vs 边界层高度下降）；
  2. 同一视觉通道优先编码一个主要语义维度（避免维度冲突）；
  3. 色觉友好与黑白印刷兼容（配合线型/标记/纹理，按数据类型选用定性/顺序/发散/循环色板）。
- **显式布局与动态标注锚定**：按标题字号分级设置 `ax.set_title(..., pad=...)`（`6-14 pt`），常规连续轴首尾主刻度留出 `15%-30%` 步长空隙（概率/百分比/归一化等明确物理边界 `0`/`1`/`100%` 例外）；曲线趋势公式采用 `ax.annotate(..., xycoords='data', textcoords='offset points')` 动态锚定拟合线并按需基于显示坐标计算倾角。
- **统一字体符号体系与出版级输出**：协同配置 `FontProperties`、`MathText` 与原生 Unicode 字符（如 `PM$_{2.5}$ (μg/m³)`）；普通连字符统一半角 `-`，保留 `axes.unicode_minus=True`（负刻度 `−`）与零刻度 `'0'`；支持 `600 dpi` PNG 与可编辑矢量 `PDF`/`SVG`（`pdf.fonttype=42`、`svg.fonttype='none'`）。
- **资源保护与 Post-render Visual QA（7 项核心视觉复核）**：常规任务默认零执行、零残留纯代码交付；允许或要求渲染复核时，实际读取生成的 PNG 检查标题拥挤度、元素碰撞、标注归属、子图间距、语义色一致性、字体/符号渲染与导出裁切，调整后及时清理临时文件。

## 目录结构

```text
scientific-python-style/
├── SKILL.md                                  # 核心入口（YAML frontmatter + 规范分级 + 按需加载路由）
├── README.md                                 # 英文默认文档
├── README.zh-CN.md                           # 简体中文文档
├── CHANGELOG.md                              # 版本变更记录（当前 v0.2.2）
├── LICENSE                                   # MIT 开源许可证
├── .gitignore                                # Git 忽略规则
├── assets/
│   ├── logo.svg                              # 主标：纯平红蓝透明矢量版（#24649E & #B31C36）
│   ├── logo-dark.svg                         # 深色模式适配：圆角暖米白徽章矢量版
│   ├── logo.png                              # 512x512 透明高清 PNG
│   ├── logo-mono-black.svg                   # 单色深黑矢量版
│   └── logo-mono-white.svg                   # 单色纯白矢量版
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

## 安装与使用

采用标准 `SKILL.md`（YAML frontmatter + Markdown）与相对路径 `references/` 结构，不绑定专有 API。

```bash
git clone https://github.com/LY2260879/scientific-python-style.git ~/.agents/skills/scientific-python-style
```

| 平台 / 环境 | 安装方式 | 兼容性状态 |
| :--- | :--- | :--- |
| Antigravity | 放入 `~/.agents/skills/scientific-python-style` 或项目 `.agents/skills/` | 结构与触发规范已实测 |
| Claude Code | 复制/链接至对应 skills 目录 | 标准 `SKILL.md` 格式（未在本机实测） |
| Codex | 复制/链接至对应 skills 目录 | 标准 `SKILL.md` 格式（未在本机实测） |

示例触发提示词：

- “按 `scientific-python-style` 帮我写一段读取多站点 PM₂.₅ 小时数据并对齐气象字段的 Spyder 脚本。”
- “帮我优化这段 Matplotlib 双子图代码：区分全年和冷季，给 Q50 和 Q95 做语义配色，动态锚定回归斜率并检查渲染效果。”
- “只给代码别运行，按我的科研绘图风格画一张带 P05-P95 百分位阴影的时序对比图。”

## 示例脚本

`examples/` 中的 5 个脚本均使用 **100% 合成测试数据**，可在 Spyder 或命令行直接运行：

```powershell
python examples/data_processing_example.py
python examples/xgboost_example.py
python examples/counterfactual_analysis_example.py
python examples/timeseries_plot_example.py
python examples/semantic_multipanel_example.py
```

参考验证环境：Python `3.9.13`（Windows 64-bit），主要依赖 `numpy`、`pandas`、`matplotlib`、`scikit-learn`、`xgboost`、`openpyxl`。非交互命令行运行绘图示例时，可提前设置 `MPLBACKEND=Agg`。

## 许可与数据边界

- 本项目采用 [MIT License](LICENSE) 开源许可。
- 仅包含规范文档、合成数据示例与徽标资源，**不包含任何真实科研数据或未发表研究结果**。
- 独立的开源社区项目，与 Python Software Foundation（PSF）无隶属或官方背书关系。
