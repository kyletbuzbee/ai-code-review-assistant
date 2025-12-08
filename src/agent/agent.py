from typing import Dict, Any
from pathlib import Path
from agent.tools import registry
from agent.loaders import load_system_prompt
from telemetry.logs import log_event

# Hypothetical Foundry SDK imports to illustrate usage
from azure_ai_foundry.agent import AgentClient, ToolSpec, Message

def build_agent(endpoint: str, api_key: str, model: str, project_id: str, tool_registry):
    client = AgentClient(endpoint=endpoint, api_key=api_key, project_id=project_id)
    system_prompt = load_system_prompt()
    tools = [ToolSpec.from_fn(fn) for fn in tool_registry.values()]

    async def run(user_id: str, message: str, context: Dict[str, Any]):
        log_event("agent_run_start", {"user_id": user_id, "message": message})
        workspace = Path(context["workspace_path"])
        msgs = [Message.role("system", system_prompt), Message.role("user", message)]
        result = await client.chat(model=model, messages=msgs, tools=tools, context={"workspace": str(workspace)})
        log_event("agent_run_end", {"user_id": user_id, "tokens": result.usage})
        return {"reply": result.output, "artifacts": result.artifacts}

    return type("CodingAgent", (), {"run": run})
