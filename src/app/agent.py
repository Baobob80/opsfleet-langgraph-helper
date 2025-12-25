from __future__ import annotations

import inspect
from typing import List

from .loader import load_offline_docs
from .modes import Mode
from .storage import save_interaction, search_interactions


def run_agent(question: str, mode: Mode) -> str:
    if mode == Mode.OFFLINE:
        answer = _answer_offline(question)
    else:
        answer = "[ONLINE MODE] Not implemented yet."

    _safe_save_interaction(question=question, answer=answer, mode=str(mode.value))
    return answer


def _answer_offline(question: str) -> str:
    docs: List[str] = load_offline_docs()

    if not docs:
        return (
            "[OFFLINE] Nema dostupnih lokalnih dokumenata.\n"
            "Proveri da li data/docs sadrži llms.txt fajlove (npr. langgraph_llms.txt)."
        )

    combined_docs = "\n\n".join(docs)
    preview = combined_docs[:2000]

    mem_hits = search_interactions(question, limit=3)
    mem_block = ""
    if mem_hits:
        mem_block = "\n[MEMORY] Top relevantno:\n" + "\n".join(
            f"- {m.ts} | {m.mode} | Q: {m.question} | A: {m.answer}"
            for m in mem_hits
        )

    return (
        "[OFFLINE] Koristim lokalne dokumente.\n"
        f"Pitanje: {question}\n\n"
        "=== LOKALNA DOKUMENTACIJA (preview) ===\n"
        f"{preview}\n"
        f"{mem_block}"
    )


def _safe_save_interaction(*, question: str, answer: str, mode: str) -> None:
    """
    Storage u projektu se menjao tokom iteracija.
    Ova funkcija zove save_interaction na način koji odgovara stvarnom potpisu funkcije.
    """
    try:
        sig = inspect.signature(save_interaction)
        params = list(sig.parameters.values())

        # Ako nema parametara (save_interaction()), samo pozovi bez args
        if len(params) == 0:
            save_interaction()
            return

        # Pokušaj keyword call (najbezbednije)
        kw = {}
        names = {p.name for p in params}

        if "question" in names:
            kw["question"] = question
        if "answer" in names:
            kw["answer"] = answer
        if "mode" in names:
            kw["mode"] = mode

        if kw:
            save_interaction(**kw)
            return

        # Fallback: positional po očekivanom redosledu (q,a,mode)
        # (Ako funkcija prima 1-3 args)
        args = []
        if len(params) >= 1:
            args.append(question)
        if len(params) >= 2:
            args.append(answer)
        if len(params) >= 3:
            args.append(mode)

        save_interaction(*args)

    except Exception:
        # Ne rušimo agenta zbog memorije; bolje da offline odgovor radi stabilno.
        return
