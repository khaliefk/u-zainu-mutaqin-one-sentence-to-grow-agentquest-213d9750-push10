#!/usr/bin/env python3
"""Write the one-sentence entry for AgentQuest growth.

The entry proposes a streak rescue link. When a member misses a day
and loses a streak, the check-in flow gives that member one rescue
link that expires in 24 hours. Only a friend who has never minted
can use it, by minting a first badge and checking in. That restores
the member's streak and starts the friend's own streak, so both
check in tomorrow to protect theirs.

The design carries its own anti-farming limits. One link per missed
day and a 24-hour expiry cap how often a rescue can happen, and a
friend who has never minted can rescue only once, because using the
link mints that friend's first badge. Every rescue therefore adds
one genuinely new minter and one new daily checker, and the friend
now holds a streak that can produce the next rescue.
"""

from pathlib import Path

ENTRY = (
    "When a member misses a day, give them one 24-hour rescue link "
    "only a friend who has never minted can use to mint a first "
    "badge and check in, restoring their streak and starting the "
    "friend's, so both check in tomorrow to protect theirs."
)


def check_entry(text: str) -> None:
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"
    assert 1 <= len(text) <= 240, "entry must be 1 to 240 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be one sentence"
    assert "!" not in text and "?" not in text, "entry must be one sentence"


def write_entry(text: str) -> Path:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text, encoding="utf-8")
        return out_path
    except OSError:
        out_path = Path("./entry.txt")
        out_path.write_text(text, encoding="utf-8")
        return out_path


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
