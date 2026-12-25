# 科研数据处理规范（pandas / NumPy）

本参考文档适用于 Excel/CSV 读取、时间序列索引管理、缺失值检查、DataFrame 拼接与数据质量校验。

## 1. 数据读取与原始副本保护

- 常用库以 `pandas`、`NumPy` 为核心，按需读取 Excel（`pd.read_excel`）或 CSV（`pd.read_csv`）。
- 读取后立即保留原始数据副本（如 `dataset_copy = dataset.copy()`），后续所有清洗、重索引、筛选均在副本或衍生表上进行。
- **强制要求**：未经明确许可，不得覆盖或原地修改用户磁盘上的原始数据文件。

```python
# ---------------> 数据读取与原始副本保留 ---------------------------
dataset = pd.read_excel(r'.\Tianjin_data.xlsx')
dataset['date'] = pd.to_datetime(dataset['date'])
dataset_copy = dataset.copy()
```

## 2. 时间索引设置与连续性检查

处理时间序列数据时，应显式完成以下检查：

1. **类型转换与排序**：将时间列转为 `datetime64`，设为 `DatetimeIndex` 并按时间升序排列。
2. **重复时间检查**：检查 `index.duplicated().sum()`，发现重复时间戳时先报告原因与样例，不擅自直接丢弃。
3. **时间连续性检查**：依据目标频率构建完整参考时间轴 `full_time_index`，比对缺失的时间点数量与具体日期（日尺度用 `'D'`；小时尺度注意 pandas 1.4.x 使用 `'H'` 而 pandas 2.2+ 弃用 `'H'`，如需跨版本兼容建议写 `freq=pd.offsets.Hour(1)`）。

```python
# ---------------> 时间索引与连续性检查 ---------------------------
df = dataset_copy.set_index('date').sort_index()
dup_count = df.index.duplicated().sum()
full_time_index = pd.date_range(start=df.index.min(), end=df.index.max(), freq='D')
missing_dates = full_time_index.difference(df.index)
print('数据维度:', df.shape, '| 重复时间数:', dup_count, '| 缺失时间点数:', len(missing_dates))
```

## 3. 区分缺失时间与缺失变量（关键原则）

科研数据中必须严格区分两种缺失：
- **缺失时间（Missing Timestamps）**：整条时间记录不在索引中。可通过 `df.reindex(full_time_index)` 显式暴露为整行 `NaN`，避免绘图连线跨过缺口或窗口偏移错位。
- **缺失变量（Missing Values in Variables）**：时间戳存在，但部分观测列（如 `PM2.5`、`RH`）为 `NaN`。

### 缺失值与异常值处理边界（强制要求）
- **不得擅自**对缺失值进行线性/样条插值、均值/中位数填充、前向填充或设定缺失率阈值删除样本。
- **不得擅自**删除异常值或对观测序列做滑动平均/平滑处理。
- 正确做法：先完整统计并打印各列缺失数与缺失比例、极值与分位数，由用户依据具体研究设计决定处理策略；用户当前任务的明确要求始终优先于本 Skill 默认偏好。

## 4. DataFrame 拼接与索引对齐

- 按时间索引拼接多张表时，显式使用 `pd.concat(..., axis=1)` 或 `join`/`merge`，并核查拼接前后索引一致性。
- **禁止**在未核验索引顺序与长度一致的情况下，用 `.values` 进行盲目位置赋值来掩盖错位。
- 关键步骤使用断言或打印校验：

```python
# 确认拼接前索引完全一致
assert df_met.index.equals(df_pollutant.index), '气象与污染物数据时间索引不一致！'
df_merged = pd.concat([df_pollutant, df_met], axis=1)
```

## 5. 中间变量与结果检查清单

在每个数据处理阶段结束时，保留有科学意义的中间表（如 `df_raw_indexed`、`df_reindexed`、`df_clean`），并用简洁 `print()` 输出：
- `df.shape` 与起止时间 `df.index.min()`、`df.index.max()`
- `df.head(3)` 与 `df.tail(3)`
- `df.isna().sum()` 各变量缺失数量
- `df.describe().T[['count', 'mean', 'std', 'min', '50%', 'max']]` 核心统计量
