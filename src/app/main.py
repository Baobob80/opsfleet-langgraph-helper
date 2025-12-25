import argparse
from dotenv import load_dotenv

from app.agent import run_agent
from app.modes import normalize_mode

def parse_args():
    p = argparse.ArgumentParser(description="Opsfleet LangGraph Helper Agent")
    p.add_argument("--mode", choices=["offline", "online"], required=True)
    p.add_argument("question", nargs="*", help="User question")
    return p.parse_args()

def main():
    load_dotenv()

    args = parse_args()
    mode = normalize_mode(args.mode)
    question = " ".join(args.question).strip()

    answer = run_agent(question=question, mode=mode)
    print(answer)

if __name__ == "__main__":
    main()
