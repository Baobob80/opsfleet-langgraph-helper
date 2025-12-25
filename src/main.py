import argparse
from app.agent import run_agent
import os
from dotenv import load_dotenv

def parse_args():
    p = argparse.ArgumentParser(description="Opsfleet LangGraph Helper Agent")
    p.add_argument("question", nargs="*", help="User question")
    p.add_argument("--mode", choices=["offline", "online"], default=None, help="Run mode override")
    return p.parse_args()

def get_mode(cli_mode: str | None) -> str:
    if cli_mode:
        return cli_mode
    return os.getenv("AGENT_MODE", "offline").strip().lower()

def offline_answer(question: str) -> str:
    # Placeholder: later we'll add retrieval over local llms.txt
    return f"[OFFLINE] I will answer using local docs only.\nQuestion: {question}"

def online_answer(question: str) -> str:
    # Placeholder: later we'll add web/search tool
    return f"[ONLINE] I can use internet/search tools.\nQuestion: {question}"

def main():
    load_dotenv()

    args = parse_args()
    question = " ".join(args.question).strip()
    if not question:
        print("Usage: python main.py --mode offline \"your question\"")
        raise SystemExit(2)

    mode = get_mode(args.mode)

    if mode == "offline":
        print(offline_answer(question))
    elif mode == "online":
        print(online_answer(question))
    else:
        raise SystemExit(f"Invalid mode: {mode}")

if __name__ == "__main__":
    main()
def main() -> int:
    print("Opsfleet entrypoint OK")
    return 0
