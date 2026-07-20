# agentos-runtime

`agentos-runtime` 是一个 protocol-first 的 Python agent runtime。它提供 Agent 注册、上下文注入、工具注册、模型 tool-call loop、本地 RAG、运行结果封装、事件日志和产物目录等底座能力。

这个仓库是分发仓库，只放文档、示例和 Release 入口，不放底座源码。业务项目应通过公开 API 接入，不直接修改 `agentos_runtime`/`agentos` 的内部实现。

## Install

当前版本：

```text
agentos-runtime==0.2.0
```

从 GitHub Release 安装：

```bash
pip install "agentos-runtime @ https://github.com/yangjinhao06-droid/agentos-runtime-release/releases/download/v0.2.0/agentos_runtime-0.2.0-py3-none-any.whl"
```

在 `requirements.txt` 中固定版本：

```txt
agentos-runtime @ https://github.com/yangjinhao06-droid/agentos-runtime-release/releases/download/v0.2.0/agentos_runtime-0.2.0-py3-none-any.whl
```

校验 wheel：

```bash
sha256sum agentos_runtime-0.2.0-py3-none-any.whl
```

期望值：

```text
bac788cba215555bc530bbfa5d326d0c192edbf7ac0072587564e37dfb9d2116
```

## Requirements

- Python >= 3.10
- OS: Linux/macOS/Windows should work for the runtime package itself
- Package type: pure Python wheel, `py3-none-any`
- RAG PDF loading uses `pypdf`

运行 LLM agent 时，业务项目需要按自己的模型服务配置环境变量，例如：

```bash
export OPENAI_API_KEY="..."
```

不要把真实凭证提交到业务仓库或示例仓库。

## Usage Boundary

业务侧建议只使用以下扩展点：

- `AgentRegistry`
- `AgentRunner`
- `BaseAgent`
- `DeterministicAgent`
- `LLMAgent`
- `ToolRegistry`
- `AgentToolResult`
- `RunState`
- `ContextResource`
- `agentos.rag`
- `agentos.examples`
- `agents.yaml`

不要修改安装到 `site-packages` 中的 runtime 文件。如果需要新增底座能力，应由 runtime 维护方统一改底座并发布新版本。

## Quick Start

最小示例见：

```text
agentos.examples.minimal_agent
```

运行：

```bash
python -m agentos.examples.minimal_agent.run
```

工具调用示例见：

```text
agentos.examples.tool_call_agent
```

运行：

```bash
python -m agentos.examples.tool_call_agent.run
```

RAG 示例见：

```text
agentos.examples.minimal_rag
examples/minimal_rag/
```

运行：

```bash
python -m agentos.examples.minimal_rag.main "How does agentos RAG work?"
cd examples/minimal_rag
python retrieve_only.py "How does agentos RAG work?"
```

接口说明见：

```text
docs/API.md
```

## Versioning

当前采用固定版本发布：

```text
v0.2.0
```

业务项目应固定依赖到具体 Release URL，不建议直接安装 main 分支。
