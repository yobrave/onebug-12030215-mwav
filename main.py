import os
import sys
import json
import pathlib

GATE_MAX = 280
HUM = "spin"
DOOR = "entry.txt"


def open_door():
    cavity = pathlib.Path(__file__).resolve().parent / DOOR
    return cavity.read_text(encoding="utf-8").strip()


def turntable(line):
    violations = []
    if (bare := line.strip()) == "":
        violations.append("plate unloaded")
    if len(line) > GATE_MAX:
        violations.append("does not fit the cavity")
    if HUM not in line:
        violations.append("magnetron idle")
    return violations


def watts(line):
    return {"cavity": GATE_MAX, "spare_room": GATE_MAX - len(line)}


def ding(line):
    counter = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    counter.mkdir(parents=True, exist_ok=True)
    tray = counter / DOOR
    tray.write_bytes(line.encode("utf-8") + b"\n")
    return tray


def reheat():
    line = open_door()
    violations = turntable(line)
    if violations:
        print(json.dumps({"mode": "stopped mid-beep", "violations": violations}))
        return 1
    tray = ding(line)
    print(json.dumps({"mode": "ready", "chars": len(line), "served_on": str(tray), "watts": watts(line)}))
    return 0


if __name__ == "__main__":
    sys.exit(reheat())
