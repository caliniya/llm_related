# LangGraph：把规划、执行和报告放在一张状态图里

这里的关键不是让模型多说几轮，而是把计划、每一步的完成状态和观察结果明确存起来。先读图，不必启动 Agent。

1. [state.py](state.py) 定义 `Step`、`Plan` 和 `State`。以“分析一张成绩表”为例，分别写出目标、一个 `pending` 步骤和一条观察。
2. [graph.py](graph.py) 注册节点；[nodes.py](nodes.py) 通过 `Command` 决定下一跳。沿 `create_planner` → `execute` → `update_planner` 追踪何时回到执行、何时转到 `report`。仅看静态 `add_edge` 会漏掉动态路由。
3. [prompts.py](prompts.py) 约束模型输出，[tools.py](tools.py) 列出写文件、替换文本、消息和 shell 工具。`build_graph_with_memory` 使用内存检查点，文件底部的示例使用普通 `build_graph`。

**不要把导入当成无副作用的测试。** `graph.py` 末尾直接 `graph.invoke`；默认 CSV 不在目录里，模型端点也需自备。学习时先在纸上走一次状态变化，或将工具换为固定返回值；不要把带 shell 和文件写入能力的示例连接到私人目录、真实凭据或公开界面。

```mermaid
graph TD
    START --> create_planner_node
    create_planner_node --> execute_node
    execute_node --> update_planner_node
    update_planner_node --> all_completed
    all_completed -- YES --> report_node
    all_completed -- NO --> execute_node
    report_node --> END
```

[返回仓库学习地图](../README.md)
