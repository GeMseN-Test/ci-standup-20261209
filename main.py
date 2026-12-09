"""Write the optimistic CI standup line for the judge."""

import os

LINE = (
    "Sprint done: after 214 red runs the pipeline is green, "
    "the flaky test apologized, and I trust the merge button again."
)


def main() -> None:
    # The harness reads exactly this file; keep the line under 160 chars.
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
