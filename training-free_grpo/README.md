# 不更新权重的 GRPO 风格经验学习

这里所谓的 `train` 更新的是**写进下一轮提示的文字经验**，不是神经网络参数。它和[手写 GRPO](../grpo_from_scratch/README.md)都有同题多次尝试，但产物分别是一个 JSON 经验库和一组模型权重。

- [prompts.py](prompts.py)：读出题目、已有经验、多份回答和标准答案分别被放进哪一种提示。
- [train.py](train.py)：`TrainingFreeGRPO.train` 读取 `train_data.json`（对象列表，每项含 `prompt`、`answer`），多次调用模型，再从回答中提炼、修订经验，保存到 `experiences.json`。
- [compress.py](compress.py)：读取已有经验再压缩，脚本写出的文件名是 `compresse_experiences.json`，不会产出 checkpoint。

**最小实验。** 先在纸上用一道算术题和两种错误/正确解法写一条可复用经验，再换一道题检验它。实际调用 `python train.py` 前要自备题目文件和可用的模型服务，通过本机配置 `API_KEY`、`BASE_URL`、`MODEL_NAME`；不要提交凭据或沿用仓库里的 `.env` 值。默认每题多次调用且并发执行，首次只用一题、一个批次，留意费用与经验文件的覆盖。

[返回仓库学习地图](../README.md)
