# 给聊天模型补一个工具调用接口

目标是让客户端收到结构化 `tool_calls`，而不只是正文里的一段 JSON。这个代理本身**不执行工具**：带工具的请求先由一个模型根据提示作答，再由支持工具调用的模型根据这份回答和工具定义生成正式响应。

- [all_to_tool_call.py](all_to_tool_call.py)：从 `ChatCompletionRequest` 到 `/v1/chat/completions`。对比 `request.tools` 为空时的直通分支，以及非空时的两次上游请求。
- [test.ipynb](test.ipynb)：看天气工具的 schema 和返回的 `function.name`、`arguments`；一次结构化调用并不表示天气已经查到了。
- **运行条件：**FastAPI、Uvicorn 和脚本所需客户端库，自己能访问的两个上游角色；在本目录先查看 `python all_to_tool_call.py --help`，覆盖示例模型、服务地址和凭据，监听地址限本机。不要把私密消息送入示例服务器。

**练习。** 比较同一个提问在“不提供工具”和“提供只读天气工具”两种请求里的响应字段；先用固定天气值模拟工具返回，不依赖真实天气服务。下方保留原响应示例和流程图。

## 大模型api为什么需要具备工具调用能力？
大多数的agent框架或者mcp客户端需要模型api支持工具调用能力

## 直接工具调用和间接工具调用

- **直接：**响应中有专门的 `tool_calls` 字段，客户端不必从正文猜测工具名和参数。
- **间接：**提示模型把调用意图写进正文，再交给解析步骤或另一个模型转换。下面这份示例最终得到的是结构化响应：

```
ChatCompletion(id='0196bea6713a7620552a143e3aa91f93', choices=[Choice(finish_reason='tool_calls', index=0, logprobs=None, message=ChatCompletionMessage(content='', refusal=None, role='assistant', annotations=None, audio=None, function_call=None, tool_calls=[ChatCompletionMessageToolCall(id='0196bea67535a49350b2ab4b41a7e588', function=Function(arguments='{"location": "北京市"}', name='get_current_weather'), type='function')]))], created=1746955301, model='Qwen/Qwen2.5-7B-Instruct', object='chat.completion', service_tier=None, system_fingerprint='', usage=CompletionUsage(completion_tokens=22, prompt_tokens=273, total_tokens=295, completion_tokens_details=None, prompt_tokens_details=None))
```

## 实现流程
```mermaid
graph TD
    A[收到聊天请求] --> B{是否提供 tools}
    B -->|否| C[普通模型直接回答]
    B -->|是| D[普通模型根据工具说明作答]
    D --> E[工具模型读取回答和 schema]
    C --> F[代理返回响应]
    E --> F
    F --> G[若含 tool_calls 由客户端决定是否执行]
```

[返回仓库学习地图](../README.md)
