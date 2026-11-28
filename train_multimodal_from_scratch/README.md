# 从视觉特征到多图对话

这里不是再训练一个 [SigLIP 匹配器](../train_siglip_from_scratch/README.md)，而是把已有视觉编码器接到因果语言模型，让语言模型利用图片位置预测后续文本。

| 阶段 | 入口 | 要观察的接口 |
| --- | --- | --- |
| 单图预训练 | [train.py](train.py) / [trainer.ipynb](trainer.ipynb) | `VLM` 压缩并投影视觉 patch；`merge_input_ids_with_image_features` 把向量放进文本中的图像占位位置。默认冻结视觉骨干和 LLM，先学连接层 |
| 学习对话 | [sft_train.py](sft_train.py) → [sft_train_multi_images.py](sft_train_multi_images.py) | 比较哪些参数解冻、哪些回答位置有标签；多图版还要保持图片顺序与占位符顺序一致 |
| 验证 | [test.py](test.py)、[test_multi_images.py](test_multi_images.py) 和 [gradio_vlm.py](gradio_vlm.py) | 先用脚本检查单图/双图的输入，再考虑启动界面 |

**第一个检查。** 默认示例使用 `image_pad_num=49`。在前向传播替换 embedding 之前，数出文本里图像占位位置的数量，与投影后视觉向量的行数比较。换视觉模型或从一张换成两张图时，这比先排查生成参数更有用。

**复现条件。** 模型、图像和对话标注均需另备；先统一代码里的模型、图片目录、标注和输出路径。本目录的单图 SFT 默认恢复训练，首次运行没有 checkpoint 时要调整。下面保留原实验使用的模型/数据来源和启动方式。

## 下载模型及数据
### 下载qwen2.5-0.5b和siglip
qwen2.5-0.5b: \
https://hf-mirror.com/Qwen/Qwen2.5-0.5B-Instruct \
siglip: \
此处使用的是如下版本的siglip（模型小，但是效果可能没那么好，训练更快，显存要求更低）：\
https://hf-mirror.com/google/siglip-base-patch16-224

也可以使用效果更好的版本，但是模型会更大（注意，使用这个版本可能需要修改image_pad_num这个参数，这个版本的模型输出的图片特征为（b,729,dim），在图片压缩的时候是reshape成（b,729/9,dim*9））：\
https://hf-mirror.com/google/siglip-so400m-patch14-384

### 下载数据集
1、预训练数据：\
图片数据：\
https://hf-mirror.com/datasets/liuhaotian/LLaVA-CC3M-Pretrain-595K \
中文文本数据：\
https://hf-mirror.com/datasets/LinkSoul/Chinese-LLaVA-Vision-Instructions \
2、SFT数据:\
图片数据:\
https://hf-mirror.com/datasets/jingyaogong/minimind-v_dataset \
中文文本数据:\
https://hf-mirror.com/datasets/LinkSoul/Chinese-LLaVA-Vision-Instructions

## 开始训练
### 直接运行
预训练:\
python train.py\
SFT:\
python sft_train.py
### torchrun
预训练:\
torchrun --nproc_per_node=2 train.py
SFT:\
torchrun --nproc_per_node=2 sft_train.py
### deepspeed
预训练:\
deepspeed --include 'localhost:0,1' train.py\
SFT:\
deepspeed --include 'localhost:0,1' sft_train.py

## 测试
python test.py

[返回仓库学习地图](../README.md)
