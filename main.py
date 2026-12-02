"""Cutest Kitten Picture Showdown entry.

Copies the pre-rendered kitten picture shipped in this repository
(entry.png, a 1024x1024 JPEG-encoded image) to /output/entry.png,
where the make.fun gate and judge read it. Standard library only.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
