# <picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/logo.svg"><img src="assets/logo.svg" width="48" height="48" align="absmiddle" alt="Scientific Python Style logo"></picture> Scientific Python Style

English · [简体中文](README.zh-CN.md) · [![Version](https://img.shields.io/badge/version-v0.2.2-24649E.svg)](CHANGELOG.md) [![License: MIT](https://img.shields.io/badge/License-MIT-36966B.svg)](LICENSE)

**Agent Skill for rigorous scientific Python workflows and publication-ready plotting, featuring Semantic Color Mapping, unified typography, explicit layout control, and Post-render Visual QA.** Keeps research code compact, explicit, and easy to modify while ensuring figures meet publication standards.

[Design Philosophy](#design-philosophy) · [How It Works](#how-it-works) · [Capabilities](#project-positioning--key-capabilities) · [Structure](#repository-structure) · [Install](#installation--usage) · [Examples](#examples) · [Release notes](CHANGELOG.md)

## Design Philosophy

> **Scientific meaning first, visual semantics second, layout aesthetics third, and final verification through actual rendering.**

## How It Works

```mermaid
flowchart LR
    A["Request & Data"] --> B["Scientific Rigor & Explicit Code"]
    B --> T["Typography & Symbols"]
    B --> S["Semantic Colors"]
    B --> L["Layout & Dynamic Anchors"]
    T --> G["Delivery Gate"]
    S --> G
    L --> G
    G -- "Code-only" --> D1["Clean Editable Script"]
    G -- "Visual QA" --> V1["Render & 7-Check QA"]
    V1 -. "Refine" .-> G
    V1 -- "Pass" --> D2["600 DPI PNG / PDF & SVG"]
```

## Project Positioning & Key Capabilities

This project is **not** a generic software engineering style guide or a rigid PEP 8 formatter. Its core focus is **rigorous scientific Python workflows and publication-ready plotting**, supported by compact, readable scientific code conventions for interactive environments (Spyder, Jupyter, VS Code) and optional data/modeling modules. You are welcome to fork it and customize the default font setup (`Times New Roman`, `my_font1`-`my_font4`) or semantic color palette for your own discipline.

- **Explicit & Editable Parameters (easy secondary editing)**: Every plotting parameter (font size, color, linewidth, `pad`, `labelpad`, limits, ticks, margins) is written explicitly in compact single-line calls with minimal necessary extraction and zero black-box wrappers. X and Y axes are controlled independently (never relying solely on global `rcParams` font size), keeping `tick_params(pad)`, `labelpad`, and `set_title(pad)` strictly distinct.
- **Scientific Rigor & Physical Boundary Protection**: Protects raw data copies, forbids unrequested interpolation, outlier removal, smoothing, or axis truncation; strictly distinguishes percentile ranges (`P05-P95`) from confidence intervals; respects exact physical boundaries (`0`, `1`, `100%`) as valid axis endpoints.
- **Unified Typography & Scientific Symbols**: Coordinates `FontProperties`, `MathText`, and native Unicode glyphs (`PM$_{2.5}$ (μg/m³)`). Configures `mathtext.fontset='custom'` before creating `FontProperties(..., math_fontfamily='custom')` to prevent first-run DejaVu Sans fallback; enforces ASCII hyphens (`-`), `axes.unicode_minus=True` (`−`), clean `'0'` ticks, and font copying when sizing legends independently via `prop`.
- **Semantic Color Mapping**: Recommended base palettes for time/season (Annual `#252525`, Cold `#24649E`, Warm `#B31C36`, Spring `#36966B`, Autumn `#C28A36`), statistical state (`Q50` / `Q95` / trend / reference), and anomaly direction, governed by three rules:
  1. Physical meaning over mechanical rules (e.g., declining PM₂.₅ vs. declining boundary-layer height);
  2. One visual channel encodes one primary semantic dimension (avoiding dimension conflicts);
  3. Colorblind-friendly and grayscale-print compatibility (pairing lines/markers/hatches and choosing Qualitative / Sequential / Diverging / Cyclic palettes by data type).
- **Spatial Layout, Legend Avoidance & Dynamic Anchoring**: Scales `ax.set_title(..., pad=...)` by font size (`6-14 pt`), keeps non-endpoint axis padding (`15%-30%` of major tick step) on standard continuous axes, prioritizes in-axes legend placement avoiding data and panel labels, tunes `labelspacing` and `wspace` (skipping forced `wspace` under `constrained_layout`), and anchors curve equations via `ax.annotate(..., xycoords='data', textcoords='offset points')` (with display-transform slope angles when rotating on nonlinear axes).
- **Publication Export & Post-render Visual QA**: Targets `150 dpi` preview, `600 dpi` PNG (optional LZW `TIFF`), and editable vector `PDF`/`SVG` (`pdf.fonttype=42`, `svg.fonttype='none'`). Routine single plots deliver clean code with zero temp files; when rendering is allowed or requested on complex figures, inspects the actual rendered PNG across 7 core checks (title crowding, collisions, label ownership, subplot spacing, semantic color consistency, font/math rendering, and export clipping), adjusts parameters, and cleans up temporary artifacts.
- **Optional Supporting Modules**: Includes on-demand reference guides for compact, inspectable scientific data processing, alignment verification, and modeling scripts in interactive environments (Spyder, Jupyter, VS Code).

## Repository Structure

```text
scientific-python-style/
├── SKILL.md                                  # Core entry point (YAML frontmatter + rules + progressive loader)
├── README.md                                 # Default English documentation
├── README.zh-CN.md                           # Simplified Chinese documentation
├── CHANGELOG.md                              # Version history (current: v0.2.2)
├── LICENSE                                   # MIT License
├── .gitignore                                # Git ignore rules
├── assets/
│   ├── logo.svg                              # Primary flat vector logo (#24649E & #B31C36, transparent)
│   ├── logo-dark.svg                         # Dark-mode rounded cream badge vector logo
│   ├── logo.png                              # 512x512 transparent high-res PNG
│   ├── logo-mono-black.svg                   # Monochrome dark vector variant
│   └── logo-mono-white.svg                   # Monochrome white vector variant
├── references/                               # On-demand reference guides
│   ├── coding-style.md                       # Compact formatting, naming, and Spyder habits
│   ├── data-processing.md                    # pandas/NumPy alignment and missing-data checks
│   ├── machine-learning.md                   # sklearn/XGBoost/SHAP and leakage checks
│   ├── matplotlib-style.md                   # Layout, dynamic anchoring, semantic palette & Visual QA
│   └── agent-collaboration.md                # Staged interactive delivery guidelines
└── examples/                                 # 5 standalone synthetic-data scripts
    ├── data_processing_example.py            # Example A: Data preprocessing
    ├── xgboost_example.py                    # Example B: XGBoost modeling
    ├── counterfactual_analysis_example.py    # Example C: Meteorological counterfactual analysis
    ├── timeseries_plot_example.py            # Example D: Time-series percentile plot
    └── semantic_multipanel_example.py        # Example E: Multi-panel semantic colors & dynamic anchors
```

## Installation & Usage

Built on the standard `SKILL.md` (YAML frontmatter + Markdown) and relative `references/` layout, with no proprietary APIs required.

```bash
git clone https://github.com/LY2260879/scientific-python-style.git ~/.agents/skills/scientific-python-style
```

| Platform | Installation | Status |
| :--- | :--- | :--- |
| Antigravity | Place in `~/.agents/skills/scientific-python-style` or `<project>/.agents/skills/` | Structure & loading verified |
| Claude Code | Copy or symlink into your skills directory | Standard `SKILL.md` format (untested here) |
| Codex | Copy or symlink into your skills directory | Standard `SKILL.md` format (untested here) |

Example prompts:

- "Using `scientific-python-style`, write a Spyder script to load multi-station hourly PM₂.₅ data and align meteorological features."
- "Refactor this two-panel Matplotlib figure with semantic colors for Q50/Q95, proper title padding, dynamic `offset points` slope labels, and inspect the rendered PNG."
- "Code only (do not run): plot a time series with P05-P95 and P25-P75 percentile bands following `scientific-python-style`."

## Examples

All 5 scripts in `examples/` use **100% synthetic data** and run standalone in Spyder or a terminal:

```bash
python examples/data_processing_example.py
python examples/xgboost_example.py
python examples/counterfactual_analysis_example.py
python examples/timeseries_plot_example.py
python examples/semantic_multipanel_example.py
```

Reference environment: Python `3.9.13` (Windows 64-bit) with `numpy`, `pandas`, `matplotlib`, `scikit-learn`, `xgboost`, and `openpyxl`. For headless terminal execution of plotting scripts, set `MPLBACKEND=Agg`.

## License & Data Boundary

- Released under the [MIT License](LICENSE).
- Contains only guidelines, synthetic examples, and assets, with **no real research data or unpublished results**.
- Independent open-source community project; not affiliated with or endorsed by the Python Software Foundation (PSF).

## Star History

<a href="https://www.star-history.com/#LY2260879/scientific-python-style&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=LY2260879/scientific-python-style&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=LY2260879/scientific-python-style&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=LY2260879/scientific-python-style&type=Date" />
 </picture>
</a>
