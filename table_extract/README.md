# 表格图片转文字：既要认字，也要归回正确的格子

[table2txt.ipynb](table2txt.ipynb) 将**单元格边界**和 **OCR 文本框**作为两种输入合并，最后按坐标排列文本。它尽量保留可阅读布局，不保证恢复原始电子表格，也不直接读取 PDF（需先转图片）。

**阅读顺序。** 先对照[原图与提取图](imgs/README.md)；再看 notebook 的表格识别、PaddleOCR 和 `is_inside_text`，最后看 `adjust_coordinates` 与最终文本的排序。这样可以分辨是 OCR 把字读错了，还是文字识别对了却被放进另一行。

**动手。** 将 `image_path` 指向随附的 `imgs/2.jpg`，确认模型路径、PaddleOCR 的设备设置和[绘图字体](chinese_cht.ttf)。先选原图的一行，逐框核对文字属于哪一列，再对照结果图。下面保留原实验的图片、模型来源和绘制失败时的说明。

可参考如下示例：

需要提取的图片：

![需要提取的图片](./imgs/2.jpg "表格")

提取之后：

![提取之后的图片](./imgs/extract_2.png "表格")

## 使用方法

1、下载模型

modelscope下载表格提取模型，并修改代码中相关路径

https://modelscope.cn/models/iic/cv_dla34_table-structure-recognition_cycle-centernet

2、修改代码中需要提取的图片路径

## 注意

有时会出现调整完坐标之后的效果图片无法绘制的情况，可忽略，文字可正常提取

代码中有不完善的地方，可根据需要自行修改

[返回仓库学习地图](../README.md)
