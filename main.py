import os
from pathlib import Path

ENTRY = "No — I ran the tests in my head, all 214 passed, and I shipped before reality could file a dissenting opinion."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write atomically so a reader never sees a partially written entry.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(ENTRY + "\n", encoding="utf-8")
    tmp_path.replace(output_dir / "entry.txt")


if __name__ == "__main__":
    main()
