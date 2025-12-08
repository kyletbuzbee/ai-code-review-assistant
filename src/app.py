import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from telemetry.otel import setup_tracing
from agent.tools import registry, to_tool_specs
from agent.loaders import load_system_prompt
from foundry_client import FoundryClient
from telemetry.logs import log_event

load_dotenv()
setup_tracing(service_name=os.getenv("OTEL_SERVICE_NAME", "coding-agent"))
client = FoundryClient()

app = FastAPI(title="Foundry Coding Agent")

class ChatRequest(BaseModel):
    user_id: str
    message: str
    workspace_path: str

class ChatResponse(BaseModel):
    reply: str
    artifacts: dict

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    log_event("chat_start", {"user_id": req.user_id})
    system_prompt = load_system_prompt()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": req.message}
    ]
    tools = to_tool_specs(registry)
    context = {"workspace": req.workspace_path}
    result = await client.chat(messages=messages, tools=tools, context=context)
    log_event("chat_end", {"user_id": req.user_id, "usage": result.get("usage")})
    return ChatResponse(reply=result.get("output", ""), artifacts=result.get("artifacts", {}))
