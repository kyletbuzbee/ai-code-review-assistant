import os
import httpx
from typing import List, Dict, Any

class FoundryClient:
    def __init__(self):
        self.endpoint = os.getenv("FOUNDRY_ENDPOINT")
        self.api_key = os.getenv("FOUNDRY_API_KEY")
        self.project_id = os.getenv("FOUNDRY_PROJECT_ID")
        self.model = os.getenv("FOUNDRY_MODEL_NAME")

    async def chat(self, messages: List[Dict[str, str]], tools: List[Dict[str, Any]], context: Dict[str, Any]):
        """
        Generic chat wrapper. In Foundry, you'd call the Agent Service endpoint with:
        - messages (system/user/assistant)
        - registered tools (function specs)
        - context (workspace_path, metadata)
        """
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "projectId": self.project_id,
            "model": self.model,
            "messages": messages,
            "tools": tools,
            "context": context,
        }
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(f"{self.endpoint}/v1/agents/chat", headers=headers, json=payload)
            resp.raise_for_status()
            return resp.json()
