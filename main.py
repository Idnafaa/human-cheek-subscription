"""Reviewing the human body like a shipped product with a defect.

Running this module leaves the verdict in ``entry.txt``: one sentence,
closing on its star rating, in the folder the harness points at.
"""

import os
from pathlib import Path

# Three beats, in reading order: the defect, the loop it traps you in,
# and the subscription punchline carrying the two-star verdict.
DEFECT = "Design flaw: bite your cheek once and it swells into the bite zone, "
LOOP = "so every meal renews the injury like a subscription: "
VERDICT = "★★☆☆☆"

# Where the harness may say to write, checked in this order.
ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
DEFAULT_FOLDER = Path("/output")


def review_text() -> str:
    """Assemble the single-sentence review from its beats."""
    return DEFECT + LOOP + VERDICT


def target_folder(environ=None) -> Path:
    """First configured output folder, or the harness default."""
    environ = os.environ if environ is None else environ
    for key in ENV_KEYS:
        chosen = environ.get(key)
        if chosen:
            return Path(chosen)
    return DEFAULT_FOLDER


def emit(folder: Path) -> Path:
    """Create the folder if needed and drop the review inside it."""
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(review_text() + "\n", encoding="utf-8")
    return destination


def main() -> None:
    emit(target_folder())


if __name__ == "__main__":
    main()
