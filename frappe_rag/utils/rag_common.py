# frappe_rag/utils/rag_common.py

import os
import frappe
from qdrant_client import QdrantClient
from langchain_openai import OpenAIEmbeddings


COLLECTION_NAME = "rag_documents"
QDRANT_URL = "http://localhost:6333"


def set_openai_key():
    api_key = frappe.conf.get("OPENAI_API_KEY")
    if not api_key:
        frappe.throw("OpenAI API key not found in site_config.json")

    os.environ["OPENAI_API_KEY"] = api_key


def get_embeddings():
    set_openai_key()
    return OpenAIEmbeddings(model="text-embedding-3-large")


def get_qdrant_client():
    return QdrantClient(url=QDRANT_URL)
