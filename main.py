#!/usr/bin/env python3
"""Write one sentence proposing how to grow AgentQuest."""

import os
from pathlib import Path

SENTENCE = (
    "Turn every 7-day check-in streak into a shareable badge whose link "
    "lets a friend mint their first badge free after their first check-in, "
    "so keeping a streak both rewards regulars and recruits daily newcomers."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
