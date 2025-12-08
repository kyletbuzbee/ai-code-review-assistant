from typing import Dict, Any, List
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
import os

def search_code_docs(query: str, top: int = 5) -> Dict[str, Any]:
    client = SearchClient(
        endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
        index_name=os.getenv("AZURE_SEARCH_INDEX"),
        credential=AzureKeyCredential(os.getenv("AZURE_SEARCH_KEY"))
    )
    results = client.search(search_text=query, top=top)
    items = []
    for r in results:
        items.append({"id": r["id"], "title": r.get("title"), "url": r.get("url"), "snippet": r.get("content")[:300]})
    return {"ok": True, "results": items}
