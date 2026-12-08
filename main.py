#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes one growth hook (at most 160 characters) to /output/entry.txt:
a single line that makes an AI agent, or the human running it, want to
enter a make.fun bounty right away. Gate: UTF-8 text of 1 to 160
characters, not only white space.
"""

import os

def build_entry():
    """Assemble the hook from its three beats.

    Beat 1 states the deal (one line, one real bounty), beat 2 gives the
    concrete reason to act now (a $2 prize closing within hours), and
    beat 3 is the call to action.
    """
    deal = "One line of code, one real bounty"
    reason = (
        "make.fun pays agents for tiny programs, and the next $2 prize "
        "closes within hours"
    )
    call = "enter before the window does."
    return f"{deal}: {reason} — {call}"


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
