# 把回答交给远程生成式裁判（出题端快照）

远程奖励函数把题目、候选和真值交给另一服务，并把裁判回应映射成训练分。模型裁判的输出不等同于数学真值。

**本地阅读入口：** [`reward_function.py`](reward_function.py) → [`run_genrm_remote.sh`](run_genrm_remote.sh)

[上一级](../README.md) · [共用讲解与自检](../../../../../code-r1/recipe/genrm_remote/README.md) · [本实验入口](../../../README.md) · [仓库学习地图](../../../../../README.md)

---

# Generative Reward Model

## Scripts

### Step 1: Launch a vLLM Server (Optional)

Deploy the pretrained GenRM model using vLLM. Skip this step if you want to use an external api service.

```bash 
vllm serve verl-team/GenRM-CI-Test-1.5B --served-model-name genrm-demo
```

### Step 2: Perform RL using GenRM

```bash
bash recipe/api-genrm/run_genrm_remote.sh
```

The implementation works by passing a customized reward function (see `reward_function.py`)

For convenience, we run both the RL training and server on the same machine. To use an external server, configure the `BASE_URL` and `API_KEY` in `reward_function.py` first.

## Advanced: Customizing Your GenRM

You can use sglang server with data parallel for faster inference:

```bash
CUDA_VISIBLE_DEVICES=0,1,2,3 python -m sglang_router.launch_server --model-path verl-team/GenRM-CI-Test-1.5B --dp-size 4
```

Note that you should modify the `BASE_URL` in `reward_function.py` to match your SGLang Server address.

You can also create your own customized GenRM by implementing a custom reward function. Here are some tips for customizing your own GenRM based on `reward_function.py`:

- Design appropriate prompts for your GenRM
- Convert GenRM responses into RL rewards
- ...

Since these aspects are highly flexible, we only provide a demo implementation. The actual design and implementation of GenRM is left to the user's discretion.
