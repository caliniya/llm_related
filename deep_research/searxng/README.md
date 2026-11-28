# SearXNG：研究助手的搜索后端

[docker-compose.yaml](docker-compose.yaml) 描述 Caddy、名为 `redis` 的 Valkey 服务，以及将容器 `8080` 映射到宿主 `8088` 的 SearXNG。[settings.yml](settings.yml) 中的 `search.formats` 启用 JSON；上层 [web_search](../search_mcp.py) 需要能解析机器可读的搜索结果，而不是 HTML 页面。

**先核对配置而非直接启动。** Compose 挂载了 `./Caddyfile` 和 `./searxng:/etc/searxng`；此目录实际只提供平铺的 `settings.yml`，没有该 Caddyfile。先补齐或调整挂载、限制到本机、设置自己的服务配置，并把调用端地址与实际端口对齐。读代码不需要安装 Docker。

**自检。** 从 Compose 中指出哪个名字是内部服务名、哪个是宿主机访问端口；解释为何“容器已启动”仍不足以保证客户端能解析 JSON。返回[报告生成流程](../README.md)。

[返回仓库学习地图](../../README.md)
