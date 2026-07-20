# Minimal Agent Example

This example runs a deterministic `EchoAgent` without calling an LLM.

## Run

Install the runtime first:

```bash
pip install "agentos-runtime @ https://github.com/yangjinhao06-droid/agentos-runtime-release/releases/download/v0.1.0/agentos_runtime-0.1.0-py3-none-any.whl"
```

Then run:

```bash
python run.py
```

Expected output:

```text
{'message': 'hello agentos', 'skill': 'Echo the message payload.\n'}
```
