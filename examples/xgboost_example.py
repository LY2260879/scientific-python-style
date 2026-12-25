# -*- coding: utf-8 -*-
"""
示例 B：XGBoost 机器学习建模（合成测试数据）
演示内容：特征与目标明确分离、显式模型参数与随机种子、复用模型字典
model_dict[f'{city}_XGBoost_model']、不默认保存模型文件、保留中间预测变量与评估指标。

注意：
1. 本脚本使用合成数据，仅用于演示建模规范与代码风格。
2. 示例中采用按时间顺序划分训练/测试集以展示防时间泄露的常见思路；
   具体研究应按实际科学问题选择划分策略，不得将单一划分方式套用为通用规则。
"""

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from xgboost import XGBRegressor

# ---------------> 合成测试数据构造（仅用于独立运行演示） ---------------------------
rng = np.random.default_rng(42)
city = 'Tianjin'
dates = pd.date_range(start='2020-01-01', end='2022-12-31', freq='D')
n_samples = len(dates)

doy = dates.dayofyear.to_numpy()
dow = dates.dayofweek.to_numpy()
temp = 13.0 + 14.0 * np.sin(2 * np.pi * (doy - 105) / 365.25) + rng.normal(0, 3.0, n_samples)
rh = np.clip(55.0 + 15.0 * np.sin(2 * np.pi * (doy - 140) / 365.25) + rng.normal(0, 12.0, n_samples), 15.0, 95.0)
ws = np.clip(rng.gamma(shape=3.0, scale=1.0, size=n_samples), 0.3, 12.0)
blh = np.clip(650.0 + 280.0 * np.sin(2 * np.pi * (doy - 100) / 365.25) + rng.normal(0, 120.0, n_samples), 150.0, 2000.0)

# 合成 PM2.5 浓度（受气象与季节项非线性影响，附带随机噪声）
pm25 = np.clip(52.0 - 1.1 * temp + 0.45 * rh - 5.2 * ws - 0.025 * blh + 12.0 * np.cos(2 * np.pi * doy / 365.25) + rng.normal(0, 6.5, n_samples), 5.0, None)

df_model = pd.DataFrame({'Temp': temp, 'RH': rh, 'WS': ws, 'BLH': blh, 'DOY': doy, 'DOW': dow, 'PM2.5': pm25}, index=dates)
df_model.index.name = 'date'
df_model_copy = df_model.copy()

# ---------------> 特征变量与目标变量分离 ---------------------------
feature_cols = ['Temp', 'RH', 'WS', 'BLH', 'DOY', 'DOW']
target_col = 'PM2.5'
X_all = df_model_copy[feature_cols].copy()
y_all = df_model_copy[target_col].copy()

# 确认目标变量未混入特征列表，避免直接数据泄露
assert target_col not in feature_cols, '检测到数据泄露：目标变量出现在特征列表中！'

# ---------------> 训练集与测试集划分（显式按时间切分，仅作示例） ---------------------------
split_date = '2022-06-30'
train_mask = df_model_copy.index <= split_date
test_mask = df_model_copy.index > split_date

X_train, y_train = X_all.loc[train_mask].copy(), y_all.loc[train_mask].copy()
X_test, y_test = X_all.loc[test_mask].copy(), y_all.loc[test_mask].copy()
print('训练集维度:', X_train.shape, '| 测试集维度:', X_test.shape)

# ---------------> XGBoost 模型参数显式设置与训练 ---------------------------
random_seed = 42
xgb_params = dict(n_estimators=200, max_depth=5, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8, random_state=random_seed, n_jobs=1)

# 沿用模型字典结构（不默认保存为磁盘文件）
model_dict = {}
model_key = f'{city}_XGBoost_model'
model_dict[model_key] = XGBRegressor(**xgb_params)
model_dict[model_key].fit(X_train, y_train)

# ---------------> 预测与特征顺序一致性检查 ---------------------------
assert list(X_train.columns) == feature_cols and list(X_test.columns) == feature_cols, '特征列顺序不一致！'
y_train_pred = pd.Series(model_dict[model_key].predict(X_train), index=X_train.index, name='PM2.5_pred')
y_test_pred = pd.Series(model_dict[model_key].predict(X_test), index=X_test.index, name='PM2.5_pred')

# ---------------> 性能评估（区分拟合优度与样本外测试表现） ---------------------------
metrics_summary = pd.DataFrame({
    'Dataset': ['Train (拟合表现)', 'Test (样本外表现)'],
    'N': [len(y_train), len(y_test)],
    'R2': [r2_score(y_train, y_train_pred), r2_score(y_test, y_test_pred)],
    'RMSE': [np.sqrt(mean_squared_error(y_train, y_train_pred)), np.sqrt(mean_squared_error(y_test, y_test_pred))],
    'MAE': [mean_absolute_error(y_train, y_train_pred), mean_absolute_error(y_test, y_test_pred)]
})

feature_importance_df = pd.DataFrame({'Feature': feature_cols, 'Importance': model_dict[model_key].feature_importances_}).sort_values('Importance', ascending=False)

print(f'\n[{model_key}] 模型评估结果（合成数据）:')
print(metrics_summary.round(4).to_string(index=False))
print('\n特征重要性（模型内部增益分解，不等价于因果效应）:')
print(feature_importance_df.round(4).to_string(index=False))
