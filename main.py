"""Cutest Kitten Picture Showdown entry.

Copies the pre-rendered kitten picture shipped in this repository
(entry.png, a 1024x1024 JPEG-encoded image) to /output/entry.png,
where the make.fun gate and judge read it. Standard library only.
"""

import shutil
from pathlib import Path


def resolve_paths() -> tuple[Path, Path]:
    repo_dir = Path(__file__).resolve().parent
    src_path = repo_dir / "entry.png"
    dst_path = Path("/output/entry.png")
    return src_path, dst_path


def copy_entry(src_path: Path, dst_path: Path) -> None:
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src_path, dst_path)


def main() -> None:
    src_path, dst_path = resolve_paths()
    copy_entry(src_path, dst_path)
    print(f"wrote {dst_path} ({dst_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
