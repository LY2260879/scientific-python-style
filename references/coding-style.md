# 科研 Python 代码排版与 Spyder 组织规范

本参考文档适用于代码排版、变量命名、脚本分节、中间变量保留及封装粒度决策。

## 1. 横向紧凑、纵向简洁

在 Spyder 交互式分析中，过度的多行折行会显著拉长脚本、降低逐段阅读与选中执行效率。

- **默认偏好**：函数调用参数尽量放在同一行，不机械遵守 PEP 8 的 79 字符行长限制。
- **允许换行的情形**：嵌套数据结构、极长字典/列表定义、复杂布尔组合条件、多步链式筛选或超长参数列表确实影响可读性时，可按逻辑分组合理换行。

**推荐写法**：

```python
ax.plot(x, y_obs, color='#CC6677', linewidth=3.0, label='Observed', zorder=6)
dataset_sub = dataset.loc[start_date:end_date, ['PM2.5', 'Temp', 'RH', 'WS']].copy()
```

**避免写法**：

```python
# 不推荐：简单调用被机械拆成多行
ax.plot(
    x,
    y_obs,
    color='#CC6677',
    linewidth=3.0,
    label='Observed',
    zorder=6
)
```

## 2. 脚本组织与分节风格

按实际科研分析流程顺序组织脚本，**不要为了模板完整而添加无关空模块**。常见顺序：

1. 导入库（仅导入当前任务所需库）
2. 工作路径与核心参数设置
3. 数据读取与原始副本保留
4. 数据清洗、时间索引与特征构造
5. 模型训练 / 预测 / 反事实推演
6. 统计汇总与结果检查
7. 绘图与按需导出

分节注释可沿用用户熟悉的醒目分隔风格：

```python
# ---------------> 数据读取 ---------------------------
city = 'Tianjin'
dataset = pd.read_excel(r'.\Tianjin_data.xlsx')
dataset['date'] = pd.to_datetime(dataset['date'])
dataset_copy = dataset.copy()
```

## 3. 命名与注释规范

- **中文注释**：说明科研目的、物理含义、样本范围与关键假设；不写无信息量的逐行翻译式注释（如 `# 设置 x 为 1`）。
- **英文变量名**：准确表达科研对象与阶段状态，如 `dataset_copy`、`X_train`、`y_test_pred`、`PM25_CF_summary`。
- **沿用已有命名**：接续用户脚本时，严格沿用原有变量名与列名，不擅自重构或批量改名。
- **Spyder Variable Explorer 适配**：
  - 保留具有科学意义的中间变量，便于在 Variable Explorer 中直接双击查看。
  - **注意全大写命名陷阱**：Spyder 默认开启 `Exclude all-uppercase variables`，因此重要中间结果避免使用纯大写名称（如用 `pm25_summary` 或 `PM25_CF_summary` 替代 `PM25_SUMMARY`）。

## 4. 关键参数显式展示

以下科研关键参数应显式定义在代码明显位置，便于手动修改与复现实验：
- 研究对象与时间范围：`city`、`start_date`、`end_date`、`window_days`。
- 模型超参数与随机种子：`random_state`、`n_estimators`、`max_depth`、`learning_rate`。
- 绘图关键参数：`figsize`、`dpi`、颜色色号、`linewidth`、`alpha`、`zorder`。

## 5. 避免过度封装

- **默认顺序式脚本**：对于一次性或探索性科研分析，直接按顺序编写，避免把 5 行直观操作包装成多层类或工具函数。
- **适度封装边界**：仅当某段逻辑需要在多个城市、多年份、多情景中重复调用且内部步骤较复杂时，才提取为简洁函数，并仍保留清晰的输入/输出中间变量。
- **不引入无关工程复杂度**：不擅自引入 CLI 参数解析（`argparse`）、日志框架、配置管理类或抽象基类。
