# <picture><source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/logo.svg"><img src="assets/logo.svg" width="48" height="48" align="absmiddle" alt="Scientific Python Style logo"></picture> Scientific Python Style

English · [简体中文](README.zh-CN.md) · [![Version](https://img.shields.io/badge/version-v0.2.2-24649E.svg)](CHANGELOG.md) [![License: MIT](https://img.shields.io/badge/License-MIT-36966B.svg)](LICENSE)

**An opinionated AI Agent Skill for real-world scientific Python workflows (especially Spyder) and publication-ready Matplotlib figures.** Covers data processing, machine learning (XGBoost / scikit-learn / SHAP), meteorological counterfactual analysis, Semantic Color Mapping, and Post-render Visual QA.

[Design Philosophy](#design-philosophy) · [How It Works](#how-it-works) · [Capabilities](#project-positioning--key-capabilities) · [Structure](#repository-structure) · [Install](#installation--usage) · [Examples](#examples) · [Release notes](CHANGELOG.md)

## Design Philosophy

> **Scientific meaning first, visual semantics second, layout aesthetics third, and final verification through actual rendering.**

## How It Works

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

## Project Positioning & Key Capabilities

This project is **not** a generic software engineering style guide or a rigid PEP 8 formatter. It is an **opinionated, field-tested research workflow Skill** built to keep AI-generated Python scripts readable in Spyder and figures ready for publication. You are welcome to fork it and customize the default font setup (`Times New Roman`, `my_font1`-`my_font4`) or semantic color palette for your own discipline.

- **Spyder-friendly scientific code**: Compact single-line function calls, sequential runnable scripts, meaningful intermediate variables for Variable Explorer, explicit scientific parameters, and minimal necessary extraction (no black-box wrapper classes).
- **Data & modeling rigor**: Protects raw data copies, forbids unrequested interpolation/outlier removal/smoothing/truncation, verifies time-index alignment and feature column order, and distinguishes percentile ranges (`P05-P95`) from confidence intervals.
- **Semantic Color Mapping**: Recommended base palettes for time/season (Annual `#252525`, Cold `#24649E`, Warm `#B31C36`, Spring `#36966B`, Autumn `#C28A36`), statistical state (`Q50` / `Q95` / trend / reference), and anomaly direction—governed by three rules:
  1. Physical meaning over mechanical rules (e.g., declining PM₂.₅ vs. declining boundary-layer height);
  2. One visual channel encodes one primary semantic dimension (avoiding dimension conflicts);
  3. Colorblind-friendly and grayscale-print compatibility (pairing lines/markers/hatches and choosing Qualitative / Sequential / Diverging / Cyclic palettes by data type).
- **Explicit layout & dynamic annotation anchoring**: Scales `ax.set_title(..., pad=...)` by font size (`6-14 pt`), keeps non-endpoint axis padding (`15%-30%` of major tick step) while respecting true physical boundaries (`0`/`1`/`100%`), and anchors curve equations via `ax.annotate(..., xycoords='data', textcoords='offset points')` (with display-transform slope angles when rotating on nonlinear axes).
- **Unified typography & publication export**: Coordinates `FontProperties`, `MathText`, and native Unicode glyphs (`PM$_{2.5}$ (μg/m³)`); enforces ASCII hyphens (`-`), `axes.unicode_minus=True` (`−`), and clean `'0'` ticks; supports `600 dpi` PNG and editable vector `PDF`/`SVG` (`pdf.fonttype=42`, `svg.fonttype='none'`).
- **Resource-aware delivery & Post-render Visual QA**: Defaults to clean code with zero temp files for routine plots. When rendering is allowed or requested on complex figures, inspects the actual rendered PNG across 7 core checks (title crowding, collisions, label ownership, subplot spacing, semantic color consistency, font/math rendering, and export clipping), adjusts parameters, and cleans up temporary artifacts.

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

Built on the standard `SKILL.md` (YAML frontmatter + Markdown) and relative `references/` layout—no proprietary APIs required.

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
- Contains only guidelines, synthetic examples, and assets—**no real research data or unpublished results**.
- Independent open-source community project; not affiliated with or endorsed by the Python Software Foundation (PSF).
