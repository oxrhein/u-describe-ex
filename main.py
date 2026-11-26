import os
from pathlib import Path

WORD = "Boomerang"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
entry_path = out_dir / "entry.txt"
entry_path.write_bytes(WORD.encode("utf-8"))

# Byte-exact read-back verification: fail hard if the file on disk
# is not exactly the word (no trailing newline, no extra whitespace).
written = entry_path.read_bytes()
assert written == WORD.encode("utf-8"), (
    f"entry.txt mismatch: wrote {WORD.encode('utf-8')!r}, "
    f"read back {written!r}"
)
