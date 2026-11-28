# PDF 转 Markdown：先理解版面，再转写页面

[pdf2markdown.py](pdf2markdown.py) 在 gptpdf 思路上加入版面检测，并使用本地 Qwen2-VL 生成页面 Markdown。输入是一份 PDF；输出包含 `output.md`，并可能包含按页渲染或裁出的图片。不同于[表格 OCR 示例](../table_extract/README.md)，它的目标是可阅读的整篇文档。

**按数据流阅读。** `_parse_pdf_to_images` 用 PyMuPDF 渲染页面、用 RapidLayout 找表格或图片区域并作标记；`_gpt_parse_images` 对页面并发转写后按页序拼接；总入口 `parse_pdf` 管理输出目录和中间产物。`verbose` 还会影响页面图片是否保留。

**最小验证。** 用一份不敏感的一页 PDF（一个标题、一张表、一幅图），对照原页检查段落顺序、表格单元格和图片引用，不要只看文件是否生成。实际运行需准备 PyMuPDF、RapidLayout、视觉模型及其依赖和足够设备资源；路径在脚本内写死，末尾直接调用 `parse_pdf`，导入也可能加载模型并写文件。先改 PDF、模型和独立输出目录，再在本目录运行 `python pdf2markdown.py`。

[返回仓库学习地图](../README.md)
