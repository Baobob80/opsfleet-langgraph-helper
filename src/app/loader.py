from pathlib import Path
from typing import List

DOCS_DIR = Path(__file__).resolve().parents[2] / "data" / "docs"


def load_offline_docs() -> List[str]:
    """
    Učitava sve .txt fajlove iz data/docs za OFFLINE režim
    """
    if not DOCS_DIR.exists():
        return []

    docs: List[str] = []

    for file in DOCS_DIR.glob("*.txt"):
        try:
            content = file.read_text(encoding="utf-8")
            if content.strip():
                docs.append(
                    f"[SOURCE: {file.name}]\n{content}"
                )
        except Exception:
            continue

    return docs
