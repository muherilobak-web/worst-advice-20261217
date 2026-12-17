import os
from pathlib import Path

ENTRY = "I followed my heart, texted my ex at 2 a.m., and by sunrise was carrying her new boyfriend's couch—he held the door—up three flights."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(ENTRY.encode("utf-8"))
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
