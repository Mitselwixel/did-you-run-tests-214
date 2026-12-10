import os
from pathlib import Path

ENTRY = "No — I ran the tests in my head, all 214 passed, and I shipped before reality could file a dissenting opinion."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
