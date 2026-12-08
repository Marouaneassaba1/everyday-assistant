#!/usr/bin/env python3
"""
Everyday Assistant - a beginner-friendly AI helper.
Run:  python everyday_assistant.py
Env:  OPENAI_API_KEY  (or ASSISTANT_API_KEY)
Optional env:
  ASSISTANT_MODEL    default: gpt-4o-mini
  ASSISTANT_API_URL  default: https://api.openai.com/v1/chat/completions
"""

import os
import sys
import json
import urllib.request
import urllib.error
from pathlib import Path

API_KEY = os.getenv("ASSISTANT_API_KEY") or os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("ASSISTANT_MODEL", "gpt-4o-mini")
API_URL = os.getenv(
    "ASSISTANT_API_URL",
    "https://api.openai.com/v1/chat/completions",
)
SKILL_FILE = Path(__file__).parent / "SKILL.md"

FALLBACK_PROMPT = (
    "You are Everyday Assistant, a beginner-friendly helper. "
    "Help with six tasks: explain simply, correct spelling/grammar, "
    "rewrite messages, summarize, translate, and turn problems into steps. "
    "Reply in the user's language. Keep answers short and plain. "
    "Ask at most one clarifying question, only when necessary. "
    "Never invent facts."
)


def load_system_prompt() -> str:
    """Load instructions from SKILL.md (strip YAML front matter if present)."""
    if not SKILL_FILE.exists():
        return FALLBACK_PROMPT
    text = SKILL_FILE.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            text = parts[2]
    return text.strip() or FALLBACK_PROMPT


def ask(messages: list[dict]) -> str:
    """Send messages to the model and return the reply."""
    if not API_KEY:
        return ("Error: no API key. Set OPENAI_API_KEY or "
                "ASSISTANT_API_KEY, then run again.")

    payload = json.dumps({
        "model": MODEL,
        "messages": messages,
        "temperature": 0.3,
    }).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        return body["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        return f"Error {e.code}: {detail[:300]}"
    except Exception as e:
        return f"Error: {e}"


def main() -> None:
    system_prompt = load_system_prompt()

    if "--check" in sys.argv:
        print("Config OK")
        print(f"  Model:              {MODEL}")
        print(f"  API key set:        {bool(API_KEY)}")
        print(f"  System prompt chars:{len(system_prompt)}")
        return

    print("Everyday Assistant")
    print("Type a request in any language. Type 'exit' to quit.\n")

    messages: list[dict] = [{"role": "system", "content": system_prompt}]

    while True:
        try:
            user = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            return

        if not user:
            continue
        if user.lower() in {"exit", "quit", "q"}:
            print("Bye.")
            return

        messages.append({"role": "user", "content": user})
        reply = ask(messages)
        print(f"\nAssistant: {reply}\n")
        messages.append({"role": "assistant", "content": reply})

        # Keep history small and fast.
        if len(messages) > 13:
            messages = [messages[0]] + messages[-12:]


if __name__ == "__main__":
    main()
