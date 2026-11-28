# 脱离最初客户端的 worker 生命周期（解题端快照）

server 和 client 被拆开，以便验证不同进程能否重新找到并使用相同的 worker。先阅读源码，不需要常驻一套 Ray 服务。

**本地阅读入口：** [`server.py`](server.py) → [`client.py`](client.py) → [`run.sh`](run.sh)

[上一级](../README.md) · [共用讲解与自检](../../../../../../code-r1/tests/single_controller/detached_worker/README.md) · [本实验入口](../../../../README.md) · [仓库学习地图](../../../../../../README.md)

---

# Detached Worker
## How to run (Only on a single node)
- Start a local ray cluster: 
```bash
ray start --head --port=6379
```
- Run the server
```bash
python3 server.py
```
- On another terminal, Run the client
```bash
python3 client.py
```
