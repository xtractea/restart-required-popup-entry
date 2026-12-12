"""The honest restart popup, as a single line of plain text.

Every operating system pretends the restart is a favour. This entry
drops the pretence: the popup admits it timed itself for the worst
possible moment -- screen-share live, upload nearly done, the right
tab finally found -- and confesses the update itself is invisible.
The comedy is in the specificity. A generic "restart now?" annoys;
a popup that narrates exactly what it is interrupting, then thanks
itself, earns the laugh of recognition. The line spends most of its
199-character budget on that timing confession and saves the last
two words for the smug sign-off.
"""

from pathlib import Path

# The popup text. Three beats: the demand, the confession, the shrug.
POPUP_LINE = (
    "Restart required to install updates. We waited until your "
    "screen-share started, your upload hit 94%, and you'd finally "
    "found the right tab. The update changes nothing you'll notice. "
    "You're welcome."
)

CHARACTER_BUDGET = 199
OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line.strip():
        raise ValueError("the popup line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the popup must stay on one line")
    if len(line) > CHARACTER_BUDGET:
        over = len(line) - CHARACTER_BUDGET
        raise ValueError(f"the popup is {over} characters too long")


def write_entry(line: str, destination: Path = OUTPUT_PATH) -> None:
    """Create the output folder if needed and drop the line in."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    check_line(POPUP_LINE)
    write_entry(POPUP_LINE)
    print(POPUP_LINE)


if __name__ == "__main__":
    main()
