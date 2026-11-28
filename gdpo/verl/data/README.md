# 把中文 GSM8K 转成 GDPO 的输入

[data_process.ipynb](data_process.ipynb) 分别读取训练、测试 Parquet，把题目包装为带系统消息的 `prompt`，答案和任务元数据单独存储；输出 `math_train.parquet` 与 `math_test.parquet`。这里只附转换过程，路径和原始数据需要自备。

先对照[训练脚本](../../train_gdpo.sh)中的 `data.train_files`、`data.val_files`，再追踪一条记录的 `reward_model.ground_truth` 如何传给[数学裁判函数](../reward_func/math.py)。它与 Code-R1 的同名 notebook 是不同任务。

[返回仓库学习地图](../../../README.md)
