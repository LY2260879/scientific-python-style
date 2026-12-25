# 科研机器学习与反事实分析规范

本参考文档适用于 scikit-learn、XGBoost、SHAP 归因以及基于机器学习的气象反事实分析脚本。

## 1. 特征与目标明确分离

- 显式列出特征列名 `feature_cols` 与目标列名 `target_col`，不依赖隐式列位置切片（如 `iloc[:, 1:-1]`），防止新增辅助列导致特征错位或目标泄露。
- 保留 `X_all`、`y_all`、`X_train`、`X_test`、`y_train`、`y_test` 等中间变量，便于在 Spyder 中直接检查。

```python
# ---------------> 特征与目标变量定义 ---------------------------
feature_cols = ['Temp', 'RH', 'WS', 'WD_sin', 'WD_cos', 'BLH', 'SP', 'DOY', 'DOW']
target_col = 'PM2.5'
X_all = df_model[feature_cols].copy()
y_all = df_model[target_col].copy()
```

## 2. 显式参数、随机种子与模型字典

- **显式超参数与随机种子**：将 `random_state`、`n_estimators`、`max_depth`、`learning_rate`、`subsample`、`colsample_bytree` 等参数直接写在可见位置。
- **复用已有模型字典**：若用户已有模型容器（例如 `model_dict[f'{city}_XGBoost_model']`），必须优先沿用，不擅自改用新命名结构。
- **不默认持久化模型**：除非用户明确要求保存模型文件（如 `.json` / `.pkl` / `.joblib`），否则不要默认将模型写入磁盘。

```python
# ---------------> XGBoost 模型定义与训练 ---------------------------
xgb_params = dict(n_estimators=300, max_depth=6, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8, random_state=42, n_jobs=-1)
model_dict = {}
model_dict[f'{city}_XGBoost_model'] = XGBRegressor(**xgb_params)
model_dict[f'{city}_XGBoost_model'].fit(X_train, y_train)
```

## 3. 训练集划分与数据泄露核查（强制要求）

- **不擅自更改划分策略**：沿用用户既有划分方式；若用户尚未确定划分方式，需结合研究目的主动讨论随机划分、按时间顺序划分、按年份留出或分组交叉验证的差异。
- **禁止以偏概全**：不得将某个具体研究项目中的随机划分（如 `train_test_split(..., shuffle=True)`）推广为所有时间序列建模的通用默认规范。
- **主动核查数据泄露风险**：
  1. 特征中是否混入与目标同期或未来相关的衍生变量（如同期同类污染物、未来滑动统计量）。
  2. 标准化/编码器/特征选择是否在划分前对全量数据进行了 `fit`（应在训练集上 `fit`，再 `transform` 测试集）。
  3. 时间自相关强的数据做随机划分时，测试集指标可能偏乐观，应在分析说明中如实提示适用范围。

## 4. 预测与反事实分析的特征顺序与索引校验

在预测与反事实重抽样预测中：
- 预测前必须校验输入矩阵的列名与顺序与训练特征严格一致：`assert list(X_cf.columns) == feature_cols`。
- 明确区分**固定变量**（如时间项 `DOY`、`DOW`、趋势项或排放代理变量）与**重抽样气象变量**（如 `Temp`、`RH`、`WS`、`BLH` 等）。
- 拼接固定变量与历史窗口重抽样气象变量时，显式对齐目标时间索引，并将逐组预测结果存入带时间索引的 `DataFrame`（如 `cf_pred_df`），再计算均值与分位数（`Mean`、`P05`、`P25`、`P75`、`P95`）。
- 遇到输入缺失值时，遵循研究既定策略（如显式记录缺失行或在 XGBoost 原生处理与剔除之间由用户确认），不暗中插值。

## 5. 科学解释边界（强制要求）

- **模型拟合 vs 泛化预测**：同时保留并输出训练集与测试集评估指标（如 $R^2$、RMSE、MAE），明确区分拟合优度与样本外预测能力。
- **统计归因 vs 因果推断**：SHAP 值反映的是**在当前模型与特征分布下的边际贡献分解**，不等价于物理因果效应；气象反事实分析依赖于“模型结构稳定、历史气象重抽样与排放情景独立”等前提，应在报告与注释中准确表述其统计含义，不夸大为严格因果证明。
