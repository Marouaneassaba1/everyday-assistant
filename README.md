# Everyday Assistant

A lightweight, beginner-friendly AI skill for common everyday tasks.
No scripts, no dependencies — just one prompt file (`SKILL.md`).

## What it does

| Task | Example request |
|---|---|
| Explain simply | "Explain blockchain simply." |
| Fix spelling & grammar | "Fix: i has went to the store" |
| Rewrite messages | "Rewrite this professionally: ..." |
| Summarize | "Summarize this article: ..." |
| Translate | "Translate 'Where is the station?' to Spanish" |
| Turn problems into steps | "My laptop won't connect to Wi-Fi." |

## Design principles

- **Short answers first** — usually 3–7 sentences or 3–5 bullets.
- **Plain language** — jargon explained once, in parentheses.
- **Multilingual** — replies in the user's language.
- **One question max** — and only when truly necessary.
- **No invented facts** — says "I'm not sure" instead of guessing.
- **Safe by default** — never asks for passwords, bank details, or IDs.
- **Professional check** — medical, legal, financial, and safety topics get a "check with a qualified professional" note.

## Install

1. Create the folder:
   ```text
   everyday-assistant/
   ├── README.md
   └── SKILL.md
