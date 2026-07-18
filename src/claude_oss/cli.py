"""CLI entrypoint."""
from __future__ import annotations
import argparse
from .client import ClaudeClient

def main() -> None:
    parser = argparse.ArgumentParser(prog="claude-oss", description="Claude OSS toolkit CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)
    chat = sub.add_parser("chat", help="Send a single chat prompt")
    chat.add_argument("prompt")
    chat.add_argument("--model", default="claude-sonnet-4-20250514")
    args = parser.parse_args()
    if args.cmd == "chat":
        client = ClaudeClient(model=args.model)
        print(client.chat(args.prompt))

if __name__ == "__main__":
    main()
