from __future__ import annotations
from typing import List
from .storage import search_interactions

def retrieve_top_k(query: str, k: int = 3) -> List[str]:
    hits = search_interactions(query, limit=k)
    results: List[str] = []
    for h in hits:
        results.append(f"[{h.ts}] ({h.mode})\nQ: {h.question}\nA: {h.answer}")
    return results
