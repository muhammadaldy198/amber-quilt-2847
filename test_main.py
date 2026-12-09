import subprocess
import sys
from pathlib import Path

ENTRY = Path("/output/entry.txt")
EXPECTED = (
    "You work eighty hours a week so I can nap eighty-four: "
    "the math is finally a life choice I endorse."
)


def test_gate():
    subprocess.run([sys.executable, "main.py"], check=True)
    raw = ENTRY.read_bytes()
    text = raw.decode("utf-8")
    assert text == EXPECTED + "\n"
    assert text.count("\n") == 1
    assert 1 <= len(text.strip()) <= 199
    assert text.strip()
    assert len(text.strip()) == 99
    assert len(raw) == 100
