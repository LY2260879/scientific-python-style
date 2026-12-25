# -*- coding: utf-8 -*-
"""
示例 A：科研数据预处理（合成测试数据）
演示内容：Excel 数据读取、原始数据副本保留、时间索引设置与排序、
时间连续性检查、区分缺失时间与缺失变量、多表索引对齐拼接及结果验证。

注意：本脚本使用随机生成的合成数据，仅用于演示代码风格与校验流程，
不代表任何真实城市观测结果；示例中的缺失值仅做统计展示，不擅自插值或删除。
"""

import io
import numpy as np
import pandas as pd

# ---------------> 合成测试数据构造（仅用于独立运行演示） ---------------------------
rng = np.random.default_rng(42)
city = 'Tianjin'
raw_dates = pd.date_range(start='2023-01-01', end='2023-01-31', freq='D')

# 构造合成污染物表：刻意移除 2 天（模拟缺失时间）并在若干天置为 NaN（模拟缺失变量）
pollutant_dates = raw_dates.delete([5, 18])
synthetic_pollutant = pd.DataFrame({
    'date': pollutant_dates.strftime('%Y-%m-%d'),
    'PM2.5': np.round(rng.normal(loc=58.0, scale=18.0, size=len(pollutant_dates)).clip(5.0, None), 2),
    'NO2': np.round(rng.normal(loc=42.0, scale=10.0, size=len(pollutant_dates)).clip(3.0, None), 2)
})
synthetic_pollutant.loc[[3, 12], 'PM2.5'] = np.nan
synthetic_pollutant.loc[[7], 'NO2'] = np.nan
synthetic_pollutant = synthetic_pollutant.sample(frac=1.0, random_state=42).reset_index(drop=True)  # 打乱顺序以演示排序

# 构造合成气象表（完整 31 天，包含少量变量缺失）
synthetic_met = pd.DataFrame({
    'date': raw_dates,
    'Temp': np.round(rng.normal(loc=-1.5, scale=3.2, size=len(raw_dates)), 2),
    'RH': np.round(rng.uniform(25.0, 85.0, size=len(raw_dates)), 1),
    'WS': np.round(rng.uniform(0.8, 6.5, size=len(raw_dates)), 2)
})
synthetic_met.loc[[10], 'RH'] = np.nan

# 将合成表写入内存 Excel 缓冲，模拟真实科研中的 pd.read_excel 读取流程（不在磁盘残留临时文件）
excel_buffer = io.BytesIO()
synthetic_pollutant.to_excel(excel_buffer, index=False)
excel_buffer.seek(0)

# ---------------> 数据读取与原始副本保留 ---------------------------
dataset = pd.read_excel(excel_buffer)
dataset['date'] = pd.to_datetime(dataset['date'])
dataset_copy = dataset.copy()  # 保留原始读取副本，后续不在原表上直接修改

# ---------------> 时间索引设置、排序与连续性检查 ---------------------------
df_pollutant = dataset_copy.set_index('date').sort_index()
dup_count = int(df_pollutant.index.duplicated().sum())
full_time_index = pd.date_range(start=df_pollutant.index.min(), end=df_pollutant.index.max(), freq='D')
missing_dates = full_time_index.difference(df_pollutant.index)

print(f'[{city}] 原始污染物数据维度:', df_pollutant.shape)
print('时间起止:', df_pollutant.index.min().strftime('%Y-%m-%d'), '至', df_pollutant.index.max().strftime('%Y-%m-%d'))
print('重复时间戳数量:', dup_count)
print('缺失时间点数量:', len(missing_dates), '| 具体日期:', [d.strftime('%Y-%m-%d') for d in missing_dates])

# ---------------> 区分缺失时间与缺失变量 ---------------------------
# 1) 在原始时间戳上的缺失变量统计（仅反映已有日期中的观测缺测）
var_missing_before = df_pollutant.isna().sum()

# 2) 按完整日时间轴 reindex，使缺失时间显式暴露为整行 NaN（不做擅自插值）
df_pollutant_full = df_pollutant.reindex(full_time_index)
df_pollutant_full.index.name = 'date'
var_missing_after = df_pollutant_full.isna().sum()

missing_report = pd.DataFrame({'缺失变量_原索引': var_missing_before, '总缺失_含缺失时间': var_missing_after})
print('\n缺失情况区分检查表:')
print(missing_report)

# ---------------> 多表拼接与时间索引对齐校验 ---------------------------
df_met = synthetic_met.copy().set_index('date').sort_index()
df_met_full = df_met.reindex(full_time_index)
assert df_pollutant_full.index.equals(df_met_full.index), '污染物表与气象表时间索引未对齐！'
df_merged = pd.concat([df_pollutant_full, df_met_full], axis=1)

# ---------------> 最终维度与核心统计量检查 ---------------------------
print('\n合并后数据维度:', df_merged.shape)
print('\n前 3 行预览:')
print(df_merged.head(3))
print('\n后 3 行预览:')
print(df_merged.tail(3))
print('\n各变量缺失统计:')
print(df_merged.isna().sum())
print('\n核心统计摘要:')
print(df_merged.describe().T[['count', 'mean', 'std', 'min', '50%', 'max']].round(2))
