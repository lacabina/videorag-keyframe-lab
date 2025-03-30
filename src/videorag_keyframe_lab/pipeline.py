import json
from pathlib import Path
from typing import List, Dict

from .retrieval import retrieve


class VideoRAGPipeline:
    def __init__(self, catalog: List[Dict]):
        self.catalog = catalog

    @classmethod
    def from_json(cls, path: str | Path) -> "VideoRAGPipeline":
        data = json.loads(Path(path).read_text())
        return cls(data)

    def answer(self, query: str, top_k: int = 2) -> Dict:
        hits = retrieve(query, self.catalog, top_k=top_k)
        return {
            "query": query,
            "top_videos": hits,
            "answer": f"Retrieved {len(hits)} videos for grounded response synthesis.",
        }
