import os
from pathlib import Path

def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


out = resolve_output_dir()
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(
    "Dead & Breakfast: run a hotel for ghosts where each guest checks out only when you recreate the night they died.",
    encoding="utf-8",
)
