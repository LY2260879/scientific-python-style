# -*- coding: utf-8 -*-
"""
示例 C：气象反事实分析（合成测试数据）
演示内容：历史时间窗口构建、固定非气象变量与重抽样气象变量拼接、
逐组预测、缺失值显式处理、严格时间索引对齐及分位数汇总（Mean / P05 / P25 / P75 / P95）。

运行前提说明：
- 在真实 Spyder 科研流程中，若内存中已存在训练好的 `model_dict[f'{city}_XGBoost_model']`
  与原始数据表，应直接复用而无需重复训练。
- 为保证本示例可独立运行，脚本前半部分使用合成数据训练一个演示用模型，结果仅供代码逻辑验证。
"""

import numpy as np
import pandas as pd
from xgboost import XGBRegressor

# ---------------> 合成多年数据与演示模型准备（仅用于独立运行） ---------------------------
rng = np.random.default_rng(42)
city = 'Tianjin'
dates_all = pd.date_range(start='2019-01-01', end='2023-03-01', freq='D')
n_all = len(dates_all)

df_all = pd.DataFrame({
    'Temp': 12.5 + 14.0 * np.sin(2 * np.pi * (dates_all.dayofyear - 105) / 365.25) + rng.normal(0, 3.2, n_all),
    'RH': np.clip(55.0 + 14.0 * np.sin(2 * np.pi * (dates_all.dayofyear - 140) / 365.25) + rng.normal(0, 12.0, n_all), 15.0, 95.0),
    'WS': np.clip(rng.gamma(shape=3.0, scale=1.0, size=n_all), 0.3, 12.0),
    'BLH': np.clip(650.0 + 260.0 * np.sin(2 * np.pi * (dates_all.dayofyear - 100) / 365.25) + rng.normal(0, 110.0, n_all), 150.0, 2000.0),
    'DOY': dates_all.dayofyear.values,
    'DOW': dates_all.dayofweek.values,
    'trend_idx': np.arange(n_all, dtype=float) / 365.25
}, index=dates_all)
df_all.index.name = 'date'

# 合成 PM2.5 观测值，并在目标时段外人为注入 1 条气象缺失以演示缺失值显式检查
df_all['PM2.5'] = (55.0 - 1.0 * df_all['Temp'] + 0.40 * df_all['RH'] - 4.8 * df_all['WS'] - 0.02 * df_all['BLH'] - 2.5 * df_all['trend_idx'] + rng.normal(0, 5.5, n_all)).clip(5.0, None)
df_all.loc['2021-01-20', 'RH'] = np.nan
df_all_copy = df_all.copy()

met_cols = ['Temp', 'RH', 'WS', 'BLH']
fixed_cols = ['DOY', 'DOW', 'trend_idx']
feature_cols = met_cols + fixed_cols
target_col = 'PM2.5'

# 仅使用无缺失样本训练演示模型（显式展示，不暗中插值）
df_train_valid = df_all_copy.dropna(subset=feature_cols + [target_col]).copy()
model_dict = {}
model_key = f'{city}_XGBoost_model'
model_dict[model_key] = XGBRegressor(n_estimators=150, max_depth=5, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8, random_state=42, n_jobs=1)
model_dict[model_key].fit(df_train_valid[feature_cols], df_train_valid[target_col])

# ---------------> 反事实分析核心参数设置 ---------------------------
target_start = '2023-01-15'
target_end = '2023-02-05'
hist_years = [2019, 2020, 2021, 2022]
window_half_days = 7  # 历史气象采样窗口：目标日期的 DOY ± 7 天

df_target = df_all_copy.loc[target_start:target_end].copy()
target_index = df_target.index
df_hist_pool = df_all_copy.loc[df_all_copy.index.year.isin(hist_years)].copy()

# ---------------> 历史时间窗口构建与逐组反事实预测 ---------------------------
# 逐个历史年份 × 窗口偏移量构建情景组，保留每次预测的完整时间序列
cf_pred_dict = {}
skipped_missing_rows = 0

for hist_year in hist_years:
    for day_offset in range(-window_half_days, window_half_days + 1):
        scenario_name = f'Y{hist_year}_D{day_offset:+03d}'
        # 为目标期每一天匹配对应历史年份的偏移日期
        sampled_dates = target_index.map(lambda d: d.replace(year=hist_year) + pd.Timedelta(days=day_offset))
        met_sampled = df_hist_pool.reindex(sampled_dates)[met_cols].copy()
        met_sampled.index = target_index  # 显式对齐到目标研究期时间索引

        # 拼接目标期固定变量与重抽样气象变量，并强制按训练特征顺序重排
        X_cf = pd.concat([met_sampled, df_target[fixed_cols]], axis=1)[feature_cols]
        assert X_cf.index.equals(target_index), f'{scenario_name} 时间索引未对齐！'
        assert list(X_cf.columns) == feature_cols, f'{scenario_name} 特征列顺序与模型训练不一致！'

        # 显式处理气象缺失行：缺失行输出 NaN，不擅自插值掩盖缺测
        valid_mask = X_cf.notna().all(axis=1)
        skipped_missing_rows += int((~valid_mask).sum())
        pred_series = pd.Series(np.nan, index=target_index, dtype=float)
        if valid_mask.any():
            pred_series.loc[valid_mask] = model_dict[model_key].predict(X_cf.loc[valid_mask])
        cf_pred_dict[scenario_name] = pred_series

cf_pred_df = pd.DataFrame(cf_pred_dict, index=target_index)

# ---------------> 反事实统计汇总与结果检查 ---------------------------
PM25_CF_summary = pd.DataFrame(index=target_index)
PM25_CF_summary['PM2.5_Obs'] = df_target[target_col]
PM25_CF_summary['Mean'] = cf_pred_df.mean(axis=1, skipna=True)
PM25_CF_summary['P05'] = cf_pred_df.quantile(0.05, axis=1)
PM25_CF_summary['P25'] = cf_pred_df.quantile(0.25, axis=1)
PM25_CF_summary['P75'] = cf_pred_df.quantile(0.75, axis=1)
PM25_CF_summary['P95'] = cf_pred_df.quantile(0.95, axis=1)
PM25_CF_summary['Valid_N'] = cf_pred_df.notna().sum(axis=1)

print('反事实情景矩阵维度 (天数 × 情景组数):', cf_pred_df.shape)
print('因历史气象缺失而显式保留为 NaN 的预测条目数:', skipped_missing_rows)
print('PM25_CF_summary 维度:', PM25_CF_summary.shape)
print('\n前 5 天反事实汇总结果（注意：P05–P95 与 P25–P75 为重抽样百分位区间，非置信区间）:')
print(PM25_CF_summary.head(5).round(2))
