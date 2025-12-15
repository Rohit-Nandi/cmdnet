import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent / "topics"

def main():
    if len(sys.argv) < 2:
        print("Usage: cmdref <TOPIC>")
        sys.exit(1)

    topic = sys.argv[1].upper()
    file_path = BASE_DIR / f"{topic}.txt"

    if not file_path.exists():
        print(f"Topic not found: {topic}")
        print("Available topics:")
        for f in BASE_DIR.glob("*.txt"):
            print(" -", f.stem)
        sys.exit(1)

    with open(file_path, "r", encoding="utf-8") as f:
        print(f.read())
