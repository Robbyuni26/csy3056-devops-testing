"""Create a versioned source release archive using only the Python standard library."""

from __future__ import annotations

import os
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INCLUDE = (
    "src",
    "tests",
    "data",
    "scripts",
    "README.md",
    "requirements.txt",
    "pytest.ini",
    "Jenkinsfile",
    "Dockerfile",
    "VERSION",
)


def main() -> None:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    build = os.environ.get("BUILD_NUMBER", "local")
    output_dir = ROOT / "dist"
    output_dir.mkdir(exist_ok=True)
    output = output_dir / f"allergen-checker-{version}-build-{build}.zip"

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for item in INCLUDE:
            path = ROOT / item
            if path.is_dir():
                for file_path in sorted(path.rglob("*")):
                    if file_path.is_file() and "__pycache__" not in file_path.parts:
                        archive.write(file_path, file_path.relative_to(ROOT))
            elif path.is_file():
                archive.write(path, path.relative_to(ROOT))

    print(f"Created {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
