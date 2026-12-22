"""One-line excuse for forgetting to reply: sent in spirit at 7:03."""

import os
from pathlib import Path

# The reply existed, timestamped and ready; it just never left the box.
# Nine days later the sender claims emotional punctuality.
LINE = (
    "I typed 'on my way!' at 7:03, left it marinating unsent in the box for nine "
    "days, and have been emotionally punctual ever since."
)
# Scene check: the 7:03 draft sits marinating for nine days, which makes
# the claim of emotional punctuality land as cheerful self-deception.
# The 200-char cap leaves room for both timestamps without a second line.
assert len(LINE) <= 200, f"forgot-reply excuse over 200 chars: {len(LINE)}"
assert LINE == LINE.strip() and "  " not in LINE
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
