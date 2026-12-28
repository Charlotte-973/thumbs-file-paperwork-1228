"""A tiny late-reply apology machine.

The whole performance is one carefully chosen sentence: no props, no
links, no improvised encore. Running this module simply places that
sentence where the contest harness expects to find it.
"""

import os
from pathlib import Path


# Revised excuse: the shower rehearsal became a shorter paperwork
# mix-up, which lands faster and needs no explanation after the punch.
EXCUSE = (
    "Sorry, I answered this in my head days ago and forgot "
    "my thumbs still had to file the paperwork."
)

MAX_CHARACTERS = 160
OUTPUT_NAME = "entry.txt"


def check_excuse(text: str) -> str:
    """Return the excuse unchanged after checking the contest limits."""
    assert text.strip(), "the excuse must not be blank"
    assert "\n" not in text, "the excuse must stay on one line"
    assert "\r" not in text, "the excuse must not contain carriage returns"
    assert len(text) <= MAX_CHARACTERS, "the excuse is over 160 characters"
    return text


def destination_folder() -> Path:
    """Pick the harness-provided folder, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def deliver(text: str) -> Path:
    """Write the checked excuse plus one trailing newline."""
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / OUTPUT_NAME
    target.write_text(check_excuse(text) + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def main() -> None:
    os.umask(0o022)
    deliver(EXCUSE)


if __name__ == "__main__":
    main()
