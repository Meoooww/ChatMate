## 开发备忘
- Data Layer 用 SQLite，不是 Postgres。最小可用；切换 Postgres 时建议优先替换 DAO 层，不动上层接口。
- OpenAI Provider 已预留，但默认是 mock。切换到 openai 需设环境变量，并且当前实现是非流式模型调用（SSE 仍由服务端分段发事件）。

## Quickstart

### 1) 运行服务

```bash
cd /Users/ljh/Documents/GitHub/ChatMate
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

服务启动后访问：

- `http://127.0.0.1:8000/healthz`

### 2) 测试接口

健康检查：

```bash
curl http://127.0.0.1:8000/healthz
```

预期返回：

```json
{"status":"ok"}
```

SSE 聊天接口：

```bash
curl -N -X POST 'http://127.0.0.1:8000/v1/chat/completions' \
  -H 'Content-Type: application/json' \
  -d '{
    "session_id": "demo-session-1",
    "user_name": "ljh",
    "input": "I want to introduce myself in English.",
    "action": "start"
  }'
```

预期会收到多条 `data:` 事件，最后包含：

```text
event: done
data: {"status":"completed"}
```

查看会话汇总：

```bash
curl 'http://127.0.0.1:8000/v1/sessions/demo-session-1/summary'
```

### 3) 切换 OpenAI Provider（可选）

默认使用 `mock`，不开 key 也能跑。若切换 OpenAI：

```bash
export AGENT_PROVIDER=openai
export OPENAI_API_KEY=YOUR_KEY
export OPENAI_BASE_URL=https://api.openai.com/v1
export OPENAI_MODEL=gpt-4o-mini
uvicorn main:app --reload --port 8000
```

### 4) 常见问题

- `ModuleNotFoundError: fastapi`：未安装依赖，重新执行 `pip install -r requirements.txt`。
- `422 Unprocessable Entity`：检查请求体字段，统一使用 `session_id`。
- SSE 没有实时输出：`curl` 需要使用 `-N`。

## 目录
