# 文档、配置与仓库结构的静态检查

读检查脚本可以直接知道框架维护约定，如 API 文档、文档日期、导入或 PR 格式。它们不评估模型质量。

**阅读入口：** [`check_api_docs.py`](check_api_docs.py) → [`check_docs_time_info.py`](check_docs_time_info.py) → [`test_config_docs.py`](test_config_docs.py)

**自检：** 添加文档和改变算法时，应该分别优先关注哪些静态检查或数值测试？

[上一级](../README.md) · [本实验入口](../../README.md) · [仓库学习地图](../../../README.md)
