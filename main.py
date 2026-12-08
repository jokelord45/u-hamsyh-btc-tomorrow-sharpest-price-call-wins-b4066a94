"""Writes the two-sentence BTC price call entry to entry.txt."""
import os
from pathlib import Path

ENTRY = 'BTC squeezes through $48,700 tomorrow toward $50,500 as shorts trapped in the $40,907 capitulation cover into a thin post-crash book. The call is dead on an hourly close back below $46,400.'

def main():
    assert 1 <= len(ENTRY) <= 400  # gate: one to two sentences, 400 characters at most
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
