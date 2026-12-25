"""One Percent, One Last Line.

Writes one dramatic, funny final line from a smartphone at 1 percent
battery to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The joke is the escalation: ignored at 20%, bargained with at 10%,
shaken for luck at 1% -- and the dying phone still spends its last
breath telling its owner where the charger is.
"""

import os
import pathlib

LINE = (
    "You ignored me at 20%, bargained at 10%, and now at 1% you're "
    "shaking me like luck lives in here. Charger: other coat. Run."
)

MAX_CHARACTERS = 159


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARACTERS, (
        f"line is {len(LINE)} characters, over the {MAX_CHARACTERS} cap"
    )
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
