import json, os
from pathlib import Path
from agent.tools import registry
from agent.loaders import load_system_prompt
from foundry_client import FoundryClient

async def run_task(task_path: str, workspace: str):
    task = json.loads(Path(task_path).read_text(encoding="utf-8"))
    client = FoundryClient()
    messages = [{"role": "system", "content": load_system_prompt()},
                {"role": "user", "content": task["prompt"]}]
    tools = [{"name": k, "description": v.__doc__ or ""} for k, v in registry.items()]
    context = {"workspace": workspace}
    result = await client.chat(messages=messages, tools=tools, context=context)
    return result

if __name__ == "__main__":
    # Example: run one task (wire into pytest/CI for nightly)
    print("Run with: python -m pytest -q or integrate into CI")
