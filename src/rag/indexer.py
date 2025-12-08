import os, glob, uuid
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex, SimpleField, SearchFieldDataType
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

def ensure_index():
    ic = SearchIndexClient(os.getenv("AZURE_SEARCH_ENDPOINT"), AzureKeyCredential(os.getenv("AZURE_SEARCH_KEY")))
    fields = [
        SimpleField(name="id", type=SearchFieldDataType.String, key=True),
        SimpleField(name="title", type=SearchFieldDataType.String),
        SimpleField(name="url", type=SearchFieldDataType.String),
        SimpleField(name="content", type=SearchFieldDataType.String, searchable=True),
        SimpleField(name="tags", type=SearchFieldDataType.Collection(SearchFieldDataType.String)),
    ]
    index = SearchIndex(name=os.getenv("AZURE_SEARCH_INDEX"), fields=fields)
    try: ic.get_index(index.name)
    except: ic.create_index(index)

def load_and_upload(folder: str):
    sc = SearchClient(os.getenv("AZURE_SEARCH_ENDPOINT"), os.getenv("AZURE_SEARCH_INDEX"), AzureKeyCredential(os.getenv("AZURE_SEARCH_KEY")))
    docs = []
    for path in glob.glob(f"{folder}/**/*.md", recursive=True):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        docs.append({"id": str(uuid.uuid4()), "title": os.path.basename(path), "url": path, "content": content, "tags": ["docs"]})
    if docs: sc.upload_documents(docs)

if __name__ == "__main__":
    ensure_index()
    load_and_upload("docs")
