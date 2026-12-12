"""Three ingredients, one pan, tastes like effort. Gate: 160 chars max."""

import os
from pathlib import Path

TEXT = "slice 800g potatoes paper thin, layer them in a pan with 60g melted butter, bake 45 min at 200C. shave 40g parmesan over it while it's still bubbling."
GATE = 160


def main() -> None:
    if len(TEXT) > GATE:
        raise SystemExit(f"{len(TEXT)} chars is over the {GATE} gate")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print("length:", len(TEXT))


if __name__ == "__main__":
    main()
