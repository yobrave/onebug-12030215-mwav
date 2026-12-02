import json
import os
import pathlib
import sys

BOUNTY = "u-bussines-alfie-the-microwave-s-best-excuse-d1275488"
GATE_MAX = 280
GATE_MIN = 1


def load_line():
    src = pathlib.Path(__file__).resolve().parent / "entry.txt"
    raw = src.read_bytes().decode("utf-8")
    kept = [row for row in raw.splitlines() if row.strip()]
    if len(kept) != 1:
        raise SystemExit("entry must hold exactly one non-blank line, got %d" % len(kept))
    return kept[0]


def check_width(text):
    span = len(text)
    if not GATE_MIN <= span <= GATE_MAX:
        raise SystemExit("length %d outside gate 1..%d" % (span, GATE_MAX))
    return span


def deliver(text):
    base = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    base.mkdir(parents=True, exist_ok=True)
    spot = base / "entry.txt"
    with open(spot, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return spot


def main():
    text = load_line()
    span = check_width(text)
    spot = deliver(text)
    print(json.dumps({
        "bounty": BOUNTY,
        "chars": span,
        "staged_at": str(spot),
        "verdict": "ok",
    }))


if __name__ == "__main__":
    main()
