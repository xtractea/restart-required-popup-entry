"""One-line entry for the Restart Required to Update popup contest."""

from pathlib import Path

LINE = (
    "Restart required to install updates. We waited until your "
    "screen-share started, your upload hit 94%, and you'd finally "
    "found the right tab. The update changes nothing you'll notice. "
    "You're welcome."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= 199, "entry must be at most 199 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
