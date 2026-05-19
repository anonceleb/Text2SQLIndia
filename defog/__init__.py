import sys
from pathlib import Path

__path__ = [str(Path(__file__).resolve().parent)]
for p in sys.path:
    if p and ("site-packages" in p or "dist-packages" in p):
        candidate = Path(p) / "defog"
        if candidate.is_dir():
            __path__.append(str(candidate))
            break
