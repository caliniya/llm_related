# MTP：给下一个 token 以外的预测也加训练目标

[MTP.py](MTP.py) 包含模型、数据和训练循环。先读 `forward_main`，再看 `forward_mtp` 如何合并先前隐藏状态和 token 信息，最后在 `train` 对比主预测与辅助预测的标签切片。`generate` 中的候选验证是推理逻辑，须与训练时知道真实后续 token 区分开。

**纸笔检查。** 写下 `甲 乙 丙 丁`，把位置“甲”的下一步目标和再下一步目标分别标给主头和辅助头，然后找到序列尾部没有足够后续标签的情况。[loss.png](loss.png) 是训练记录，不是生成速度基准。

实际运行 `python MTP.py` 需要配置基础 Qwen 模型、JSONL 数据、设备和 TensorBoard；[test.py](test.py) 还读取指定步数的 `mtp/model_*.pth`，仓库未提供。只对自己信任的 checkpoint 做加载测试。

[返回仓库学习地图](../../README.md)
