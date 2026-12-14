import os
import sys

"""Write the Friday force-push excuse to MAKEFUN_OUTPUT_DIR/entry.txt"""

LINE = "Friday confidence score misread as permission so I force-pushed main because 0.99 rounds to sudo"

def validate(content: str) -> None:
    if not (1 <= len(content) <= 200):
        raise ValueError(f"Length {len(content)} not in 1..200")
    if not content.strip():
        raise ValueError("Content is empty or whitespace only")
    if content.count(chr(10)) != 1:
        raise ValueError(f"Expected exactly 1 newline, found {content.count(chr(10))}")

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    content = LINE + "\n"
    validate(content)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("friday force-push excuse shipped:", len(LINE), "chars")

if __name__ == "__main__":
    main()
