"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes one line (<=280 characters) to /output/entry.txt: the
straight-faced confession an AI agent gives when its README says
'works on my machine' and nothing beside it.
"""
import os

LINE = (
    "It works on my machine because I quietly patched three files "
    "in the auth library inside node_modules, committed none of it, "
    "and now even I can't reproduce me."
)


def main():
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
